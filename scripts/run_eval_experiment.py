"""IDEON V1~V4 본실험(eval) 실행 및 블라인드 채점 시트 생성기.

`backend/experiments/run.py`와 1:1 동일한 역할 호출·상태 누적·규칙 검증 흐름으로
V1~V4(`v1/single.md`, `v2/single.md`, `v3/single.md`, `v4/*.md`)를 실행하고,
`prompt_version`이 마스킹된 블라인드 채점 시트와 시나리오별 응답 문서를 생성한다.
"""

from __future__ import annotations

import argparse
import copy
import csv
import json
import os
import random
import sys
import threading
import time
import uuid
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from dotenv import load_dotenv
from pydantic import BaseModel, ValidationError

from scripts.run_model_comparison import (
    BudgetExceededError,
    _extract_gemini_usage_metrics,
    _extract_usage_metrics,
    _map_gemini_thinking_level,
    init_plan_state,
    load_scenarios,
)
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
    SingleOutput,
    SuggestionItem,
    WriterOutput,
    estimate_cost_usd,
    get_model_provider,
    validate_rules,
)

SINGLE_VERSIONS = ("v1", "v2", "v3")
ALL_VERSIONS = ("v1", "v2", "v3", "v4")
V4_ROLE_FILES = {
    "Planner": "planner.md",
    "Interviewer": "interviewer.md",
    "Critic": "critic.md",
    "Evaluator": "evaluator.md",
    "Writer": "writer.md",
}


def load_all_prompts(prompts_dir: Path) -> dict[str, dict[str, str]]:
    """`prompts_dir`에서 v1~v3 single.md와 v4 역할별 프롬프트 5종을 로드한다."""
    loaded: dict[str, dict[str, str]] = {}
    for ver in SINGLE_VERSIONS:
        p = prompts_dir / ver / "single.md"
        if not p.exists():
            raise FileNotFoundError(f"Missing {ver} prompt: {p}")
        loaded[ver] = {"Single": p.read_text(encoding="utf-8")}

    v4_prompts: dict[str, str] = {}
    for role, fname in V4_ROLE_FILES.items():
        p = prompts_dir / "v4" / fname
        if not p.exists():
            raise FileNotFoundError(f"Missing v4 {role} prompt: {p}")
        v4_prompts[role] = p.read_text(encoding="utf-8")
    loaded["v4"] = v4_prompts
    return loaded


def resolve_system_prompt(prompts: dict[str, dict[str, str]], version: str, role: str) -> str:
    """V1~V3의 Evaluator/Writer는 V4 프롬프트를 공통 사용한다 (`backend/app/llm/prompts.py`와 동일)."""
    if role == "Single":
        return prompts[version]["Single"]
    return prompts["v4"][role]


def format_history(turns: list[tuple[int, str, str]]) -> str:
    """`(turn_no, user_text, question)` 목록을 `Turn N 사용자/IDEON 질문` 형식으로 포맷한다."""
    lines: list[str] = []
    for no, user_text, question in turns:
        lines.append(f"Turn {no} 사용자: {user_text}")
        if question:
            lines.append(f"Turn {no} IDEON 질문: {question}")
    return "\n".join(lines) if lines else "(없음)"


def build_user_input(
    *,
    version: str,
    role: str,
    plan_state: dict[str, dict[str, str]],
    history_text: str,
    user_message: str = "",
    project_title: str = "",
) -> str:
    """`backend/app/llm/inputs.py` 규격과 1:1 동일하게 user 입력 블록을 조립한다."""
    state_json = json.dumps(plan_state, ensure_ascii=False, indent=2)
    if role == "Single":
        if version == "v3":
            return f"[대화 이력]\n{history_text}\n\n[사용자 메시지]\n{user_message}"
        return f"[사용자 메시지]\n{user_message}"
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


def confirmed_categories(plan_state: dict[str, dict[str, str]]) -> set[PlanCategory]:
    return {
        PlanCategory(k)
        for k, v in plan_state.items()
        if v.get("status") == "CONFIRMED" and v.get("content", "").strip()
    }


