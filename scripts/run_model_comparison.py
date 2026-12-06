"""IDEON 멀티 모델(OpenAI + Gemini) 비교 실행기.

백엔드 `app/prompts/v4/*.md` 와 `app/prompts/README.md` 입력 규격에 맞춰
scenarios/*.json 시나리오를 모델별·반복 횟수별로 실행하고 JSONL/CSV/블라인드 채점 시트·응답 문서를 생성한다.
"""

from __future__ import annotations

import argparse
import copy
import csv
import json
import os
import random
import sys
import time
import uuid
import warnings
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from dotenv import load_dotenv
from pydantic import ValidationError

from scripts.schemas import (
    ROLE_OUTPUT_MODELS,
    ChecklistItem,
    CriticIssue,
    CriticOutput,
    DocumentSection,
    DraftItem,
    EvaluatorOutput,
    InterviewerNextStage,
    InterviewerOutput,
    IssueType,
    PlanCategory,
    PlannerOutput,
    SuggestionItem,
    WriterOutput,
    estimate_cost_usd,
    get_model_provider,
)

DEFAULT_MODELS = ["gpt-6.1-terra", "gpt-5.4-mini", "gpt-6-luna", "gemini-4-hydrogen"]
ROLE_PROMPT_FILES = {
    "Planner": "planner.md",
    "Interviewer": "interviewer.md",
    "Critic": "critic.md",
    "Evaluator": "evaluator.md",
    "Writer": "writer.md",
}


class BudgetExceededError(RuntimeError):
    """누적 추정 비용이 설정된 --max-cost-usd 상한에 도달했을 때 발생."""


def load_prompts(prompts_dir: Path) -> dict[str, str]:
    """역할별 V4 프롬프트 마크다운 파일을 로드한다."""
    prompts: dict[str, str] = {}
    for role, filename in ROLE_PROMPT_FILES.items():
        path = prompts_dir / filename
        if not path.exists():
            raise FileNotFoundError(f"Missing prompt template for {role}: {path}")
        prompts[role] = path.read_text(encoding="utf-8")
    return prompts


def load_scenarios(scenarios_dir: Path) -> list[dict[str, Any]]:
    """지정된 디렉터리 하위 시나리오 JSON을 정렬해 로드한다."""
    files = sorted(scenarios_dir.rglob("*.json"))
    if not files:
        raise FileNotFoundError(f"No scenario JSON files found under {scenarios_dir}")
    return [json.loads(path.read_text(encoding="utf-8")) for path in files]


def init_plan_state() -> dict[str, dict[str, str]]:
    """10개 공식 섹션에 대한 초기 기획 상태(EMPTY)를 생성한다."""
    return {cat.value: {"status": "EMPTY", "content": ""} for cat in PlanCategory}


def build_role_user_input(
    *,
    role: str,
    plan_state: dict[str, dict[str, str]],
    history_lines: list[str],
    user_message: str = "",
    project_title: str = "",
) -> str:
    """백엔드 `app/prompts/README.md` 규격에 맞춰 역할별 user 입력 블록을 조립한다."""
    state_json = json.dumps(plan_state, ensure_ascii=False, indent=2)
    history_text = "\n".join(history_lines) if history_lines else "(없음)"

    if role == "Planner":
        return f"[사용자 메시지]\n{user_message}"
    if role == "Interviewer":
        return (
            f"[기획 상태]\n{state_json}\n\n"
            f"[대화 이력]\n{history_text}\n\n"
            f"[사용자 메시지]\n{user_message}"
        )
    if role == "Critic":
        return f"[기획 상태]\n{state_json}\n\n[대화 이력]\n{history_text}"
    if role == "Evaluator":
        return f"[기획 상태]\n{state_json}"
    if role == "Writer":
        confirmed_lines = [
            f"- {cat.value}: {plan_state[cat.value]['content']}"
            for cat in PlanCategory
            if plan_state.get(cat.value, {}).get("status") == "CONFIRMED"
            and plan_state[cat.value].get("content", "").strip()
        ]
        confirmed_block = "\n".join(confirmed_lines) if confirmed_lines else "(확정 항목 없음)"
        safe_title = project_title.strip() or "미정 프로젝트"
        return f"[프로젝트 제목]\n{safe_title}\n\n[확정 항목]\n{confirmed_block}"
    raise ValueError(f"Unsupported role: {role}")


