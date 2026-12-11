# 📊 IDEON 전체 검증 과정 및 최종 평가 결과 종합 보고서 (12/05 ~ 12/11)

- **작성일**: 2026-12-11
- **검증 기간 · 누적 규모**: 2026-12-05 ~ 2026-12-09 (총 **6개 실험 라운드**, **162 runs / 480 LLM calls**)
- **안정성 · 누적 비용**: API 장애 및 JSON/Pydantic 스키마 파싱 실패 **0건** (서버 비즈니스 규칙 위반 8건 별도 추적), 전체 누적 비용 **\$1.4931** (목표 예산 \$5.00 대비 29.9%)
- **세부 근거 보고서**:
  - 1차 모델 선정(12/05): [model_selection_report_1205.md](../model_selection/model_selection_report_1205.md)
  - 2차 4모델 + 보조 검증(12/06): [model_selection_report_1206.md](../model_selection/model_selection_report_1206.md)
  - 2차 프롬프트 튜닝 검증(12/09): [luna_prompt_tuning_report_1209.md](../model_selection/luna_prompt_tuning_report_1209.md)
  - 최종 본실험 확정 보고서(12/09): [eval_final_report_1209.md](eval_final_report_1209.md)

---

## 1. 개요 및 전체 검증 타임라인

본 보고서는 서비스 기획 고도화 챗봇 **IDEON**의 LLM 모델 선정(`12/05`~`12/06`), 모델 맞춤형 프롬프트 튜닝 및 동결(`12/09`), 그리고 비공개 평가셋을 활용한 최종 본실험(`12/09`)까지의 전 검증 과정과 최종 결과를 하나로 통합 정리한 문서이다.

| 회차 | 일자 | 단계 / 실험 목적 | 실행 폴더 | Runs / Calls | 비용 (USD) | 핵심 결론 |
| :---: | :---: | --- | --- | :---: | :---: | --- |
| 1 | 12/05 | 1차 모델 비교 (`gpt-6.1-terra` vs `gpt-5.4-mini`) | [run_20261205_v4](../model_selection/run_20261205_v4/) | 18 / 66 | \$0.3099 | `Terra`가 문맥·누락에서 우위이나 속도가 1.7배 느리고 모순을 `UNCLEAR`/`MISALIGNED`로 약화 분류 → PR #2(`3e4aefc`) 1차 튜닝 |
| 2 | 12/06 | 2차 4모델 종합 비교 (`Hydrogen`, `Luna`, `Terra`, `mini`) | [run_20261206_v4_tuned](../model_selection/run_20261206_v4_tuned/) | 36 / 132 | \$0.7763 | `Hydrogen` 품질 1위(비용 24.2배), **`Luna` 최속·최저가 + 모순 86.7%**, `mini` 최하위 탈락 |
| 3 | 12/06 | 보조 검증 ① `Terra (medium)` 추론 상향 | [run_20261206_terra_medium](../model_selection/run_20261206_terra_medium/) | 9 / 33 | \$0.1813 | 추론 토큰 4배 증가에도 `dev_02` 익명 모순 0/3회 전패 + 속도 7.75s 악화 → 제외 |
| 4 | 12/06 | 보조 검증 ② `V1` 천장 효과 (`Hydrogen` vs `Luna`) | [run_20261206_v1_ceiling_check](../model_selection/run_20261206_v1_ceiling_check/) | 12 / 12 | \$0.0742 | `Hydrogen` V1 천장(누락 98.7%, 모순 Recall 100%) 확인 vs `Luna` V1→V4 변별력 뚜렷 → **`gpt-6-luna` 확정** |
| 5 | 12/09 | `Luna` 맞춤 2차 프롬프트 튜닝 & 동결 | [run_20261209_v4_luna_tuned](../model_selection/run_20261209_v4_luna_tuned/) | 9 / 33 | \$0.0196 | 누락 86.5%→96.3%, 문맥 90%→100%, 조기 DONE 0건 → `ca5400e`/`93d58f8` 동결 |
| 6 | 12/09 | **최종 본실험(Eval, 비공개 8종, `V1`~`V4`)** | [run_20261209_eval_luna](../experiments/run_20261209_eval_luna/) | **78 / 204** | **\$0.1318** | Schema 통과 100%, V4 누락 `95.2%`·멀티 턴 이슈 Recall `100%` 입증 + 구조적 2대 한계 도출 |
| **누적** | **12/05~09** | **전체 검증 합계** | **6개 라운드** | **162 / 480** | **\$1.4931** | **목표 예산 \$5.00 대비 29.9% 소진 · API 장애 / 스키마 파싱 실패 0건** |