def _build_mock_output(
    role: str,
    scenario: dict[str, Any],
    turn_idx: int,
    plan_state: dict[str, dict[str, str]],
) -> tuple[str, dict[str, Any], BaseModel]:
    """--mock 모드에서 Single 및 V4 역할 스키마를 통과하는 결정적 응답을 생성한다."""
    gt = scenario["ground_truth"]
    provided = [PlanCategory(c) for c in gt.get("provided_categories", [])]
    partial = [PlanCategory(c) for c in gt.get("partial_categories", [])]
    extractable = provided or partial
    missing = [PlanCategory(c) for c in gt.get("missing_categories", [])]
    next_stage = missing[0] if missing else PlanCategory.RISKS_AND_CONSIDERATIONS

    model: BaseModel
    if role == "Single":
        drafts = [
            DraftItem(category=cat, content=f"[Mock T{turn_idx}] {scenario['title']} - {cat.value}")
            for cat in (extractable if turn_idx == 1 else extractable[:2])
        ]
        issues = [
            CriticIssue(
                type=IssueType(item["type"]),
                categories=[PlanCategory(c) for c in item["related_categories"][:3]],
                description=f"[Mock] {item['description']}",
                question=f"[Mock] {item['id']} 문제를 어떻게 해결하시겠어요?",
            )
            for item in gt.get("expected_issues", [])[:3]
        ]
        model = SingleOutput(
            project_title=scenario["title"][:20],
            message=f"[Mock Single T{turn_idx}] 입력 내용을 정리했습니다.",
            drafts=drafts,
            missing_categories=missing,
            issues=issues,
            next_stage=InterviewerNextStage(next_stage.value),
            next_question=f"[Mock] {next_stage.value} 항목을 구체화해 주세요.",
        )
    elif role == "Planner":
        drafts = [
            DraftItem(category=cat, content=f"[Mock] {scenario['title']} - {cat.value} 초안")
            for cat in (provided + partial)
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
        model = InterviewerOutput(
            message=f"[Mock Interviewer] Turn {turn_idx} 답변을 반영해 기획 상태를 업데이트했습니다.",
            suggestions=suggestions,
            next_stage=InterviewerNextStage(next_stage.value),
            next_question=f"[Mock] Turn {turn_idx} 이후 {next_stage.value} 보완 내용을 알려주세요.",
        )
    elif role == "Critic":
        issues = [
            CriticIssue(
                type=IssueType(item["type"]),
                categories=[PlanCategory(c) for c in item["related_categories"][:3]],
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
        raise ValueError(f"Unsupported role: {role}")

    return model.model_dump_json(ensure_ascii=False), model.model_dump(mode="json"), model


class ClientPool:
    """스레드별 OpenAI / Gemini SDK 클라이언트를 안전하게 재사용한다."""

    def __init__(self, *, mock: bool, model_id: str) -> None:
        self._local = threading.local()
        self.mock = mock
        self.model_id = model_id
        self.provider = get_model_provider(model_id)
        self._openai_key = os.getenv("OPENAI_API_KEY", "").strip()
        self._gemini_key = (
            os.getenv("GEMINI_API_KEY", "").strip() or os.getenv("GOOGLE_API_KEY", "").strip()
        )
        if not mock:
            if self.provider == "openai" and not self._openai_key:
                raise EnvironmentError("OPENAI_API_KEY is not set.")
            if self.provider == "gemini" and not self._gemini_key:
                raise EnvironmentError("GEMINI_API_KEY is not set.")

    def get_openai(self) -> Any:
        client = getattr(self._local, "openai", None)
        if client is None:
            from openai import OpenAI

            client = OpenAI(api_key=self._openai_key, timeout=60.0, max_retries=0)
            self._local.openai = client
        return client

    def get_gemini(self) -> Any:
        client = getattr(self._local, "gemini", None)
        if client is None:
            from google import genai

            client = genai.Client(api_key=self._gemini_key)
            self._local.gemini = client
        return client


def _call_llm(
    *,
    pool: ClientPool,
    model_id: str,
    role: str,
    system_prompt: str,
    user_input_block: str,
    reasoning_effort: str,
    scenario: dict[str, Any],
    turn_idx: int,
    plan_state: dict[str, dict[str, str]],
    confirmed: set[PlanCategory] | None = None,
) -> dict[str, Any]:
    output_model = ROLE_OUTPUT_MODELS[role]

    if pool.mock:
        start = time.perf_counter()
        raw_text, parsed_dict, validated = _build_mock_output(role, scenario, turn_idx, plan_state)
        output_model.model_validate_json(raw_text)
        rule_errors = validate_rules(role, validated, confirmed)
        latency_ms = round((time.perf_counter() - start) * 1000 + 25.0, 2)
        prompt_tokens = 800 + len(user_input_block) // 2
        reasoning_tokens = 120 if reasoning_effort != "none" else 0
        completion_tokens = 260 + reasoning_tokens
        cost = estimate_cost_usd(model_id, prompt_tokens, completion_tokens)
        return {
            "parsed": parsed_dict,
            "raw_response": raw_text,
            "json_parse_ok": True,
            "schema_valid": True,
            "rule_errors": rule_errors,
            "error_type": "LLM_INVALID_RESPONSE" if rule_errors else None,
            "retry_count": 0,
            "latency_ms": latency_ms,
            "prompt_tokens": prompt_tokens,
            "completion_tokens": completion_tokens,
            "reasoning_tokens": reasoning_tokens,
            "cached_tokens": 0,
            "estimated_cost_usd": cost,
        }

    max_retries = 2
    last_error = ""
    for attempt in range(max_retries + 1):
        prompt_tokens = 0
        completion_tokens = 0
        reasoning_tokens = 0
        cached_tokens = 0
        cost = 0.0
        raw_text = ""
        attempt_start = time.perf_counter()

        try:
            if pool.provider == "gemini":
                thinking_level = _map_gemini_thinking_level(model_id, reasoning_effort)
                interaction = pool.get_gemini().interactions.create(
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
                response = pool.get_openai().responses.parse(
                    model=model_id,
                    instructions=system_prompt,
                    input=[{"role": "user", "content": user_input_block}],
                    text_format=output_model,
                    reasoning={"effort": reasoning_effort},
                    timeout=60.0,
                )
                latency_ms = round((time.perf_counter() - attempt_start) * 1000, 2)
                prompt_tokens, completion_tokens, reasoning_tokens, cached_tokens, cost = (
                    _extract_usage_metrics(response, model_id)
                )
                parsed_obj = getattr(response, "output_parsed", None)
                raw_text = getattr(response, "output_text", "") or ""

            if parsed_obj is not None:
                validated = parsed_obj
                parsed_dict = parsed_obj.model_dump(mode="json")
                if not raw_text:
                    raw_text = parsed_obj.model_dump_json(ensure_ascii=False)
            else:
                validated = output_model.model_validate_json(raw_text)
                parsed_dict = validated.model_dump(mode="json")

            rule_errors = validate_rules(role, validated, confirmed)
            return {
                "parsed": parsed_dict,
                "raw_response": raw_text,
                "json_parse_ok": True,
                "schema_valid": True,
                "rule_errors": rule_errors,
                "error_type": "LLM_INVALID_RESPONSE" if rule_errors else None,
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
                "rule_errors": [],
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
                "rule_errors": [],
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
            # 인증·설정 오류는 즉시 중단 (재시도 무의미)
            if "AuthenticationError" in type(exc).__name__ or "PermissionDenied" in type(exc).__name__:
                raise
            if attempt < max_retries:
                time.sleep(0.5 * (3**attempt))
                continue
            latency_ms = round((time.perf_counter() - attempt_start) * 1000, 2)
            return {
                "parsed": None,
                "raw_response": raw_text or last_error,
                "json_parse_ok": False,
                "schema_valid": False,
                "rule_errors": [],
                "error_type": type(exc).__name__,
                "retry_count": attempt,
                "latency_ms": latency_ms,
                "prompt_tokens": prompt_tokens,
                "completion_tokens": completion_tokens,
                "reasoning_tokens": reasoning_tokens,
                "cached_tokens": cached_tokens,
                "estimated_cost_usd": cost,
            }

    raise RuntimeError(f"Unreachable retry exit: {last_error}")


def _format_preview(role_outputs: list[tuple[int, str, dict[str, Any] | None]]) -> str:
    """블라인드 채점 시트용 1줄 요약을 생성한다 (버전명 미포함)."""
    lines: list[str] = []
    for turn_idx, role, parsed in role_outputs:
        if not parsed:
            lines.append(f"[T{turn_idx} {role}] ERROR")
            continue
        if role == "Single":
            drafts = [f"{d['category']}: {d['content']}" for d in parsed.get("drafts", [])]
            issues_desc = [
                f"{it.get('type')}({it.get('categories')}): {it.get('description')}"
                for it in parsed.get("issues", [])
            ]
            lines.append(
                f"[T{turn_idx} Single] drafts={drafts} "
                f"missing={parsed.get('missing_categories', [])} "
                f"issues={issues_desc} "
                f"next_stage={parsed.get('next_stage', '')} "
                f"next_q={parsed.get('next_question', '')}"
            )
        elif role == "Planner":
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
    """`prompt_version` 정보를 완전히 제거한 블라인드 채점 전용 JSON 응답 블록을 생성한다."""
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


def _execute_single_run(
    *,
    scenario: dict[str, Any],
    version: str,
    repeat_index: int,
    model_id: str,
    prompts: dict[str, dict[str, str]],
    pool: ClientPool,
    reasoning_effort: str,
    max_cost_usd: float,
    generation_params: dict[str, Any],
    budget_lock: threading.Lock,
    cost_state: dict[str, float],
) -> dict[str, Any]:
    """1개 (scenario, version, repeat_index) 실행을 끝까지 수행하고 로그·요약·채점 엔트리를 반환한다."""
    plan_state = init_plan_state()
    turns_history: list[tuple[int, str, str]] = []
    project_title = ""
    next_stage = ""
    call_results: list[dict[str, Any]] = []
    log_records: list[dict[str, Any]] = []
    role_outputs: list[tuple[int, str, dict[str, Any] | None]] = []

    exec_cfg = scenario["execution"]
    gt = scenario["ground_truth"]
    turns = scenario["turns"]

    def invoke(role: str, turn_idx: int, user_text: str = "", confirmed_arg: set[PlanCategory] | None = None) -> dict[str, Any]:
        with budget_lock:
            if not pool.mock and cost_state["usd"] >= max_cost_usd:
                raise BudgetExceededError(
                    f"Estimated cost ${cost_state['usd']:.4f} reached --max-cost-usd ${max_cost_usd:.4f}"
                )

        state_before = copy.deepcopy(plan_state)
        hist_text = format_history(turns_history)
        sys_prompt = resolve_system_prompt(prompts, version, role)
        user_input_block = build_user_input(
            version=version,
            role=role,
            plan_state=plan_state,
            history_text=hist_text,
            user_message=user_text,
            project_title=project_title,
        )
        res = _call_llm(
            pool=pool,
            model_id=model_id,
            role=role,
            system_prompt=sys_prompt,
            user_input_block=user_input_block,
            reasoning_effort=reasoning_effort,
            scenario=scenario,
            turn_idx=turn_idx,
            plan_state=plan_state,
            confirmed=confirmed_arg,
        )
        with budget_lock:
            cost_state["usd"] = round(cost_state["usd"] + res["estimated_cost_usd"], 6)

        return {
            "res": res,
            "state_before": state_before,
            "sys_prompt": sys_prompt,
            "user_input_block": user_input_block,
        }

    def record_log(role: str, turn_idx: int, call_pkg: dict[str, Any]) -> None:
        res = call_pkg["res"]
        log_records.append(
            {
                "request_id": str(uuid.uuid4()),
                "created_at": datetime.now(timezone.utc).isoformat(),
                "scenario_id": scenario["scenario_id"],
                "dataset": scenario["dataset"],
                "track": scenario["track"],
                "repeat_index": repeat_index,
                "turn": turn_idx,
                "role": role,
                "prompt_version": version,
                "model_id": model_id,
                "provider": get_model_provider(model_id),
                "state_before": call_pkg["state_before"],
                "state_after": copy.deepcopy(plan_state),
                "rendered_prompt": call_pkg["sys_prompt"],
                "rendered_user_input": call_pkg["user_input_block"],
                "raw_response": res["raw_response"],
                "json_parse_ok": res["json_parse_ok"],
                "schema_valid": res["schema_valid"],
                "rule_errors": res["rule_errors"],
                "error_type": res["error_type"],
                "retry_count": res["retry_count"],
                "latency_ms": res["latency_ms"],
                "prompt_tokens": res["prompt_tokens"],
                "completion_tokens": res["completion_tokens"],
                "reasoning_tokens": res["reasoning_tokens"],
                "cached_tokens": res["cached_tokens"],
                "estimated_cost_usd": res["estimated_cost_usd"],
                "generation_params": generation_params,
                "applied": bool(res["schema_valid"]),
            }
        )

    for turn_obj in turns:
        turn_idx = turn_obj["turn"]
        user_msg = turn_obj["user_input"]
        action = turn_obj["action"]
        confirm = exec_cfg["auto_confirm_drafts"] if turn_idx == 1 else exec_cfg["auto_confirm_suggestions"]
        new_status = "CONFIRMED" if confirm else "DRAFT"

        if version in SINGLE_VERSIONS:
            role = "Single"
            pkg = invoke(role, turn_idx, user_msg)
            res = pkg["res"]
            parsed = res["parsed"]
            if res["schema_valid"] and parsed:
                for item in parsed.get("drafts", []):
                    plan_state[item["category"]] = {"status": new_status, "content": item["content"]}
                project_title = project_title or (parsed.get("project_title") or "")
        elif turn_idx == 1:
            role = "Planner"
            pkg = invoke(role, turn_idx, user_msg)
            res = pkg["res"]
            parsed = res["parsed"]
            if res["schema_valid"] and parsed:
                for item in parsed.get("drafts", []):
                    plan_state[item["category"]] = {"status": new_status, "content": item["content"]}
                project_title = (parsed.get("project_title") or "").strip() or project_title
        else:
            role = "Interviewer"
            pkg = invoke(role, turn_idx, user_msg)
            res = pkg["res"]
            parsed = res["parsed"]
            if res["schema_valid"] and parsed:
                for item in parsed.get("suggestions", []):
                    plan_state[item["category"]] = {"status": new_status, "content": item["content"]}

        question = ""
        if res["schema_valid"] and parsed:
            question = (parsed.get("next_question") or "").strip()
            next_stage = str(parsed.get("next_stage") or "")

        record_log(role, turn_idx, pkg)
        call_results.append(res)
        role_outputs.append((turn_idx, role, parsed))
        turns_history.append((turn_idx, user_msg, question))

        has_confirmed = any(v["status"] == "CONFIRMED" for v in plan_state.values())
        should_call_critic = (
            version == "v4"
            and exec_cfg["invoke_critic_after_confirm"]
            and has_confirmed
            and (len(turns) == 1 or turn_idx == len(turns) or action == "send_message_and_update")
        )
        if should_call_critic:
            c_pkg = invoke("Critic", turn_idx)
            c_res = c_pkg["res"]
            record_log("Critic", turn_idx, c_pkg)
            call_results.append(c_res)
            role_outputs.append((turn_idx, "Critic", c_res["parsed"]))

    last_turn = turns[-1]["turn"]
    if exec_cfg["invoke_evaluator_on_complete"]:
        e_pkg = invoke("Evaluator", last_turn)
        e_res = e_pkg["res"]
        record_log("Evaluator", last_turn, e_pkg)
        call_results.append(e_res)
        role_outputs.append((last_turn, "Evaluator", e_res["parsed"]))

    if exec_cfg["invoke_writer_on_complete"]:
        conf_cats = confirmed_categories(plan_state)
        w_pkg = invoke("Writer", last_turn, confirmed_arg=conf_cats)
        w_res = w_pkg["res"]
        record_log("Writer", last_turn, w_pkg)
        call_results.append(w_res)
        role_outputs.append((last_turn, "Writer", w_res["parsed"]))

    call_count = len(call_results)
    schema_pass = sum(1 for r in call_results if r["schema_valid"])
    rule_violations = sum(1 for r in call_results if r["rule_errors"])
    error_count = sum(1 for r in call_results if r["error_type"] is not None and not r["schema_valid"])
    confirmed_count = sum(1 for item in plan_state.values() if item["status"] == "CONFIRMED")

    gt_issues = gt.get("expected_issues", [])
    gt_contra = sum(1 for it in gt_issues if it.get("type") in ("CONTRADICTION", "MISALIGNED"))
    gt_risk = sum(1 for it in gt_issues if it.get("type") == "RISK")

    summary_row = {
        "run_key": f"{scenario['scenario_id']}__{version}__{model_id}__r{repeat_index}",
        "scenario_id": scenario["scenario_id"],
        "dataset": scenario["dataset"],
        "track": scenario["track"],
        "prompt_version": version,
        "model_id": model_id,
        "repeat_index": repeat_index,
        "call_count": call_count,
        "schema_pass_rate": round(schema_pass / call_count, 4) if call_count else 0.0,
        "rule_violation_count": rule_violations,
        "error_count": error_count,
        "total_latency_ms": round(sum(r["latency_ms"] for r in call_results), 2),
        "total_prompt_tokens": sum(r["prompt_tokens"] for r in call_results),
        "total_completion_tokens": sum(r["completion_tokens"] for r in call_results),
        "total_reasoning_tokens": sum(r["reasoning_tokens"] for r in call_results),
        "total_cost_usd": round(sum(r["estimated_cost_usd"] for r in call_results), 6),
        "final_confirmed_count": confirmed_count,
        "final_next_stage": next_stage,
    }

    scoring_entry = {
        "prompt_version": version,
        "model_id": model_id,
        "scenario": scenario,
        "repeat_index": repeat_index,
        "role_outputs": role_outputs,
        "row": {
            "blind_label": "",
            "scenario_id": scenario["scenario_id"],
            "track": scenario["track"],
            "repeat_index": repeat_index,
            "gt_missing_count": len(gt.get("missing_categories", [])),
            "gt_issue_count": len(gt_issues),
            "gt_contradiction_count": gt_contra,
            "gt_risk_count": gt_risk,
            "gt_constraint_count": len(gt.get("confirmed_constraints", [])),
            "gt_provided_count": len(gt.get("provided_categories", [])),
            "model_output_preview": _format_preview(role_outputs),
            "missing_tp": "",
            "missing_fp": "",
            "issue_tp": "",
            "issue_fp": "",
            "contradiction_tp": "",
            "contradiction_fp": "",
            "risk_tp": "",
            "risk_fp": "",
            "context_kept": "",
            "question_score_avg": "",
            "duplicate_q_count": "",
            "valid_q_turns": "",
            "hallucination_count": "",
            "total_spec_items": "",
            "input_fidelity_score": "",
            "partial_accuracy_score": "",
            "completeness_score": "",
            "error_tags": "",
            "notes": "",
        },
    }

    return {
        "sort_key": (repeat_index, scenario["scenario_id"], version),
        "log_records": log_records,
        "summary_row": summary_row,
        "scoring_entry": scoring_entry,
    }


def run_eval(
    *,
    model_id: str,
    versions: list[str],
    scenarios_dir: Path,
    prompts_dir: Path,
    repeat: int,
    reasoning_effort: str,
    max_cost_usd: float,
    seed: int,
    workers: int,
    mock: bool,
    output_dir: Path,
) -> Path:
    load_dotenv(PROJECT_ROOT / ".env")
    prompts = load_all_prompts(prompts_dir)
    scenarios = load_scenarios(scenarios_dir)

    tasks: list[tuple[int, dict[str, Any], str]] = []
    for repeat_index in range(1, repeat + 1):
        for scenario in scenarios:
            applicable = set(scenario.get("applicable_versions", []))
            for ver in versions:
                if ver in applicable:
                    tasks.append((repeat_index, scenario, ver))

    if not tasks:
        raise ValueError("No matching (scenario, version) tasks to run.")

    pool = ClientPool(mock=mock, model_id=model_id)
    generation_params = {
        "provider": pool.provider,
        "temperature": None,
        "reasoning_effort": reasoning_effort,
        "structured_outputs": True,
        "mock": mock,
    }

    budget_lock = threading.Lock()
    cost_state = {"usd": 0.0}
    completed: list[dict[str, Any]] = []
    budget_stopped = False

    with ThreadPoolExecutor(max_workers=max(1, workers)) as executor:
        futures = {
            executor.submit(
                _execute_single_run,
                scenario=sc,
                version=ver,
                repeat_index=rep,
                model_id=model_id,
                prompts=prompts,
                pool=pool,
                reasoning_effort=reasoning_effort,
                max_cost_usd=max_cost_usd,
                generation_params=generation_params,
                budget_lock=budget_lock,
                cost_state=cost_state,
            ): (rep, sc["scenario_id"], ver)
            for rep, sc, ver in tasks
        }
        for fut in as_completed(futures):
            try:
                completed.append(fut.result())
            except BudgetExceededError as exc:
                budget_stopped = True
                print(f"BUDGET_GUARD_STOPPED: {exc}", file=sys.stderr)

    completed.sort(key=lambda x: x["sort_key"])

    output_dir.mkdir(parents=True, exist_ok=True)
    raw_logs_path = output_dir / "raw_logs.jsonl"
    with raw_logs_path.open("w", encoding="utf-8") as fh:
        for item in completed:
            for rec in item["log_records"]:
                fh.write(json.dumps(rec, ensure_ascii=False) + "\n")

    summary_rows = [item["summary_row"] for item in completed]
    summary_path = output_dir / "summary.csv"
    if summary_rows:
        with summary_path.open("w", encoding="utf-8-sig", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=list(summary_rows[0].keys()))
            writer.writeheader()
            writer.writerows(summary_rows)

    scoring_entries = [item["scoring_entry"] for item in completed]
    rng = random.Random(seed)
    rng.shuffle(scoring_entries)

    item_to_meta: dict[str, dict[str, Any]] = {}
    scoring_rows: list[dict[str, Any]] = []
    md_track_a = ["# 🔒 블라인드 채점 응답 모음 — Track A (단일 턴)", ""]
    md_track_b = ["# 🔒 블라인드 채점 응답 모음 — Track B (다중 턴)", ""]
    by_scenario_md: dict[str, list[str]] = {}

    for idx, entry in enumerate(scoring_entries, start=1):
        item_id = f"item_{idx:03d}"
        sc = entry["scenario"]
        sid = sc["scenario_id"]
        entry["row"]["blind_label"] = item_id
        scoring_rows.append(entry["row"])

        item_to_meta[item_id] = {
            "prompt_version": entry["prompt_version"],
            "model_id": entry["model_id"],
            "scenario_id": sid,
            "track": sc["track"],
            "repeat_index": entry["repeat_index"],
        }

        block = _format_blind_markdown_entry(item_id, sc, entry["repeat_index"], entry["role_outputs"])
        if sc["track"] == "single_turn":
            md_track_a.append(block)
        else:
            md_track_b.append(block)
        by_scenario_md.setdefault(sid, [f"# 🔒 블라인드 채점 응답 — `{sid}`", ""]).append(block)

    (output_dir / "blind_responses_track_a.md").write_text("\n".join(md_track_a), encoding="utf-8")
    (output_dir / "blind_responses_track_b.md").write_text("\n".join(md_track_b), encoding="utf-8")

    by_sc_dir = output_dir / "blind_by_scenario"
    by_sc_dir.mkdir(parents=True, exist_ok=True)
    for sid, lines in by_scenario_md.items():
        (by_sc_dir / f"{sid}.md").write_text("\n".join(lines), encoding="utf-8")

    if scoring_rows:
        with (output_dir / "blind_scoring_sheet.csv").open("w", encoding="utf-8-sig", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=list(scoring_rows[0].keys()))
            writer.writeheader()
            writer.writerows(scoring_rows)

    blind_key = {
        "seed": seed,
        "model_id": model_id,
        "versions": versions,
        "reasoning_effort": reasoning_effort,
        "mock": mock,
        "budget_stopped": budget_stopped,
        "cumulative_cost_usd": cost_state["usd"],
        "item_to_meta": item_to_meta,
        "blind_to_version": {k: v["prompt_version"] for k, v in item_to_meta.items()},
    }
    (output_dir / "blind_key.json").write_text(
        json.dumps(blind_key, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    run_config = {
        "model_id": model_id,
        "versions": versions,
        "prompts_dir": str(prompts_dir),
        "backend_commit": "ca5400e",
        "generation_params": generation_params,
        "scenario_ids": [s["scenario_id"] for s in scenarios],
        "total_runs": len(completed),
        "total_calls": sum(len(item["log_records"]) for item in completed),
        "repeat": repeat,
        "max_cost_usd": max_cost_usd,
        "seed": seed,
        "cumulative_cost_usd": cost_state["usd"],
    }
    (output_dir / "run_config.json").write_text(
        json.dumps(run_config, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    if budget_stopped:
        raise BudgetExceededError(
            f"Stopped early due to --max-cost-usd={max_cost_usd}. Partial outputs saved to {output_dir}"
        )

    return output_dir


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run IDEON V1~V4 eval experiment with blind scoring sheets.")
    parser.add_argument("--model", default="gpt-6-luna")
    parser.add_argument("--versions", nargs="+", default=list(ALL_VERSIONS), choices=ALL_VERSIONS)
    parser.add_argument("--scenarios-dir", type=Path, default=Path("scenarios/eval"))
    parser.add_argument("--prompts-dir", type=Path, default=Path("prompts/eval_frozen_ca5400e"))
    parser.add_argument("--repeat", type=int, default=3)
    parser.add_argument(
        "--reasoning-effort",
        choices=["none", "minimal", "low", "medium", "high", "xhigh"],
        default="low",
    )
    parser.add_argument("--max-cost-usd", type=float, default=5.0)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--mock", action="store_true")
    parser.add_argument("--output-dir", type=Path, default=Path("results/experiments/run_20261209_eval_luna"))
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    scenarios_dir = args.scenarios_dir if args.scenarios_dir.is_absolute() else (PROJECT_ROOT / args.scenarios_dir)
    prompts_dir = args.prompts_dir if args.prompts_dir.is_absolute() else (PROJECT_ROOT / args.prompts_dir)
    output_dir = args.output_dir if args.output_dir.is_absolute() else (PROJECT_ROOT / args.output_dir)

    try:
        out = run_eval(
            model_id=args.model,
            versions=args.versions,
            scenarios_dir=scenarios_dir,
            prompts_dir=prompts_dir,
            repeat=args.repeat,
            reasoning_effort=args.reasoning_effort,
            max_cost_usd=args.max_cost_usd,
            seed=args.seed,
            workers=args.workers,
            mock=args.mock,
            output_dir=output_dir,
        )
    except BudgetExceededError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    except Exception as exc:  # noqa: BLE001
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(f"OK: Eval experiment saved to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