def _build_mock_output(
    role: str,
    scenario: dict[str, Any],
    turn_idx: int,
    plan_state: dict[str, dict[str, str]],
) -> tuple[str, dict[str, Any]]:
    """--mock 모드에서 실제 Pydantic(V4) 스키마를 통과하는 결정적 응답을 생성한다."""
    gt = scenario["ground_truth"]
    provided = [PlanCategory(c) for c in gt.get("provided_categories", [])]
    missing = [PlanCategory(c) for c in gt.get("missing_categories", [])]
    next_stage = missing[0] if missing else PlanCategory.RISKS_AND_CONSIDERATIONS

    if role == "Planner":
        drafts = [
            DraftItem(
                category=cat,
                content=f"[Mock] {scenario['title']} - {cat.value} 초안",
            )
            for cat in provided
        ]
        model = PlannerOutput(
            project_title=scenario["title"][:20],
            message=f"[Mock Planner] 초기 아이디어를 분석했고 누락 섹션 {len(missing)}개를 확인했습니다.",
            drafts=drafts,
            missing_categories=missing,
            next_stage=next_stage,
            next_question=f"[Mock] {next_stage.value} 항목을 구체화해 주실 수 있나요?",
        )
    elif role == "Interviewer":
        suggestions: list[SuggestionItem] = []
        for cat in provided:
            if plan_state.get(cat.value, {}).get("status") != "CONFIRMED" and len(suggestions) < 2:
                suggestions.append(
                    SuggestionItem(
                        category=cat,
                        content=f"[Mock Turn {turn_idx}] {cat.value} 내용 반영",
                        reason=f"Turn {turn_idx} 사용자 발화 반영",
                    )
                )
        next_stage_iv = InterviewerNextStage(next_stage.value)
        model = InterviewerOutput(
            message=f"[Mock Interviewer] Turn {turn_idx} 답변을 반영해 기획 상태를 업데이트했습니다.",
            suggestions=suggestions,
            next_stage=next_stage_iv,
            next_question=f"[Mock] Turn {turn_idx} 이후 {next_stage_iv.value} 관련 보완 내용을 알려주세요.",
        )
    elif role == "Critic":
        issues = [
            CriticIssue(
                type=IssueType(item["type"]),
                categories=[PlanCategory(c) for c in item["related_categories"]],
                description=f"[Mock] {item['description']}",
                question=f"[Mock] {item['id']} 문제를 어떻게 해결하시겠어요?",
            )
            for item in gt.get("expected_issues", [])[:3]
        ]
        model = CriticOutput(
            message=f"[Mock Critic] 확정된 기획 내용에서 이슈 {len(issues)}건을 탐지했습니다.",
            issues=issues,
        )
    elif role == "Evaluator":
        checklist = [
            ChecklistItem(
                category=cat,
                score=1 if plan_state[cat.value]["status"] == "CONFIRMED" else 0,
                met_elements=["기본 내용"] if plan_state[cat.value]["status"] == "CONFIRMED" else [],
                missing_elements=[] if plan_state[cat.value]["status"] == "CONFIRMED" else ["미확정"],
                reason="Mock 상태 기반 평가",
            )
            for cat in PlanCategory
        ]
        model = EvaluatorOutput(message="[Mock Evaluator] 10개 항목 평가 완료", checklist=checklist)
    elif role == "Writer":
        sections = [
            DocumentSection(category=cat, content=plan_state[cat.value]["content"])
            for cat in PlanCategory
            if plan_state[cat.value]["status"] == "CONFIRMED" and plan_state[cat.value]["content"].strip()
        ]
        model = WriterOutput(title=scenario["title"], sections=sections)
    else:
        raise ValueError(f"Unsupported role in comparison runner: {role}")

    return model.model_dump_json(ensure_ascii=False), model.model_dump(mode="json")


def _extract_usage_metrics(response: Any, model_id: str) -> tuple[int, int, int, int, float]:
    usage = getattr(response, "usage", None)
    prompt_tokens = int(getattr(usage, "input_tokens", 0) or 0)
    completion_tokens = int(getattr(usage, "output_tokens", 0) or 0)
    out_details = getattr(usage, "output_tokens_details", None)
    reasoning_tokens = int(getattr(out_details, "reasoning_tokens", 0) or 0)
    in_details = getattr(usage, "input_tokens_details", None)
    cached_tokens = int(getattr(in_details, "cached_tokens", 0) or 0)
    cost = estimate_cost_usd(model_id, prompt_tokens, completion_tokens)
    return prompt_tokens, completion_tokens, reasoning_tokens, cached_tokens, cost


