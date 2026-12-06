# 💡 IDEON — Evaluation

AI 기반 기획 고도화 챗봇 **IDEON**의 프롬프트 성능 비교(V1~V4), 모델 선정, 오류 분석을 위한 결과 검증 저장소입니다.

## 📁 디렉터리 구조

```text
evaluation/
├── README.md                  # 레포 소개, 실험 조건, 실행/채점 방법
├── .gitignore                 # .venv, __pycache__, .env 등 제외
├── requirements.txt           # pandas, pydantic, matplotlib, pytest
├── scenarios/                 # 테스트 시나리오 (입력 + 정답지 JSON)
│   ├── dev/                   # 개발용 3개 (모델 비교 & 튜닝용)
│   └── eval/                  # 최종 평가용 8개 (본시험용)
│       ├── track_a_single/    # 단일 턴 5개 (V1 ~ V4 비교)
│       └── track_b_multi/     # 다중 턴 3개 (V3 vs V4 비교)
├── rubrics/                   # 채점 기준 문서
│   ├── checklist_10.md        # 10개 공식 섹션별 최소 포함 요소 (0 / 0.5 / 1점)
│   └── metrics_rubric.md      # 6대 지표 계산식 및 판정 기준표
├── scripts/                   # 검증·집계·시각화 스크립트
│   └── validate_scenarios.py  # 시나리오 JSON 스키마 및 Enum 검증
└── results/                   # 실험 결과 보관
    ├── model_selection/       # 모델 후보 비교 결과 (gpt-6.1-terra vs gpt-5.4-mini)
    ├── experiments/           # V1~V4 원본 JSONL + 요약 CSV + 채점 시트
    └── reports/               # 최종 오류 분석 리포트 & 비교 차트
```

## 🧪 실험 설계 요약

### 1. 데이터셋 분리
- **`scenarios/dev/` (3개)**: 모델 선정(`12/5`) 및 프롬프트 튜닝용
- **`scenarios/eval/` (8개)**: 최종 성능 평가용 (단일 턴 5개 + 다중 턴 3개, 과적합 방지를 위해 튜닝 단계와 분리)

### 2. 실험 트랙
| 트랙 | 비교 대상 | 주요 평가 지표 |
|---|---|---|
| **Track A (단일 턴)** | `V1` ~ `V4` | 누락 요소 탐지율(P/R/F1), 모순·리스크 탐지율(P/R/F1), 정보 왜곡률, 입력 반영 충실도, 질문 적절성, 누적 응답 시간 |
| **Track B (다중 턴)** | `V3`(대화 이력만) vs `V4` | 문맥 유지율, 중복 질문 발생률, 질문 적절성, **기획 완성도(10개 섹션 체크리스트)**, 정보 왜곡률 |

### 3. 공정 비교 및 백엔드 실행 규약
- **모델 및 생성 파라미터 고정**: 전 버전 동일 모델 ID 및 동일 추론 설정(`temperature` 또는 `reasoning_effort`) 사용
- **반복 실행 및 블라인드 채점**: 시나리오당 **3회 반복** 후 평균(Mean)·표준편차(SD) 기록, 채점 시 버전명 마스킹
- **비용 관리**: 목표 예산 **\$5 이내** (최대 \$10)
- **JSON 처리 및 안정성 확인**: V1~V4 전 버전에 Structured Outputs 적용 (`V1~V3`: `schemas_single.json`, `V4`: `schemas_v4.json`) — V1은 최소 지시 프롬프트만 유지하고 출력 형식은 통일해 프롬프트 내용 개선 효과만 공정 비교하며, 전 버전 서비스 스키마 안정성(100% 통과) 확인
- **단일 턴 모순 시나리오(`dev_02`) 파이프라인 규약**: 백엔드 기본 흐름은 1턴에 `Planner`만 호출하므로, `execution.invoke_critic_after_confirm == true`인 시나리오에서는 버전 구조에 따라 분기한다.
  - **V1 ~ V3** *(단일 프롬프트 구조)*: `auto_confirm_drafts`·`Critic` 연쇄 호출을 생략하고 1회 호출 응답 내에서 모순·리스크 지적 여부를 평가
  - **V4** *(역할 분리 구조)*: `Planner` 실행 → 추출 초안 자동 확정(`auto_confirm_drafts`) → `Critic` 연쇄 호출로 실행하고 **누적 토큰·누적 응답 시간**을 합산 기록

## 🔌 백엔드 `experiments.run` I/O 계약 요약
- **재귀 로딩**: `scenarios/` 하위를 재귀 탐색(`rglob("*.json")`)해 `dataset` 및 `track` 필드로 필터링 (`README.md` 제외)
- **버전 필터링**: 시나리오 JSON의 `applicable_versions` 목록에 포함된 버전만 해당 시나리오 실행
- **역할·상태 제어**: 시나리오 JSON의 `execution` 객체(`target_roles`, `auto_confirm_drafts`, `auto_confirm_suggestions`, `invoke_critic_after_confirm`, `invoke_evaluator_on_complete`, `invoke_writer_on_complete`) 및 각 턴의 `action`에 따라 호출 제어
- **로그 출력**: 원본 응답 및 입력 프롬프트 전문은 `JSONL`, 지표 집계는 `CSV`로 저장하며 `scenario_id`, `dataset`, `track`, `repeat_index`, `prompt_tokens`, `completion_tokens`, `reasoning_tokens`, `estimated_cost_usd`, `generation_params` 필드를 포함

## 📋 공식 기획서 10개 섹션 & 6대 지표
- **10개 섹션 및 채점 체크리스트**: [checklist_10.md](rubrics/checklist_10.md)
- **6대 핵심 지표 계산식 및 판정 기준**: [metrics_rubric.md](rubrics/metrics_rubric.md)

## ✅ 시나리오 검증 실행

```bash
python scripts/validate_scenarios.py
```