---

## 2. 평가 체계 및 실험 설계

### 2.1 데이터 분리 및 공정 통제 원칙
1. **`dev` / `eval` 데이터셋 엄격 분리**:
   - `scenarios/dev/` **3종**: 모델 비교 및 프롬프트 튜닝 전용 (`dev_01_missing_info`, `dev_02_contradiction`, `dev_03_multi_turn_context`).
   - `scenarios/eval/` **비공개 8종**: 본실험 직전까지 프롬프트 수정에 일절 사용하지 않고 로컬 비공개로 유지 (`Track A` 단일 턴 5종 + `Track B` 멀티 턴 3종).
2. **출력 형식 통일 (`Structured Outputs`)**:
   - Baseline인 `V1`부터 `V4`까지 모두 JSON 스키마 강제(`strict=True`, `schemas_single.json` / `schemas_v4.json`)를 적용해 형식 오류 변수를 제거하고 순수 추론·프롬프트 내용의 효과만 비교했다.
3. **블라인드 선채점 및 3회 반복**:
   - 매 실험에서 `seed=42` 난수로 모델·버전 식별자를 `item_001`~`item_N`으로 마스킹하고, 채점표를 완전히 채운 뒤에만 `blind_key.json`을 복호화해 확증 편향을 배제했다. 모든 시나리오는 3회 반복 평균(Mean±SD)으로 집계했다.
4. **표준 루브릭 체계**:
   - [checklist_10.md](../../rubrics/checklist_10.md): 공식 기획서 10개 섹션(`SERVICE_OVERVIEW` ~ `RISKS_AND_CONSIDERATIONS`)의 최소 포함 요소 기준 `0 / 0.5 / 1`점 (총점 10점).
   - [metrics_rubric.md](../../rubrics/metrics_rubric.md): 누락 탐지 P/R/F1, 모순·리스크 P/R/F1, 문맥 유지율, 질문 적절성(0~3), 환각률, 기획 완성도(0~10) + 6대 오류 태그(`MISSING_FAIL`, `CONTRADICTION_FAIL`, `CONTEXT_DROP`, `HALLUCINATION`, `DUPLICATE_Q`, `SCHEMA_FAIL`).

### 2.2 비교 버전(`V1` ~ `V4`) 아키텍처 정의

| 버전 | 구조 / 프롬프트 | 입력 구성 | 비교 목적 및 적용 트랙 |
| :---: | --- | --- | --- |
| **V1** | 단일 프롬프트 (`v1/single.md`) | 사용자 메시지 1개 | **Baseline**: 최소 지시·10개 항목명·이슈 유형명만 제시 (**Track A**) |
| **V2** | 단일 프롬프트 (`v2/single.md`) | 사용자 메시지 1개 | V1 + **컨설턴트 Role, 10개 항목 최소 포함 요소, 이슈 점검 조합, 금지 규칙, One-shot 예시** (**Track A**) |
| **V3** | 단일 프롬프트 (`v3/single.md`) | **대화 이력** + 사용자 메시지 | V2 + **멀티 턴 대화 이력·중복 질문 방지·수정/취소 덮어쓰기·`DONE` 규칙** (최종 기획서만 공용 `Writer` 사용, **Track A & Track B 대조군**) |
| **V4** | **5역할 파이프라인** (`planner`, `interviewer`, `critic`, `evaluator`, `writer`) | **구조화된 기획 상태(JSON)** + 대화 이력 + 사용자 메시지 | **서비스 기본값**: 역할 분리 + 상태(`CONFIRMED`/`DRAFT`/`EMPTY`) 직접 전달 (**Track A & Track B 실험군**) |