def _map_gemini_thinking_level(model_id: str, reasoning_effort: str) -> str:
    """OpenAI reasoning_effort 값을 Gemini 4 thinking_level로 매핑한다."""
    if reasoning_effort in ("none", "minimal"):
        warnings.warn(
            f"Model {model_id!r} does not support thinking_level={reasoning_effort!r}; falling back to 'low'.",
            RuntimeWarning,
            stacklevel=2,
        )
        return "low"
    return reasoning_effort


def _extract_gemini_usage_metrics(interaction: Any, model_id: str) -> tuple[int, int, int, int, float]:
    """Gemini Interactions API usage를 추출하고 thinking 토큰을 포함한 출력 비용을 계산한다."""
    usage = getattr(interaction, "usage", None)
    prompt_tokens = int(getattr(usage, "total_input_tokens", 0) or 0)
    raw_output_tokens = int(getattr(usage, "total_output_tokens", 0) or 0)
    reasoning_tokens = int(getattr(usage, "total_thought_tokens", 0) or 0)
    cached_tokens = int(getattr(usage, "total_cached_tokens", 0) or 0)
    # Gemini API의 total_output_tokens는 total_thought_tokens를 제외하므로 과금 기준에 맞춰 합산한다.
    completion_tokens = raw_output_tokens + reasoning_tokens
    cost = estimate_cost_usd(model_id, prompt_tokens, completion_tokens)
    return prompt_tokens, completion_tokens, reasoning_tokens, cached_tokens, cost


