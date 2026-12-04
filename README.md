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
| **Track A (단일 턴)** | `V1` ~ `V4` | 누락 요소 탐지율, 모순 탐지율, 정보 왜곡률, 기획 완성도(체크리스트 충족률), 응답 시간 |
| **Track B (다중 턴)** | `V3`(대화 이력만) vs `V4` | 문맥 유지율, 중복 질문 발생률, 질문 적절성, 기획 완성도 |

### 3. 공정 비교 조건
- **모델 및 생성 파라미터 고정**: 전 버전 동일 모델 ID 및 동일 추론 설정 사용
- **반복 실행**: 시나리오당 **3회 반복** 후 평균·표준편차 기록
- **비용 관리**: 목표 예산 **\$5 이내** (최대 \$10)
- **로그 형식**: 원본 응답 및 입력 프롬프트 전문은 `JSONL`, 지표 집계 및 분석은 `CSV`(Pandas)로 관리
- **JSON 처리**: V1은 자유 텍스트, V2~V4는 서비스와 동일하게 Structured Outputs(스키마 강제) 적용

## 📋 공식 기획서 10개 섹션 & 6대 지표
- **10개 섹션 및 채점 체크리스트**: [checklist_10.md](rubrics/checklist_10.md)
- **6대 핵심 지표 계산식 및 판정 기준**: [metrics_rubric.md](rubrics/metrics_rubric.md)

## ✅ 시나리오 검증 실행

```bash
python scripts/validate_scenarios.py
```