---

## 3. 모델 선정 과정 및 확정 근거 (`12/05` ~ `12/06`)

### 3.1 1차 비교 (`12/05`) 및 1차 프롬프트 튜닝 (`3e4aefc`)
- `gpt-6.1-terra` vs `gpt-5.4-mini` (`run_20261205_v4`, `dev` 3종 × 3회 = 66 calls, \$0.3099):
  - `Terra`가 Track B 문맥 유지(`100.0%` vs `86.7%`)와 누락 F1(`88.0%` vs `78.3%`)에서 앞섰으나, 호출당 응답 시간이 1.7배 느렸고(`6.59s` vs `3.91s`), `dev_02` 익명 모순을 3/3회 모두 `CONTRADICTION`이 아닌 `UNCLEAR`/`MISALIGNED`로 약화 분류했다.
  - 이에 백엔드 PR #2(`3e4aefc`)에서 `planner.md`(과잉 배치 억제·단편 `FEASIBILITY` 확정 금지)와 `critic.md`(5단계 판정 순서, `CONTRADICTION > MISSING/UNCLEAR`)를 1차 보완했다.

### 3.2 2차 4모델 종합 비교 (`12/06`, 132 calls, \$0.7763)

| 모델 | 누락 탐지 Micro F1 | 모순·리스크 Micro F1 *(Recall)* | 문맥 유지 *(전체 / B)* | 질문 *(3점)* | 환각률 | 호당 평균 / p95 | 33호출 비용 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`gemini-4-hydrogen`** | 96.3% | **96.8%** *(100.0%)* | **100.0% / 100.0%** | **3.00** | 0.0% | 7.34s / 9.72s | \$0.4362 *(24.2x)* |
| **`gpt-6-luna`** | 86.5% | **86.7%** *(86.7%)* | 90.0% / 93.3% | 2.89 | 0.0% | **4.16s / 5.85s** | **\$0.0180 *(1.0x)*** |
| **`gpt-6.1-terra`** | **97.6%** | 60.6% *(66.7%)* | **100.0% / 100.0%** | **3.00** | 0.0% | 6.19s / 8.10s | \$0.1590 *(8.8x)* |
| **`gpt-5.4-mini`** | 92.3% | 69.0% *(66.7%)* | 83.3% / 73.3% | **3.00** | 1.8% | 4.19s / 6.20s | \$0.1630 *(9.1x)* |

- **`gpt-5.4-mini` 탈락**: `dev_03` 3회 연속 제약 유실·내부 모순(`예약금 결제 검토 중` 잔존)을 일으키고 비용도 `Luna`의 9배(\$0.1630)에 달해 후보에서 제외했다.

### 3.3 보조 검증 2종 및 `gpt-6-luna` 최종 확정 근거
1. **보조 검증 ① `Terra` 추론 강도 상향 (`low → medium`, 33 calls, \$0.1813)**:
   - `Critic` 평균 추론 토큰이 4배(47→193) 늘었지만 `dev_02` 핵심 익명 모순을 **여전히 0/3회 전패**하고, 호출당 응답 시간만 `7.75초 / p95 11.25초`로 `Hydrogen`보다 느려졌다. 이는 외부 벤치마크(AA-Omniscience)에서 확인된 `Terra`의 보수적 유보(Conservative Abstention) 성향과 일치하여 후보에서 제외했다.
2. **보조 검증 ② `V1` 천장 효과(Ceiling Effect) 점검 (`Hydrogen` vs `Luna`, Track A 12 calls, \$0.0742)**:

