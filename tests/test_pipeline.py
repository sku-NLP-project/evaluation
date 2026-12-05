"""IDEON 모델 비교 실행기 및 집계 파이프라인 단위·E2E 테스트."""

from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts import validate_scenarios
from scripts.run_model_comparison import (
    BudgetExceededError,
    build_role_user_input,
    init_plan_state,
    run_comparison,
)
from scripts.schemas import (
    ChecklistItem,
    CriticIssue,
    DocumentSection,
    DraftItem,
    InterviewerNextStage,
    IssueType,
    PlanCategory,
    estimate_cost_usd,
)
from scripts.summarize_results import summarize_run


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

    def test_cost_estimation_and_budget_guard(self) -> None:
        terra_cost = estimate_cost_usd("gpt-6.1-terra", 1_000_000, 1_000_000)
        mini_cost = estimate_cost_usd("gpt-5.4-mini", 1_000_000, 1_000_000)
        self.assertAlmostEqual(terra_cost, 6.0, places=6)
        self.assertAlmostEqual(mini_cost, 5.25, places=6)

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

    def test_mock_comparison_end_to_end(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "mock_run"
            run_comparison(
                models=["gpt-6.1-terra", "gpt-5.4-mini"],
                scenarios_dir=PROJECT_ROOT / "scenarios" / "dev",
                prompts_dir=PROJECT_ROOT / "prompts" / "model_selection",
                prompt_version="v4_draft",
                repeat=2,
                reasoning_effort="low",
                max_cost_usd=5.0,
                mock=True,
                seed=42,
                output_dir=out_dir,
            )

            raw_logs = out_dir / "raw_logs.jsonl"
            summary_csv = out_dir / "summary.csv"
            scoring_csv = out_dir / "blind_scoring_sheet.csv"
            blind_key = out_dir / "blind_key.json"

            for p in (raw_logs, summary_csv, scoring_csv, blind_key):
                self.assertTrue(p.exists(), f"Missing output file: {p}")

            required_log_keys = {
                "request_id",
                "scenario_id",
                "dataset",
                "track",
                "repeat_index",
                "turn",
                "role",
                "prompt_version",
                "model_id",
                "state_before",
                "state_after",
                "rendered_prompt",
                "rendered_user_input",
                "raw_response",
                "json_parse_ok",
                "schema_valid",
                "error_type",
                "retry_count",
                "latency_ms",
                "prompt_tokens",
                "completion_tokens",
                "reasoning_tokens",
                "estimated_cost_usd",
                "generation_params",
            }
            lines = raw_logs.read_text(encoding="utf-8").strip().splitlines()
            self.assertGreater(len(lines), 0)
            first_log = json.loads(lines[0])
            self.assertTrue(required_log_keys.issubset(first_log.keys()))
            self.assertEqual(set(first_log["state_before"].keys()), validate_scenarios.VALID_CATEGORIES)

            summary_df = pd.read_csv(summary_csv, encoding="utf-8-sig")
            self.assertEqual(len(summary_df), 12)

    def test_summarize_results_with_blind_scores(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "scored_run"
            run_comparison(
                models=["gpt-6.1-terra", "gpt-5.4-mini"],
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
            df["completeness_score"] = 8.0
            df["error_tags"] = df["scenario_id"].apply(lambda s: "HALLUCINATION" if s == "dev_01_missing_info" else "")
            df.to_csv(scoring_path, index=False, encoding="utf-8-sig")

            report_path = summarize_run(out_dir)
            self.assertTrue(report_path.exists())
            report_text = report_path.read_text(encoding="utf-8")
            self.assertIn("gpt-6.1-terra", report_text)
            self.assertIn("gpt-5.4-mini", report_text)
            self.assertIn("블라인드 채점 6대 핵심 지표", report_text)
            self.assertIn("HALLUCINATION", report_text)


if __name__ == "__main__":
    unittest.main()
