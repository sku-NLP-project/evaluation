"""IDEON 모델 비교 실행기 및 집계 파이프라인 단위·E2E 테스트."""

from __future__ import annotations

import json
import os
import tempfile
import unittest
import warnings
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import pandas as pd
from pydantic import ValidationError

PROJECT_ROOT = Path(__file__).resolve().parent.parent
import sys

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts import validate_scenarios
from scripts.run_model_comparison import (
    BudgetExceededError,
    _call_llm_or_mock,
    build_role_user_input,
    init_plan_state,
    run_comparison,
)
from scripts.schemas import (
    ChecklistItem,
    CriticIssue,
    CriticOutput,
    DocumentSection,
    DraftItem,
    InterviewerNextStage,
    InterviewerOutput,
    IssueType,
    PlanCategory,
    PlannerOutput,
    estimate_cost_usd,
    get_model_provider,
)
from scripts.summarize_results import _compute_prf, _summarize_scored_metrics, summarize_run


class PipelineTests(unittest.TestCase):
    def test_enum_and_v4_schema_alignment(self) -> None:
        schema_cats = {c.value for c in PlanCategory}
        schema_issues = {t.value for t in IssueType}
        self.assertEqual(schema_cats, validate_scenarios.VALID_CATEGORIES)
        self.assertEqual(schema_issues, validate_scenarios.VALID_ISSUE_TYPES)
        self.assertEqual(set(DraftItem.model_fields.keys()), {"category", "content"})
        self.assertEqual(set(CriticIssue.model_fields.keys()), {"type", "categories", "description", "question"})
        self.assertEqual(
            set(ChecklistItem.model_fields.keys()),
            {"category", "score", "met_elements", "missing_elements", "reason"},
        )
        self.assertEqual(set(DocumentSection.model_fields.keys()), {"category", "content"})
        self.assertIn("DONE", {s.value for s in InterviewerNextStage})

    def test_schema_forbids_extra_and_invalid_score(self) -> None:
        with self.assertRaises(ValidationError):
            DraftItem(category=PlanCategory.SERVICE_OVERVIEW, content="ok", extra_field="bad")  # type: ignore[call-arg]
        with self.assertRaises(ValidationError):
            ChecklistItem(
                category=PlanCategory.SERVICE_OVERVIEW,
                score=0.7,  # type: ignore[arg-type]
                met_elements=[],
                missing_elements=[],
                reason="bad score",
            )

    def test_build_role_user_input_writer_filters_confirmed_only(self) -> None:
        state = init_plan_state()
        state["SERVICE_OVERVIEW"] = {"status": "CONFIRMED", "content": "캠퍼스 중고거래 웹"}
        state["PROBLEM_DEFINITION"] = {"status": "DRAFT", "content": "임시 초안"}
        writer_input = build_role_user_input(
            role="Writer",
            plan_state=state,
            history_lines=["Turn 1 사용자: 테스트"],
            project_title="기숙사 마켓",
        )
        self.assertIn("SERVICE_OVERVIEW: 캠퍼스 중고거래 웹", writer_input)
        self.assertNotIn("임시 초안", writer_input)
        self.assertNotIn("FEASIBILITY", writer_input)

    def test_cost_estimation_warning_and_budget_guard(self) -> None:
        terra_cost = estimate_cost_usd("gpt-6.1-terra", 1_000_000, 1_000_000)
        mini_cost = estimate_cost_usd("gpt-5.4-mini", 1_000_000, 1_000_000)
        luna_cost = estimate_cost_usd("gpt-6-luna", 1_000_000, 1_000_000)
        hydrogen_cost = estimate_cost_usd("gemini-4-hydrogen", 1_000_000, 1_000_000)
        self.assertAlmostEqual(terra_cost, 6.0, places=6)
        self.assertAlmostEqual(mini_cost, 5.25, places=6)
        self.assertAlmostEqual(luna_cost, 0.60, places=6)
        self.assertAlmostEqual(hydrogen_cost, 9.0, places=6)
        self.assertEqual(get_model_provider("gpt-6-luna"), "openai")
        self.assertEqual(get_model_provider("gemini-4-hydrogen"), "gemini")
        self.assertEqual(get_model_provider("GEMINI-4-HYDROGEN"), "gemini")

        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter("always")
            unknown_cost = estimate_cost_usd("unknown-model-x", 1_000_000, 0)
            self.assertAlmostEqual(unknown_cost, 1.0, places=6)
            self.assertTrue(any(issubclass(item.category, RuntimeWarning) for item in w))

        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "budget_test"
            old_key = os.environ.get("OPENAI_API_KEY")
            os.environ["OPENAI_API_KEY"] = "sk-test-dummy"
            try:
                with self.assertRaises(BudgetExceededError):
                    run_comparison(
                        models=["gpt-6.1-terra"],
                        scenarios_dir=PROJECT_ROOT / "scenarios" / "dev",
                        prompts_dir=PROJECT_ROOT / "prompts" / "model_selection",
                        prompt_version="v4_draft",
                        repeat=1,
                        reasoning_effort="low",
                        max_cost_usd=0.0,
                        mock=False,
                        seed=42,
                        output_dir=out_dir,
                    )
            finally:
                if old_key is None:
                    os.environ.pop("OPENAI_API_KEY", None)
                else:
                    os.environ["OPENAI_API_KEY"] = old_key

    def test_compute_prf_zero_tp_macro_f1(self) -> None:
        # Row 1: tp=5, fp=0, gt=5 -> F1=1.0; Row 2: tp=0, fp=0, gt=5 -> F1=0.0
        res = _compute_prf(
            pd.Series([5, 0]),
            pd.Series([0, 0]),
            pd.Series([5, 5]),
        )
        self.assertEqual(res["macro_recall"], "50.0%")
        self.assertEqual(res["macro_precision"], "100.0%")
        self.assertEqual(res["macro_f1"], "50.0%")
        self.assertEqual(res["micro_recall"], "50.0%")
        self.assertEqual(res["micro_precision"], "100.0%")
        self.assertEqual(res["micro_f1"], "66.7%")

        # tot_tp == 0 with gt > 0 -> micro_f1 must be 0.0%, not N/A
        zero_res = _compute_prf(pd.Series([0]), pd.Series([1]), pd.Series([3]))
        self.assertEqual(zero_res["micro_f1"], "0.0%")
        self.assertEqual(zero_res["macro_f1"], "0.0%")

    def test_hallucination_pairwise_dropna_and_validation(self) -> None:
        df = pd.DataFrame(
            [
                {
                    "model_id": "m1",
                    "track": "single_turn",
                    "missing_tp": 8,
                    "missing_fp": 0,
                    "ground_truth_missing_count": 8,
                    "issue_tp": 0,
                    "issue_fp": 0,
                    "ground_truth_issue_count": 0,
                    "context_kept": 1,
                    "ground_truth_constraint_count": 1,
                    "question_score_avg": 3.0,
                    "hallucination_count": 1,
                    "total_spec_items": 10,
                    "completeness_score": None,
                    "error_tags": "",
                },
                {
                    "model_id": "m1",
                    "track": "single_turn",
                    "missing_tp": 8,
                    "missing_fp": 0,
                    "ground_truth_missing_count": 8,
                    "issue_tp": 0,
                    "issue_fp": 0,
                    "ground_truth_issue_count": 0,
                    "context_kept": 1,
                    "ground_truth_constraint_count": 1,
                    "question_score_avg": 3.0,
                    "hallucination_count": 5,
                    "total_spec_items": None,  # incomplete row must be skipped pairwise
                    "completeness_score": None,
                    "error_tags": "",
                },
            ]
        )
        rows, _ = _summarize_scored_metrics(df)
        self.assertEqual(rows[0]["정보 왜곡률 (낮을수록 우수)"], "10.0% (1/10)")

    def test_call_llm_non_mock_preserves_cost_on_validation_error(self) -> None:
        fake_response = SimpleNamespace(
            usage=SimpleNamespace(
                input_tokens=1000,
                output_tokens=500,
                output_tokens_details=SimpleNamespace(reasoning_tokens=100),
                input_tokens_details=SimpleNamespace(cached_tokens=200),
            ),
            output_parsed=None,
            output_text="{broken json",
        )
        fake_client = SimpleNamespace(
            responses=SimpleNamespace(parse=lambda **kwargs: fake_response)
        )
        res = _call_llm_or_mock(
            client=fake_client,
            mock=False,
            model_id="gpt-6.1-terra",
            role="Planner",
            system_prompt="sys",
            user_input_block="user",
            reasoning_effort="low",
            scenario={"title": "t", "ground_truth": {"provided_categories": [], "missing_categories": []}},
            turn_idx=1,
            plan_state=init_plan_state(),
        )
        self.assertFalse(res["json_parse_ok"])
        self.assertFalse(res["schema_valid"])
        self.assertEqual(res["raw_response"], "{broken json")
        self.assertEqual(res["prompt_tokens"], 1000)
        self.assertEqual(res["completion_tokens"], 500)
        self.assertEqual(res["reasoning_tokens"], 100)
        self.assertEqual(res["cached_tokens"], 200)
        self.assertAlmostEqual(res["estimated_cost_usd"], estimate_cost_usd("gpt-6.1-terra", 1000, 500), places=6)

    def test_call_llm_gemini_interactions_and_usage_billing(self) -> None:
        captured_kwargs: dict[str, object] = {}
        valid_json = PlannerOutput(
            project_title="테스트",
            message="분석 완료",
            drafts=[DraftItem(category=PlanCategory.SERVICE_OVERVIEW, content="개요")],
            missing_categories=[PlanCategory.FEASIBILITY],
            next_stage=PlanCategory.FEASIBILITY,
            next_question="인력은 어떻게 되나요?",
        ).model_dump_json(ensure_ascii=False)

        def fake_create(**kwargs):
            captured_kwargs.update(kwargs)
            return SimpleNamespace(
                usage=SimpleNamespace(
                    total_input_tokens=1000,
                    total_output_tokens=200,
                    total_thought_tokens=300,
                    total_cached_tokens=50,
                ),
                output_text=valid_json,
            )

        fake_gemini = SimpleNamespace(interactions=SimpleNamespace(create=fake_create))
        scenario = {"title": "t", "ground_truth": {"provided_categories": [], "missing_categories": []}}

        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            res = _call_llm_or_mock(
                client=None,
                gemini_client=fake_gemini,
                mock=False,
                model_id="gemini-4-hydrogen",
                role="Planner",
                system_prompt="sys",
                user_input_block="user",
                reasoning_effort="none",
                scenario=scenario,
                turn_idx=1,
                plan_state=init_plan_state(),
            )
            self.assertTrue(any(issubclass(w.category, RuntimeWarning) for w in caught))

        self.assertTrue(res["json_parse_ok"])
        self.assertTrue(res["schema_valid"])
        self.assertEqual(res["prompt_tokens"], 1000)
        self.assertEqual(res["completion_tokens"], 500)
        self.assertEqual(res["reasoning_tokens"], 300)
        self.assertEqual(res["cached_tokens"], 50)
        self.assertAlmostEqual(
            res["estimated_cost_usd"],
            estimate_cost_usd("gemini-4-hydrogen", 1000, 500),
            places=6,
        )
        self.assertEqual(captured_kwargs["model"], "gemini-4-hydrogen")
        self.assertEqual(captured_kwargs["system_instruction"], "sys")
        self.assertEqual(captured_kwargs["input"], "user")
        self.assertEqual(captured_kwargs["generation_config"], {"thinking_level": "low"})
        self.assertEqual(captured_kwargs["store"], False)
        self.assertEqual(captured_kwargs["timeout"], 60.0)
        self.assertEqual(captured_kwargs["response_format"]["mime_type"], "application/json")

        def fake_bad_create(**kwargs):
            return SimpleNamespace(
                usage=SimpleNamespace(
                    total_input_tokens=400,
                    total_output_tokens=50,
                    total_thought_tokens=150,
                    total_cached_tokens=0,
                ),
                output_text="{broken gemini json",
            )

        bad_gemini = SimpleNamespace(interactions=SimpleNamespace(create=fake_bad_create))
        bad_res = _call_llm_or_mock(
            client=None,
            gemini_client=bad_gemini,
            mock=False,
            model_id="gemini-4-hydrogen",
            role="Planner",
            system_prompt="sys",
            user_input_block="user",
            reasoning_effort="low",
            scenario=scenario,
            turn_idx=1,
            plan_state=init_plan_state(),
        )
        self.assertFalse(bad_res["json_parse_ok"])
        self.assertFalse(bad_res["schema_valid"])
        self.assertEqual(bad_res["raw_response"], "{broken gemini json")
        self.assertEqual(bad_res["completion_tokens"], 200)
        self.assertAlmostEqual(
            bad_res["estimated_cost_usd"],
            estimate_cost_usd("gemini-4-hydrogen", 400, 200),
            places=6,
        )

    def test_whitespace_next_question_not_logged_in_history(self) -> None:
        def fake_call(**kwargs):
            role = kwargs["role"]
            if role == "Planner":
                p = PlannerOutput(
                    project_title="테스트",
                    message="ok",
                    drafts=[DraftItem(category=PlanCategory.SERVICE_OVERVIEW, content="개요")],
                    missing_categories=[PlanCategory.FEASIBILITY],
                    next_stage=PlanCategory.PROBLEM_DEFINITION,
                    next_question="   ",  # whitespace only!
                )
            elif role == "Interviewer":
                p = InterviewerOutput(
                    message="ok",
                    suggestions=[],
                    next_stage=InterviewerNextStage.DONE,
                    next_question="",
                )
            else:
                p = CriticOutput(message="ok", issues=[]) if role == "Critic" else None
            return {
                "parsed": p.model_dump(mode="json") if p else None,
                "raw_response": p.model_dump_json() if p else "",
                "json_parse_ok": True,
                "schema_valid": True,
                "error_type": None,
                "retry_count": 0,
                "latency_ms": 10.0,
                "prompt_tokens": 10,
                "completion_tokens": 10,
                "reasoning_tokens": 0,
                "cached_tokens": 0,
                "estimated_cost_usd": 0.0,
            }

        with tempfile.TemporaryDirectory() as tmp:
            scen_dir = Path(tmp) / "scenarios"
            scen_dir.mkdir()
            scen = json.loads((PROJECT_ROOT / "scenarios" / "dev" / "dev_03_multi_turn_context.json").read_text(encoding="utf-8"))
            scen["execution"]["invoke_writer_on_complete"] = False
            (scen_dir / "dev_03_multi_turn_context.json").write_text(json.dumps(scen), encoding="utf-8")

            out_dir = Path(tmp) / "out"
            with patch("scripts.run_model_comparison._call_llm_or_mock", side_effect=fake_call):
                run_comparison(
                    models=["gpt-6.1-terra"],
                    scenarios_dir=scen_dir,
                    prompts_dir=PROJECT_ROOT / "prompts" / "model_selection",
                    prompt_version="v4_draft",
                    repeat=1,
                    reasoning_effort="low",
                    max_cost_usd=5.0,
                    mock=True,
                    seed=42,
                    output_dir=out_dir,
                )

            logs = [json.loads(l) for l in (out_dir / "raw_logs.jsonl").read_text(encoding="utf-8").splitlines()]
            t2_iv = [l for l in logs if l["turn"] == 2 and l["role"] == "Interviewer"][0]
            self.assertNotIn("IDEON 질문", t2_iv["rendered_user_input"])

    def test_mock_comparison_and_summarize_end_to_end(self) -> None:
        all_models = ["gpt-6.1-terra", "gpt-5.4-mini", "gpt-6-luna", "gemini-4-hydrogen"]
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "scored_run"
            run_comparison(
                models=all_models,
                scenarios_dir=PROJECT_ROOT / "scenarios" / "dev",
                prompts_dir=PROJECT_ROOT / "prompts" / "model_selection",
                prompt_version="v4_draft",
                repeat=1,
                reasoning_effort="low",
                max_cost_usd=5.0,
                mock=True,
                seed=42,
                output_dir=out_dir,
            )

            for fname in ("raw_logs.jsonl", "summary.csv", "blind_scoring_sheet.csv", "blind_key.json", "blind_responses.md"):
                self.assertTrue((out_dir / fname).exists(), f"Missing {fname}")

            blind_md = (out_dir / "blind_responses.md").read_text(encoding="utf-8")
            for mid in all_models:
                self.assertNotIn(mid, blind_md)
            self.assertIn("item_001", blind_md)

            scoring_path = out_dir / "blind_scoring_sheet.csv"
            df = pd.read_csv(scoring_path, encoding="utf-8-sig")
            df["missing_tp"] = df["ground_truth_missing_count"]
            df["missing_fp"] = 0
            df["issue_tp"] = df["ground_truth_issue_count"]
            df["issue_fp"] = df["scenario_id"].apply(lambda s: 1 if s == "dev_01_missing_info" else 0)
            df["context_kept"] = df["ground_truth_constraint_count"]
            df["question_score_avg"] = 2.5
            df["hallucination_count"] = 0
            df["total_spec_items"] = 5
            df["completeness_score"] = df["track"].apply(lambda t: 8.0 if t == "multi_turn" else "")
            df["error_tags"] = df["scenario_id"].apply(lambda s: "HALLUCINATION" if s == "dev_01_missing_info" else "")
            df.to_csv(scoring_path, index=False, encoding="utf-8-sig")

            report_path = summarize_run(out_dir)
            report_text = report_path.read_text(encoding="utf-8")
            for mid in all_models:
                self.assertIn(mid, report_text)
            self.assertIn("시나리오별 세부 비교", report_text)
            self.assertIn("0.0% (0/15)", report_text)


if __name__ == "__main__":
    unittest.main()