| 지표 (`dev_01` + `dev_02`) | `Hydrogen` **V1** | `Hydrogen` **V4** | `Luna` **V1** | `Luna` **V4** |
| --- | :---: | :---: | :---: | :---: |
| **누락 탐지 F1** *(`dev_02` Recall)* | **98.7%** *(93.3%)* | 96.0% *(80.0%)* | 80.0% *(13.3%)* | **87.0%** *(40.0%)* |
| **모순·리스크 Precision / Recall** | 75.0% / **100%** | **100%** / **100%** | 57.1% / 88.9% | **88.9%** / 88.9% |
| **이슈 3개 상한 규칙 위반** | 3/3회 *(매번 4개)* | 0회 | 3/3회 *(6·4·4개)* | 0회 |

- **최종 모델 확정**: `gemini-4-hydrogen`은 최소 지시 `V1`에서부터 누락 F1 `98.7%`·모순 Recall `100%`의 천장 효과가 나타나 `V1→V4` 프롬프트 개선 변별력이 가려지고 비용도 24.2배(\$0.4362)였다. 반면 **`gpt-6-luna`**는 `V1→V4` 개선 효과가 선명히 드러나며 최고 속도(`4.16s`)·최저 비용(\$0.0180)·OpenAI 3종 중 모순 F1 1위(`86.7%`)를 기록해 본실험 단일 모델로 최종 확정했다.

---

## 4. `gpt-6-luna` 맞춤 2차 프롬프트 튜닝 및 동결 (`12/09`)

12/06 검증에서 확인된 `Luna`의 `dev` 오류 6종(A~F: 제약 누락, `dev_02` 과잉 배치, `suggestions` >2개 초과, 조기 `DONE`, `Writer` 기능 누락, `Critic` 누락 미지적)을 보완한 백엔드 PR #12(`ca5400e`)를 동일 `dev` 3종 × 3회(33 calls, \$0.0196)로 재검증했다.