def _call_llm_or_mock(
    *,
    client: Any | None,
    gemini_client: Any | None = None,
    mock: bool,
    model_id: str,
    role: str,
    system_prompt: str,
    user_input_block: str,
    reasoning_effort: str,
    scenario: dict[str, Any],
    turn_idx: int,
    plan_state: dict[str, dict[str, str]],
) -> dict[str, Any]:
    """OpenAI Responses API 또는 Gemini Interactions API(또는 Mock)를 호출하고 메타데이터를 반환한다."""
    output_model = ROLE_OUTPUT_MODELS[role]

    if mock:
        start = time.perf_counter()
        raw_text, parsed_dict = _build_mock_output(role, scenario, turn_idx, plan_state)
        output_model.model_validate_json(raw_text)
        model_lower = model_id.lower()
        if "terra" in model_lower:
            base_latency = 950.0
        elif "hydrogen" in model_lower:
            base_latency = 780.0
        elif "luna" in model_lower:
            base_latency = 420.0
        else:
            base_latency = 620.0
        latency_ms = round((time.perf_counter() - start) * 1000 + base_latency, 2)
        prompt_tokens = 900 + len(user_input_block) // 2
        has_deep_base = "terra" in model_lower or "hydrogen" in model_lower
        reasoning_tokens = 240 if (has_deep_base and reasoning_effort != "none") else (140 if reasoning_effort != "none" else 0)
        completion_tokens = 280 + reasoning_tokens
        cost = estimate_cost_usd(model_id, prompt_tokens, completion_tokens)
        return {
            "parsed": parsed_dict,
            "raw_response": raw_text,
            "json_parse_ok": True,
            "schema_valid": True,
            "error_type": None,
            "retry_count": 0,
            "latency_ms": latency_ms,
            "prompt_tokens": prompt_tokens,
            "completion_tokens": completion_tokens,
            "reasoning_tokens": reasoning_tokens,
            "cached_tokens": 0,
            "estimated_cost_usd": cost,
        }

    provider = get_model_provider(model_id)
    if provider == "gemini":
        assert gemini_client is not None
    else:
        assert client is not None

    max_retries = 2
    last_error: str | None = None

    for attempt in range(max_retries + 1):
        prompt_tokens = 0
        completion_tokens = 0
        reasoning_tokens = 0
        cached_tokens = 0
        cost = 0.0
        raw_text = ""
        attempt_start = time.perf_counter()

        try:
            if provider == "gemini":
                thinking_level = _map_gemini_thinking_level(model_id, reasoning_effort)
                interaction = gemini_client.interactions.create(
                    model=model_id,
                    system_instruction=system_prompt,
                    input=user_input_block,
                    response_format={
                        "type": "text",
                        "mime_type": "application/json",
                        "schema": output_model.model_json_schema(),
                    },
                    generation_config={"thinking_level": thinking_level},
                    store=False,
                    timeout=60.0,
                )
                latency_ms = round((time.perf_counter() - attempt_start) * 1000, 2)
                prompt_tokens, completion_tokens, reasoning_tokens, cached_tokens, cost = (
                    _extract_gemini_usage_metrics(interaction, model_id)
                )
                raw_text = getattr(interaction, "output_text", None) or ""
                parsed_obj = None
            else:
                response = client.responses.parse(
                    model=model_id,
                    instructions=system_prompt,
                    input=[{"role": "user", "content": user_input_block}],
                    text_format=output_model,
                    reasoning={"effort": reasoning_effort},
                    timeout=60.0,
                )
                latency_ms = round((time.perf_counter() - attempt_start) * 1000, 2)
                prompt_tokens, completion_tokens, reasoning_tokens, cached_tokens, cost = _extract_usage_metrics(
                    response, model_id
                )
                parsed_obj = getattr(response, "output_parsed", None)
                raw_text = getattr(response, "output_text", "") or ""

            if parsed_obj is not None:
                parsed_dict = parsed_obj.model_dump(mode="json")
                if not raw_text:
                    raw_text = parsed_obj.model_dump_json(ensure_ascii=False)
            else:
                validated = output_model.model_validate_json(raw_text)
                parsed_dict = validated.model_dump(mode="json")

            return {
                "parsed": parsed_dict,
                "raw_response": raw_text,
                "json_parse_ok": True,
                "schema_valid": True,
                "error_type": None,
                "retry_count": attempt,
                "latency_ms": latency_ms,
                "prompt_tokens": prompt_tokens,
                "completion_tokens": completion_tokens,
                "reasoning_tokens": reasoning_tokens,
                "cached_tokens": cached_tokens,
                "estimated_cost_usd": cost,
            }

        except ValidationError as exc:
            latency_ms = round((time.perf_counter() - attempt_start) * 1000, 2)
            json_ok = not any(err.get("type") == "json_invalid" for err in exc.errors())
            return {
                "parsed": None,
                "raw_response": raw_text or str(exc),
                "json_parse_ok": json_ok,
                "schema_valid": False,
                "error_type": type(exc).__name__,
                "retry_count": attempt,
                "latency_ms": latency_ms,
                "prompt_tokens": prompt_tokens,
                "completion_tokens": completion_tokens,
                "reasoning_tokens": reasoning_tokens,
                "cached_tokens": cached_tokens,
                "estimated_cost_usd": cost,
            }
        except json.JSONDecodeError as exc:
            latency_ms = round((time.perf_counter() - attempt_start) * 1000, 2)
            return {
                "parsed": None,
                "raw_response": raw_text or str(exc),
                "json_parse_ok": False,
                "schema_valid": False,
                "error_type": type(exc).__name__,
                "retry_count": attempt,
                "latency_ms": latency_ms,
                "prompt_tokens": prompt_tokens,
                "completion_tokens": completion_tokens,
                "reasoning_tokens": reasoning_tokens,
                "cached_tokens": cached_tokens,
                "estimated_cost_usd": cost,
            }
        except Exception as exc:  # noqa: BLE001
            last_error = f"{type(exc).__name__}: {exc}"
            if attempt < max_retries:
                time.sleep(0.5 * (3**attempt))
                continue
            latency_ms = round((time.perf_counter() - attempt_start) * 1000, 2)
            return {
                "parsed": None,
                "raw_response": raw_text or last_error,
                "json_parse_ok": False,
                "schema_valid": False,
                "error_type": type(exc).__name__,
                "retry_count": attempt,
                "latency_ms": latency_ms,
                "prompt_tokens": prompt_tokens,
                "completion_tokens": completion_tokens,
                "reasoning_tokens": reasoning_tokens,
                "cached_tokens": cached_tokens,
                "estimated_cost_usd": cost,
            }

    raise RuntimeError(f"Unreachable retry loop exit: {last_error}")


def _append_jsonl(path: Path, record: dict[str, Any]) -> None:
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(record, ensure_ascii=False) + "\n")


