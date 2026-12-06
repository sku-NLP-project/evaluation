"""IDEON 공통 Enum, 역할별 Structured Outputs 스키마 및 비용 계산 모듈.

백엔드 `app/prompts/v4/schemas_v4.json` 과 1:1로 일치하도록 정의한다.
"""

from __future__ import annotations

from enum import Enum
from typing import Literal
import warnings

from pydantic import BaseModel, ConfigDict, Field


class PlanCategory(str, Enum):
    """최종 기획서 10개 공식 섹션 Enum."""

    SERVICE_OVERVIEW = "SERVICE_OVERVIEW"
    PROBLEM_DEFINITION = "PROBLEM_DEFINITION"
    TARGET_USER = "TARGET_USER"
    USER_NEEDS = "USER_NEEDS"
    SOLUTION_STRATEGY = "SOLUTION_STRATEGY"
    DIFFERENTIATION = "DIFFERENTIATION"
    CORE_FEATURES = "CORE_FEATURES"
    MVP_SCOPE = "MVP_SCOPE"
    FEASIBILITY = "FEASIBILITY"
    RISKS_AND_CONSIDERATIONS = "RISKS_AND_CONSIDERATIONS"


class InterviewerNextStage(str, Enum):
    """Interviewer next_stage Enum (10개 섹션 + DONE)."""

    SERVICE_OVERVIEW = "SERVICE_OVERVIEW"
    PROBLEM_DEFINITION = "PROBLEM_DEFINITION"
    TARGET_USER = "TARGET_USER"
    USER_NEEDS = "USER_NEEDS"
    SOLUTION_STRATEGY = "SOLUTION_STRATEGY"
    DIFFERENTIATION = "DIFFERENTIATION"
    CORE_FEATURES = "CORE_FEATURES"
    MVP_SCOPE = "MVP_SCOPE"
    FEASIBILITY = "FEASIBILITY"
    RISKS_AND_CONSIDERATIONS = "RISKS_AND_CONSIDERATIONS"
    DONE = "DONE"


class IssueType(str, Enum):
    """Critic 역할이 탐지하는 이슈 유형 5종."""

    CONTRADICTION = "CONTRADICTION"
    MISSING = "MISSING"
    UNCLEAR = "UNCLEAR"
    MISALIGNED = "MISALIGNED"
    RISK = "RISK"


class DraftItem(BaseModel):
    model_config = ConfigDict(extra="forbid")

    category: PlanCategory
    content: str = Field(description="사용자가 실제로 언급한 사실 기반 초안 내용")


class SuggestionItem(BaseModel):
    model_config = ConfigDict(extra="forbid")

    category: PlanCategory
    content: str = Field(description="기획서에 반영할 제안 내용")
    reason: str = Field(description="사용자 발화 기반 반영 근거")


class CriticIssue(BaseModel):
    model_config = ConfigDict(extra="forbid")

    type: IssueType
    categories: list[PlanCategory]
    description: str = Field(description="구체적인 모순·누락·불일치·위험 설명")
    question: str = Field(description="사용자가 해결 방향을 고를 수 있게 묻는 질문")


class ChecklistItem(BaseModel):
    model_config = ConfigDict(extra="forbid")

    category: PlanCategory
    score: Literal[0, 0.5, 1] = Field(description="충족 점수 (0, 0.5, 1)")
    met_elements: list[str]
    missing_elements: list[str]
    reason: str = Field(description="판정 근거")


class DocumentSection(BaseModel):
    model_config = ConfigDict(extra="forbid")

    category: PlanCategory
    content: str


class PlannerOutput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    project_title: str
    message: str
    drafts: list[DraftItem]
    missing_categories: list[PlanCategory]
    next_stage: PlanCategory
    next_question: str


class InterviewerOutput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    message: str
    suggestions: list[SuggestionItem]
    next_stage: InterviewerNextStage
    next_question: str


class CriticOutput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    message: str
    issues: list[CriticIssue]


class EvaluatorOutput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    message: str
    checklist: list[ChecklistItem]


class WriterOutput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str
    sections: list[DocumentSection]


ROLE_OUTPUT_MODELS: dict[str, type[BaseModel]] = {
    "Planner": PlannerOutput,
    "Interviewer": InterviewerOutput,
    "Critic": CriticOutput,
    "Evaluator": EvaluatorOutput,
    "Writer": WriterOutput,
}

# 모델별 100만 토큰당 USD 단가 (입력, 출력) - 백엔드 PDF p.5 및 공식 API 가격 기준
MODEL_PRICING_PER_1M: dict[str, tuple[float, float]] = {
    "gpt-6.1-terra": (1.00, 5.00),
    "gpt-5.4-mini": (0.75, 4.50),
    "gpt-6-luna": (0.10, 0.50),
    "gemini-4-hydrogen": (1.50, 7.50),
}
DEFAULT_PRICING_PER_1M: tuple[float, float] = (1.00, 5.00)


def get_model_provider(model_id: str) -> Literal["openai", "gemini"]:
    """모델 ID prefix 기준으로 API 프로바이더를 판별한다."""
    if model_id.lower().startswith("gemini-"):
        return "gemini"
    return "openai"


def estimate_cost_usd(model_id: str, prompt_tokens: int, completion_tokens: int) -> float:
    """입력/출력 토큰 수로 추정 비용(USD)을 계산한다."""
    if model_id not in MODEL_PRICING_PER_1M:
        warnings.warn(
            f"Unknown model_id {model_id!r} in MODEL_PRICING_PER_1M; using default pricing {DEFAULT_PRICING_PER_1M}",
            RuntimeWarning,
            stacklevel=2,
        )
    in_price, out_price = MODEL_PRICING_PER_1M.get(model_id, DEFAULT_PRICING_PER_1M)
    cost = (prompt_tokens / 1_000_000.0) * in_price + (completion_tokens / 1_000_000.0) * out_price
    return round(cost, 6)