| 지표 (`gpt-6-luna`, `dev` 3종) | 튜닝 전 (`12/06`) | 튜닝 후 (`12/09`, PR #12) | 변화 및 결과 |
| --- | :---: | :---: | --- |
| **누락 탐지 Micro F1** `[Macro]` | 86.5% `[74.6%]` | **96.3%** `[96.3%]` | **+9.8%p** |
| **모순·리스크 Micro F1** *(Recall)* | 86.7% *(86.7%)* | **87.5%** *(93.3%)* | Recall 13/15 → 14/15 |
| **문맥 유지율 *(전체 / Track B)*** | 90.0% / 93.3% | **100.0% / 100.0%** | **+10.0%p / +6.7%p** (`CONTEXT_DROP` 3→0건) |
| **질문 적절성 *(조기 `DONE`)*** | 2.89 *(1건)* | **3.00 *(0건)*** | **완전 해소** |
| **`suggestions` 상한(>2) 위반** | 1건 | **0건** | **완전 해소** |
| **오류 태그 총합** | **9건** (`M:4, Ctx:3, Con:2`) | **4건** (`M:3, Con:1`) | **-5건 (-55.6%)** |

- **공식 프롬프트 동결 (PR #13, `93d58f8`)**: 잔여 2건(`dev_02` `SOLUTION_STRATEGY` 과잉 배치, r3 무료↔영양사 비용 모순 누락 1건)은 단일 `dev` 시나리오 특이 현상이어서 추가 수정 시 과적합 위험이 크다고 판단해 **`ca5400e` 상태로 V1~V4 프롬프트 및 스키마 전체를 고정(Freeze)**하고 본실험으로 진입했다. (PR #13은 `CHANGELOG.md`와 `README.md` 문서 갱신만 포함하며 프롬프트·스키마 변경 없음 확인 완료.)

---

## 5. 최종 본실험(Eval) 결과 분석 (`12/09`, 비공개 8종)

- **실행 개요**: 확정 모델 `gpt-6-luna` (`reasoning_effort="low"`), 고정 프롬프트([prompts/eval_frozen_ca5400e](../../prompts/eval_frozen_ca5400e/)), 비공개 `scenarios/eval/` 8종 × 3반복 = **78 runs / 204 calls**, **Schema Pass Rate `100.0%`**, **API Error 0건**, 총 비용 **\$0.131784**.

### 5.1 Track A (`V1` ~ `V4`, 단일 턴 60 runs)

| 지표 (각 15 runs) | V1 (Bare Single) | V2 (+CoT/Rules) | V3 (+Checklist/Guard) | V4 (Planner + Critic) |
| --- | :---: | :---: | :---: | :---: |
| Runs / LLM Calls | 15 / 15 | 15 / 15 | 15 / 15 | 15 / 27 |
| **Missing Micro P / R / F1** | 100.0% / 69.7% / **82.1%** | 100.0% / 56.1% / **71.8%** | 100.0% / 51.5% / **68.0%** | 100.0% / 90.9% / **95.2%** |
| Missing Macro F1 *(TP/GT)* | 79.4% *(46/66)* | 66.8% *(37/66)* | 61.8% *(34/66)* | **93.8%** *(60/66)* |
| **Issue Total Micro P / R / F1** | 62.2% / 95.8% / **75.4%** | 81.8% / 75.0% / **78.3%** | 75.0% / 75.0% / **75.0%** | 56.7% / 70.8% / **63.0%** |
| Issue Macro F1 *(TP/FP/GT)* | **82.3%** *(23/14/24)* | 80.4% *(18/4/24)* | 77.4% *(18/6/24)* | 68.9% *(17/13/24)* |
| **Contradiction / Risk Micro F1** | 88.9% / **88.9%** | **100.0%** / 60.9% | **100.0%** / 66.7% | 76.2% / 54.5% |
| 정상 시나리오(`eval_a_05`) Issue FP | 5건 | **2건** | **2건** | 5건 |
| `eval_a_01` Critic OFF 시 이슈 오발행 | 2/3회 (3건) | **0건** | **0건** | **0건** |
| 문맥 유지 / 질문(0~3) / 환각률 | 100.0% / 3.00 / 0.0% | 100.0% / 3.00 / 0.0% | 100.0% / 3.00 / 0.0% | 100.0% / 3.00 / 0.0% |
| Input Reflection Fidelity (0~1) | 0.78 ± 0.21 | **0.90 ± 0.12** | 0.88 ± 0.11 | 0.86 ± 0.09 |
| Partial Extraction Accuracy (0~1) | 0.95 ± 0.09 | **1.00 ± 0.00** | 0.96 ± 0.14 | 0.82 ± 0.23 |
| 서버 규칙 위반 (calls / items) | 5 / 6 | **0 / 0** | 1 / 1 | 2 / 2 |
| Call Latency Mean / p95 (ms) | 8,038 / 10,254 | 7,754 / 10,027 | 8,617 / 12,120 | **5,074 / 6,667** |
| Total Cost (USD) | \$0.010022 | \$0.012121 | \$0.012976 | \$0.015854 |

![Track A V1~V4 Metrics](charts/track_a_v1_v4_metrics.png)

- **핵심 발견**: 단일 프롬프트(`V1` 82.1% → `V2` 71.8% → `V3` 68.0%)는 규칙·예시가 늘어날수록 오히려 미언급 섹션까지 `drafts`에 과잉 추론해 누락 탐지가 하락했다. 반면 **V4**는 `Planner`를 분리하면서 **Missing Micro F1 `95.2%`**로 급반등했고 호당 응답 속도도 `5,074ms`로 가장 빨랐다. 다만 `Critic` 분리는 정상 기획서(`eval_a_05` FP 5건) 및 비본질 리스크까지 과잉 지적하는 경향으로 이어져 단일 턴 Issue Micro F1은 **V2(`78.3%`, 모순 F1 `100.0%`, 규칙 위반 0건)**가 가장 높았다.

### 5.2 Track B (`V3` vs `V4`, 멀티 턴 18 runs / 132 calls)

| 지표 (각 9 runs) | V3 (Single + Checklist + Guard) | V4 (5-Role Multi-Agent Pipeline) | 비교 해석 |
| --- | :---: | :---: | --- |
| Runs / LLM Calls | 9 / 60 | 9 / 72 | - |
| **Missing F1 / 질문(0~3) / 중복 질문** | **100.0% / 3.00 / 0.0%** | **100.0% / 3.00 / 0.0%** | 양 버전 전 항목 만점 |
| **Issue (T6) Micro P / R / F1** | **63.6%** / 77.8% / **70.0%** | 45.0% / **100.0%** / 62.1% | V3 정밀도 우세 vs **V4 재현율 100%(9/9)** |
| Issue (T6) Macro P / R / F1 | 44.4% / 66.7% / 66.7% | 48.1% / **100.0%** / **82.2%** | 시나리오 균등 평균(Macro F1)은 V4 우세 |
| 정상(`eval_b_03`) T6 Issue FP | **4건** | 7건 | V4 `Critic` 매회 1~3건 과탐 |
| **Context Retention (Micro)** | **97.4%** (38/39) | 94.9% (37/39) | V3 1건 유실 vs V4 2건 유실 |
| **Hallucination Rate** | **0.0%** (0/87) | 1.3% (1/79) | V4 `item_001` Stale Draft 1건 |
| **Plan Completeness (0~10)** | **8.56 ± 1.13** | 7.83 ± 1.77 | V4 `eval_b_02` 보수적 이월 영향 |
| **Call Latency Mean / p95 (ms)** | 6,019 / 7,656 | **4,470 / 6,774** | 역할 분리로 V4 호당 25.7% 단축 |
| **Run Total Latency Mean±SD (ms)** | 40,127 ± 7,439 | **35,763 ± 7,832** | 호출이 많아도 **V4 총 소요 시간 10.9% 빠름** |
| Total Cost (USD) | **\$0.039610** | \$0.041201 | 사실상 동등 (차이 \$0.0016) |

![Track B V3 vs V4 Metrics](charts/track_b_v3_v4_metrics.png)

- **누적 이슈 및 `Evaluator` 일치도**: `eval_b_02_passive_vague_user` Turn 5에서 V3 `Single`은 3회 중 2회(`item_036`, `item_002`) 핵심 `FEASIBILITY` 누락을 놓쳐 `issues=[]`를 냈으나, **V4 `Critic`은 3/3회 전건 포착**했다. 10개 섹션 완비 시나리오(`eval_b_03`)에서는 V3·V4 모두 수동 완성도 평균 **9.83/10**을 기록했고, V4 `Evaluator` 자체 점수도 **9.0~9.5/10**으로 ±0.5점 이내의 높은 일치도를 보였다.

### 5.3 `dev` vs `eval` 일반화 비교 및 지연·비용 분포

| 지표 (V4 `gpt-6-luna` 기준) | `dev` 2차 튜닝 (12/09) | `eval` 본실험 (12/09) | 일반화 판정 |
| --- | :---: | :---: | --- |
| Schema Pass / 질문 적절성 | 100.0% / 3.00 | 100.0% / 3.00 | 완전 일반화 |
| Missing Micro F1 | 96.3% | **Track A 95.2% / Track B 100.0%** | 미지 시나리오에서도 우수 성능 유지 |
| 호출당 평균 지연 | 5.17초 | Track A **5.07초** / Track B **4.47초** | 안정적 응답 속도 유지 |
| Issue Micro F1 *(Recall)* | 87.5% *(93.3%)* | A 63.0% *(70.8%)* · B 62.1% *(100.0%)* | 복합 정책·정상 스펙에서 `Critic` FP 증가 |
| Context Retention / 환각률 | 100.0% / 0.0% | Track B 94.9% / 1.3% (1/79) | 3개 섹션 동시 수정 병목(`item_001`) 노출 |

![Latency and Cost by Version](charts/latency_cost_by_version.png)

---

## 6. 오류 분석 및 구조적 한계

### 6.1 오류 태그 분포 및 서버 규칙 위반 (총 8 calls / 9 items)

| 오류 태그 | Track A (`V1/V2/V3/V4`, 각 15) | Track B (`V3/V4`, 각 9) | 핵심 발생 양상 |
| --- | :---: | :---: | --- |
| `MISSING_FAIL` | 11 / 11 / 11 / **6** | **0 / 0** | `V1~V3` 미언급 섹션 과잉 `drafts`; `V4` 절반 감소 |
| `CONTRADICTION_FAIL` | **1** / 6 / 6 / 6 | 2 / **0** | `V2~V4` 세부 Risk 미탐·오탐; Track B `V3` `issues=[]` 2건 |
| `CONTEXT_DROP` | 0 / 0 / 0 / 0 | 1 / 2 | `item_050`(V3), `item_001`·`item_016`(V4) |
| `HALLUCINATION` | 0 / 0 / 0 / 0 | 0 / 1 | `item_001`(V4) Writer 내 철회 기능 잔존 |
| `DUPLICATE_Q` / `SCHEMA_FAIL` | 0 / 0 / 0 / 0 | 0 / 0 | 전 구간 0건 |

![Error Tags Distribution](charts/error_tags_by_version.png)

- **서버 규칙 위반 (`validate_rules`, 8 calls)**: `V1` 5건(`item_059` issues 5개 등), `V3` 1건(`item_063` categories 4개), `V4 Critic` 2건(`item_057`·`item_011` — `eval_a_04` 이슈 `categories` 길이 4~5개 초과). `V2` 및 Track B 전체는 0건.

### 6.2 실제 로그 기반 핵심 실패 사례 및 근본 원인

1. **`CONTEXT_DROP` + `HALLUCINATION` — `item_001` (`V4`, `eval_b_01_constraint_revision` rep 2)**:
   - **현상**: 최종 `Writer`의 `[CORE_FEATURES]`에 *"러닝 중 실시간 GPS 위치 공유 기능은 검토 중임"*이 남아 `[MVP_SCOPE]`의 *"실시간 GPS 위치 공유, 모바일 앱은 제외함"*과 충돌·환각을 일으키고 확정 3기능 목록(`c4`)이 누락됨.
   - **원인**: Turn 1 `Planner`가 GPS 검토를 `CORE_FEATURES`에 적었고, Turn 4에서 사용자가 GPS 제외 + 무료 전환 + 3기능 확정을 동시에 수정(3개 섹션 영향)했으나, `InterviewerOutput`의 **`MAX_SUGGESTIONS=2` 상한** 때문에 Turn 4 Interviewer가 `SERVICE_OVERVIEW`·`MVP_SCOPE`만 갱신하고 `CORE_FEATURES`를 고치지 못해 Stale Draft가 `Writer`까지 전달되었다.
2. **`CONTEXT_DROP` — `item_050` (`V3`, `eval_b_01` rep 3) & `item_016` (`V4`, `eval_b_02` rep 1)**:
   - `item_050`(V3): Turn 4 `MVP_SCOPE` 덮어쓰기 과정에서 `"오픈채팅 외부 이동 없음"`(`c2`) 조건 탈락.
   - `item_016`(V4): Turn 2 사용자 회피 이후 Turn 5 `FEASIBILITY` 이월로 `"안드로이드 1개 플랫폼"`(`c1`) 미반영(`completeness` 5.5).
3. **`CONTRADICTION_FAIL` 및 정상 스펙 과탐 — `item_018` (`V4`), `item_036` (`V3`), `item_017` (`V4`)**:
   - `item_018`(V4 `eval_a_02` rep 1): 정책 모순 2종은 정탐했으나 3번째 GT 리스크(`인사평가 제보 위축`) 대신 `"파일럿 범위 과다"` 오탐.
   - `item_036`(V3 `eval_b_02` rep 1): `FEASIBILITY` 미정 상태를 적고도 `issues=[]` 반환.
   - `item_017`(V4 `eval_b_03` rep 1): 10개 섹션 완비 정상 기획서에서 `"완전 무료"`와 `"월말 정산 리마인드 이메일 발송"`을 `CONTRADICTION`으로 오탐.
4. **과잉 `drafts` vs `categories` 규칙 위반 — `item_037` (`V2`), `item_040` (`V3`), `item_057` (`V4`)**:
   - `V2`·`V3`은 10개 섹션 전부를 `drafts`로 채워 `missing_categories=[]` 발생; `V4`는 `eval_a_04` Critic 2회(`item_057` 5개, `item_011` 4개)에서 `categories` 4~5개 나열(허용 1~3개 초과) 규칙 위반.

---

## 7. 종합 결론 및 향후 개선 방향

### 7.1 종합 결론
1. **데이터 기반 모델 선정 완료**: 4개 모델(`Terra`, `mini`, `Hydrogen`, `Luna`)과 2종의 보조 검증을 통해 `Terra`의 보수적 유보 성향과 `Hydrogen`의 V1 천장 효과·24배 비용 부담을 실증하고, 프롬프트 변별력·최고 속도(`4.16~5.07s`)·최저 비용(\$0.13/본실험)을 갖춘 **`gpt-6-luna`**를 최종 모델로 확정했다.
2. **역할 분리(`V4`)의 효과와 트레이드오프 규명**: 단일 프롬프트(`V1`~`V3`)가 지시 증가에 따라 누락 탐지(`82.1%→68.0%`)가 무너지는 한계를 `V4` 역할 분리가 **`95.2%`**로 극복했고, 멀티 턴에서도 이슈 재현율 **`100%`**와 전체 세션 속도 **`-10.9%`** 개선을 달성했다. 반면 비공개 `eval` 검증을 통해 `Critic` 과탐(Precision 하락) 및 `MAX_SUGGESTIONS=2` 병목이라는 실서비스 직전 핵심 개선 과제를 도출했다.

### 7.2 후속 개선 과제 (Post-Eval Action Items)

| 우선순위 | 대상 | 개선 내용 | 기대 효과 |
| :---: | --- | --- | --- |
| **P1** | `Critic` | 정상 기획서 무이슈(`issues=[]`) 기준 강화 + 사소한 운영 비용 오탐 억제 + `categories` 1~3개 가드레일 보강 | Track A/B Issue Precision 향상 및 규칙 위반 0건 |
| **P2** | `Interviewer` · `Writer` | 제약 수정 시 `MAX_SUGGESTIONS=2` 상한으로 남은 타 섹션 Stale Draft 정리 또는 `Writer`에 **최신 턴·제외 목록 우선(Conflict-Override)** 규칙 추가 | 멀티 턴 `CONTEXT_DROP` 및 Stale Draft 환각 제거 |
| **P3** | `Interviewer` · `Evaluator` · 라우팅 | 수동적 회피 후 섹션 이월 완화, `Evaluator` `PROBLEM_DEFINITION` 채점 보정, 실서비스 배포 시 `Critic`만 고정밀 모델(`Hydrogen`)을 쓰는 **혼합 라우팅** 검토 | 기획서 완성도 상승 및 정밀 비평 보강 |

---

### 산출물 인덱스
- **종합 정리 보고서 (본 문서)**: [ideon_evaluation_comprehensive_report_1211.md](ideon_evaluation_comprehensive_report_1211.md)
- **본실험 확정 보고서**: [eval_final_report_1209.md](eval_final_report_1209.md) · [report.md](../experiments/run_20261209_eval_luna/report.md)
- **차트 (4종)**: [track_a_v1_v4_metrics.png](charts/track_a_v1_v4_metrics.png) · [track_b_v3_v4_metrics.png](charts/track_b_v3_v4_metrics.png) · [error_tags_by_version.png](charts/error_tags_by_version.png) · [latency_cost_by_version.png](charts/latency_cost_by_version.png)
- **모델 선정·튜닝 보고서**: [model_selection_report_1205.md](../model_selection/model_selection_report_1205.md) · [model_selection_report_1206.md](../model_selection/model_selection_report_1206.md) · [luna_prompt_tuning_report_1209.md](../model_selection/luna_prompt_tuning_report_1209.md)