def _format_preview(role_outputs: list[tuple[int, str, dict[str, Any] | None]]) -> str:
    """블라인드 채점 시트에서 바로 검토할 수 있도록 턴 번호와 content·question 요약을 만든다."""
    lines: list[str] = []
    for turn_idx, role, parsed in role_outputs:
        if not parsed:
            lines.append(f"[T{turn_idx} {role}] ERROR")
            continue
        if role == "Planner":
            drafts = [f"{d['category']}: {d['content']}" for d in parsed.get("drafts", [])]
            lines.append(
                f"[T{turn_idx} Planner] drafts={drafts} "
                f"missing={parsed.get('missing_categories', [])} "
                f"next_stage={parsed.get('next_stage', '')} "
                f"next_q={parsed.get('next_question', '')}"
            )
        elif role == "Interviewer":
            suggs = [f"{s['category']}: {s['content']}" for s in parsed.get("suggestions", [])]
            lines.append(
                f"[T{turn_idx} Interviewer] suggestions={suggs} "
                f"next_stage={parsed.get('next_stage', '')} "
                f"next_q={parsed.get('next_question', '')}"
            )
        elif role == "Critic":
            issues_desc = [
                f"{it.get('type')}({it.get('categories')}): {it.get('description')} [Q: {it.get('question')}]"
                for it in parsed.get("issues", [])
            ]
            lines.append(f"[T{turn_idx} Critic] issues={issues_desc}")
        elif role == "Evaluator":
            items = [f"{it.get('category')}={it.get('score')}" for it in parsed.get("checklist", [])]
            lines.append(f"[T{turn_idx} Evaluator] checklist={items}")
        elif role == "Writer":
            secs = [f"{s.get('category')}: {s.get('content')}" for s in parsed.get("sections", [])]
            lines.append(f"[T{turn_idx} Writer] sections={secs}")
    return " | ".join(lines)


def _format_blind_markdown_entry(
    blind_label: str,
    scenario: dict[str, Any],
    repeat_index: int,
    role_outputs: list[tuple[int, str, dict[str, Any] | None]],
) -> str:
    """model_id를 완전히 제거한 블라인드 채점 전용 상세 응답 블록을 생성한다."""
    lines = [
        f"## {blind_label} — `{scenario['scenario_id']}` (Repeat {repeat_index})",
        "",
    ]
    for turn_idx, role, parsed in role_outputs:
        lines.append(f"### Turn {turn_idx} · {role}")
        if not parsed:
            lines.append("- _(오류 발생)_")
            lines.append("")
            continue
        lines.append("```json")
        lines.append(json.dumps(parsed, ensure_ascii=False, indent=2))
        lines.append("```")
        lines.append("")
    return "\n".join(lines)


def run_comparison(
    *,
    models: list[str],
    scenarios_dir: Path,
    prompts_dir: Path,
    prompt_version: str,
    repeat: int,
    reasoning_effort: str,
    max_cost_usd: float,
    mock: bool,
    seed: int,
    output_dir: Path,
) -> Path:
    """전체 모델 비교 실험을 실행하고 산출물을 저장한다."""
    load_dotenv(PROJECT_ROOT / ".env")
    prompts = load_prompts(prompts_dir)
    scenarios = load_scenarios(scenarios_dir)

    client = None
    gemini_client = None
    if not mock:
        needed_providers = {get_model_provider(m) for m in models}
        if "openai" in needed_providers:
            api_key = os.getenv("OPENAI_API_KEY", "").strip()
            if not api_key:
                raise EnvironmentError(
                    "OPENAI_API_KEY is not set. Create .env from .env.example or pass --mock for dry run."
                )
            from openai import OpenAI

            client = OpenAI(api_key=api_key)
        if "gemini" in needed_providers:
            gemini_api_key = (
                os.getenv("GEMINI_API_KEY", "").strip() or os.getenv("GOOGLE_API_KEY", "").strip()
            )
            if not gemini_api_key:
                raise EnvironmentError(
                    "GEMINI_API_KEY is not set. Add GEMINI_API_KEY to .env or pass --mock for dry run."
                )
            from google import genai

            gemini_client = genai.Client(api_key=gemini_api_key)

    output_dir.mkdir(parents=True, exist_ok=True)
    raw_logs_path = output_dir / "raw_logs.jsonl"
    if raw_logs_path.exists():
        raw_logs_path.unlink()

    summary_rows: list[dict[str, Any]] = []
    scoring_entries: list[dict[str, Any]] = []
    generation_params = {
        "temperature": None,
        "reasoning_effort": reasoning_effort,
        "structured_outputs": True,
        "mock": mock,
    }

    cumulative_cost_usd = 0.0
    budget_stopped = False

    def invoke_role(
        *,
        role: str,
        model_id: str,
        scenario: dict[str, Any],
        repeat_index: int,
        turn_idx: int,
        plan_state: dict[str, dict[str, str]],
        history_lines: list[str],
        user_message: str,
        project_title: str,
    ) -> dict[str, Any]:
        nonlocal cumulative_cost_usd
        if not mock and cumulative_cost_usd >= max_cost_usd:
            raise BudgetExceededError(
                f"Estimated cost ${cumulative_cost_usd:.4f} reached --max-cost-usd ${max_cost_usd:.4f}"
            )

        state_before = copy.deepcopy(plan_state)
        user_input_block = build_role_user_input(
            role=role,
            plan_state=plan_state,
            history_lines=history_lines,
            user_message=user_message,
            project_title=project_title,
        )
        result = _call_llm_or_mock(
            client=client,
            gemini_client=gemini_client,
            mock=mock,
            model_id=model_id,
            role=role,
            system_prompt=prompts[role],
            user_input_block=user_input_block,
            reasoning_effort=reasoning_effort,
            scenario=scenario,
            turn_idx=turn_idx,
            plan_state=plan_state,
        )
        cumulative_cost_usd = round(cumulative_cost_usd + result["estimated_cost_usd"], 6)

        parsed = result["parsed"]
        if parsed:
            if role == "Planner":
                new_status = "CONFIRMED" if scenario["execution"]["auto_confirm_drafts"] else "DRAFT"
                for item in parsed.get("drafts", []):
                    plan_state[item["category"]] = {"status": new_status, "content": item["content"]}
            elif role == "Interviewer":
                new_status = "CONFIRMED" if scenario["execution"]["auto_confirm_suggestions"] else "DRAFT"
                for item in parsed.get("suggestions", []):
                    plan_state[item["category"]] = {"status": new_status, "content": item["content"]}

        log_record = {
            "request_id": str(uuid.uuid4()),
            "scenario_id": scenario["scenario_id"],
            "dataset": scenario["dataset"],
            "track": scenario["track"],
            "repeat_index": repeat_index,
            "turn": turn_idx,
            "role": role,
            "prompt_version": prompt_version,
            "model_id": model_id,
            "provider": get_model_provider(model_id),
            "state_before": state_before,
            "state_after": copy.deepcopy(plan_state),
            "rendered_prompt": prompts[role],
            "rendered_user_input": user_input_block,
            "raw_response": result["raw_response"],
            "json_parse_ok": result["json_parse_ok"],
            "schema_valid": result["schema_valid"],
            "error_type": result["error_type"],
            "retry_count": result["retry_count"],
            "latency_ms": result["latency_ms"],
            "prompt_tokens": result["prompt_tokens"],
            "completion_tokens": result["completion_tokens"],
            "reasoning_tokens": result["reasoning_tokens"],
            "cached_tokens": result["cached_tokens"],
            "estimated_cost_usd": result["estimated_cost_usd"],
            "generation_params": generation_params,
        }
        _append_jsonl(raw_logs_path, log_record)
        return result

    try:
        # Interleave repeat -> scenario -> model so partial budget runs remain balanced across models
        for repeat_index in range(1, repeat + 1):
            for scenario in scenarios:
                exec_cfg = scenario["execution"]
                gt = scenario["ground_truth"]
                for model_id in models:
                    plan_state = init_plan_state()
                    history_lines: list[str] = []
                    project_title = ""
                    call_results: list[dict[str, Any]] = []
                    role_outputs: list[tuple[int, str, dict[str, Any] | None]] = []

                    turns = scenario["turns"]
                    for turn_obj in turns:
                        turn_idx = turn_obj["turn"]
                        user_msg = turn_obj["user_input"]
                        role = "Planner" if turn_idx == 1 else "Interviewer"

                        res = invoke_role(
                            role=role,
                            model_id=model_id,
                            scenario=scenario,
                            repeat_index=repeat_index,
                            turn_idx=turn_idx,
                            plan_state=plan_state,
                            history_lines=history_lines,
                            user_message=user_msg,
                            project_title=project_title,
                        )
                        call_results.append(res)
                        role_outputs.append((turn_idx, role, res["parsed"]))

                        if role == "Planner" and res["parsed"] and res["parsed"].get("project_title"):
                            project_title = res["parsed"]["project_title"]

                        history_lines.append(f"Turn {turn_idx} 사용자: {user_msg}")
                        next_q = ((res["parsed"] or {}).get("next_question") or "").strip()
                        if next_q:
                            history_lines.append(f"Turn {turn_idx} IDEON 질문: {next_q}")

                        has_confirmed = any(v["status"] == "CONFIRMED" for v in plan_state.values())
                        should_call_critic = (
                            exec_cfg["invoke_critic_after_confirm"]
                            and has_confirmed
                            and (
                                len(turns) == 1
                                or turn_idx == len(turns)
                                or turn_obj["action"] == "send_message_and_update"
                            )
                        )
                        if should_call_critic:
                            c_res = invoke_role(
                                role="Critic",
                                model_id=model_id,
                                scenario=scenario,
                                repeat_index=repeat_index,
                                turn_idx=turn_idx,
                                plan_state=plan_state,
                                history_lines=history_lines,
                                user_message="",
                                project_title=project_title,
                            )
                            call_results.append(c_res)
                            role_outputs.append((turn_idx, "Critic", c_res["parsed"]))

                    if exec_cfg["invoke_evaluator_on_complete"]:
                        e_res = invoke_role(
                            role="Evaluator",
                            model_id=model_id,
                            scenario=scenario,
                            repeat_index=repeat_index,
                            turn_idx=len(turns),
                            plan_state=plan_state,
                            history_lines=history_lines,
                            user_message="",
                            project_title=project_title,
                        )
                        call_results.append(e_res)
                        role_outputs.append((len(turns), "Evaluator", e_res["parsed"]))

                    if exec_cfg["invoke_writer_on_complete"]:
                        w_res = invoke_role(
                            role="Writer",
                            model_id=model_id,
                            scenario=scenario,
                            repeat_index=repeat_index,
                            turn_idx=len(turns),
                            plan_state=plan_state,
                            history_lines=history_lines,
                            user_message="",
                            project_title=project_title,
                        )
                        call_results.append(w_res)
                        role_outputs.append((len(turns), "Writer", w_res["parsed"]))

                    call_count = len(call_results)
                    schema_pass = sum(1 for r in call_results if r["schema_valid"])
                    confirmed_count = sum(1 for item in plan_state.values() if item["status"] == "CONFIRMED")
                    summary_rows.append(
                        {
                            "run_key": f"{scenario['scenario_id']}__{model_id}__r{repeat_index}",
                            "scenario_id": scenario["scenario_id"],
                            "dataset": scenario["dataset"],
                            "track": scenario["track"],
                            "model_id": model_id,
                            "prompt_version": prompt_version,
                            "repeat_index": repeat_index,
                            "call_count": call_count,
                            "schema_pass_rate": round(schema_pass / call_count, 4) if call_count else 0.0,
                            "total_latency_ms": round(sum(r["latency_ms"] for r in call_results), 2),
                            "total_prompt_tokens": sum(r["prompt_tokens"] for r in call_results),
                            "total_completion_tokens": sum(r["completion_tokens"] for r in call_results),
                            "total_reasoning_tokens": sum(r["reasoning_tokens"] for r in call_results),
                            "total_cost_usd": round(sum(r["estimated_cost_usd"] for r in call_results), 6),
                            "error_count": sum(1 for r in call_results if r["error_type"] is not None),
                            "final_confirmed_count": confirmed_count,
                        }
                    )

                    scoring_entries.append(
                        {
                            "model_id": model_id,
                            "scenario": scenario,
                            "repeat_index": repeat_index,
                            "role_outputs": role_outputs,
                            "row": {
                                "blind_label": "",
                                "scenario_id": scenario["scenario_id"],
                                "track": scenario["track"],
                                "repeat_index": repeat_index,
                                "ground_truth_missing_count": len(gt["missing_categories"]),
                                "ground_truth_issue_count": len(gt["expected_issues"]),
                                "ground_truth_constraint_count": len(gt["confirmed_constraints"]),
                                "model_output_preview": _format_preview(role_outputs),
                                "missing_tp": "",
                                "missing_fp": "",
                                "issue_tp": "",
                                "issue_fp": "",
                                "context_kept": "",
                                "question_score_avg": "",
                                "hallucination_count": "",
                                "total_spec_items": "",
                                "completeness_score": "",
                                "error_tags": "",
                                "notes": "",
                            },
                        }
                    )
    except BudgetExceededError as exc:
        budget_stopped = True
        print(f"BUDGET_GUARD_STOPPED: {exc}", file=sys.stderr)

    summary_path = output_dir / "summary.csv"
    if summary_rows:
        with summary_path.open("w", encoding="utf-8-sig", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=list(summary_rows[0].keys()))
            writer.writeheader()
            writer.writerows(summary_rows)

    # Assign independent per-item blind IDs (item_001...) and shuffle rows
    item_to_meta: dict[str, dict[str, Any]] = {}
    scoring_rows: list[dict[str, Any]] = []
    blind_md_sections = ["# 🔒 블라인드 채점용 모델 응답 모음", ""]

    if scoring_entries:
        rng = random.Random(seed)
        rng.shuffle(scoring_entries)
        for idx, entry in enumerate(scoring_entries, start=1):
            item_id = f"item_{idx:03d}"
            entry["row"]["blind_label"] = item_id
            scoring_rows.append(entry["row"])
            item_to_meta[item_id] = {
                "model_id": entry["model_id"],
                "scenario_id": entry["scenario"]["scenario_id"],
                "repeat_index": entry["repeat_index"],
            }
            blind_md_sections.append(
                _format_blind_markdown_entry(
                    item_id, entry["scenario"], entry["repeat_index"], entry["role_outputs"]
                )
            )

    blind_key_path = output_dir / "blind_key.json"
    blind_key_payload = {
        "seed": seed,
        "reasoning_effort": reasoning_effort,
        "mock": mock,
        "budget_stopped": budget_stopped,
        "cumulative_cost_usd": cumulative_cost_usd,
        "item_to_meta": item_to_meta,
        "blind_to_model": {k: v["model_id"] for k, v in item_to_meta.items()},
    }
    blind_key_path.write_text(
        json.dumps(blind_key_payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    blind_responses_path = output_dir / "blind_responses.md"
    blind_responses_path.write_text("\n".join(blind_md_sections), encoding="utf-8")

    scoring_path = output_dir / "blind_scoring_sheet.csv"
    if scoring_rows:
        with scoring_path.open("w", encoding="utf-8-sig", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=list(scoring_rows[0].keys()))
            writer.writeheader()
            writer.writerows(scoring_rows)

    if budget_stopped:
        raise BudgetExceededError(
            f"Stopped early due to --max-cost-usd={max_cost_usd}. Partial outputs saved to {output_dir}"
        )

    return output_dir


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run IDEON multi-model comparison (OpenAI & Gemini).")
    parser.add_argument("--models", nargs="+", default=DEFAULT_MODELS, help="Model IDs to compare.")
    parser.add_argument("--scenarios-dir", type=Path, default=Path("scenarios/dev"))
    parser.add_argument("--prompts-dir", type=Path, default=Path("prompts/model_selection"))
    parser.add_argument("--prompt-version", default="v4_draft")
    parser.add_argument("--repeat", type=int, default=3)
    parser.add_argument(
        "--reasoning-effort",
        choices=["none", "minimal", "low", "medium", "high", "xhigh"],
        default="low",
    )
    parser.add_argument("--max-cost-usd", type=float, default=5.0)
    parser.add_argument("--mock", action="store_true", help="Dry run without calling live LLM APIs.")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output-dir", type=Path, default=None)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    run_id = datetime.now(timezone.utc).strftime("run_%Y%m%d_%H%M%S")
    output_dir = args.output_dir or (PROJECT_ROOT / "results" / "model_selection" / run_id)
    if not output_dir.is_absolute():
        output_dir = (PROJECT_ROOT / output_dir).resolve()

    scenarios_dir = args.scenarios_dir if args.scenarios_dir.is_absolute() else (PROJECT_ROOT / args.scenarios_dir)
    prompts_dir = args.prompts_dir if args.prompts_dir.is_absolute() else (PROJECT_ROOT / args.prompts_dir)

    try:
        out = run_comparison(
            models=args.models,
            scenarios_dir=scenarios_dir,
            prompts_dir=prompts_dir,
            prompt_version=args.prompt_version,
            repeat=args.repeat,
            reasoning_effort=args.reasoning_effort,
            max_cost_usd=args.max_cost_usd,
            mock=args.mock,
            seed=args.seed,
            output_dir=output_dir,
        )
    except BudgetExceededError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    except Exception as exc:  # noqa: BLE001
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(f"OK: Model comparison outputs saved to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
