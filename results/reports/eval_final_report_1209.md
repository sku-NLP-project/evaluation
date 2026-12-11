# 📊 IDEON 본실험(Eval) 최종 평가 및 오류 분석 보고서 (`gpt-6-luna`, 2026-12-09)

- **상태**: **✅ 본실험 최종 확정 (Finalized)**
- **작성일**: 2026-12-09
- **확정 모델 · 추론 설정**: `gpt-6-luna`, `reasoning_effort="low"`, OpenAI Structured Outputs (`strict=True`)
- **고정 프롬프트 기준**: `sku-NLP-project/backend` `develop` PR #12 (`ca5400e`) 프롬프트·스키마 스냅샷([prompts/eval_frozen_ca5400e](../../prompts/eval_frozen_ca5400e/)) — PR #13 (`93d58f8`, `CHANGELOG.md`·`README.md` 공식 고정 선언) 이후 프롬프트·스키마 변경 없음 확인 완료
- **직전 튜닝 검증**: [luna_prompt_tuning_report_1209.md](../model_selection/luna_prompt_tuning_report_1209.md)
- **원자료 및 자동 집계**: [run_20261209_eval_luna](../experiments/run_20261209_eval_luna/), [report.md](../experiments/run_20261209_eval_luna/report.md)

---

## 1. Executive Summary

본 보고서는 비공개 평가 시나리오 8종(`scenarios/eval/`, Track A 단일 턴 5종 + Track B 멀티 턴 3종)을 대상으로 확정 모델 **`gpt-6-luna`** 와 고정 프롬프트(`V1`~`V4`)를 비교·검증한 **IDEON 최종 본실험(Eval) 확정 리포트**이다.

1. **운영 안정성 및 비용**: 전체 **78 runs / 204 LLM calls**에서 **Schema Pass Rate `100.0%`**, **API Error `0건`**을 달성했고, 총 비용은 **\$0.131784**(예산 상한 \$5.00 대비 2.6%)로 매우 경제적이었다.
2. **Track A (`V1` → `V4` 단일 턴, 60 runs)**:
   - **누락 항목 탐지(Missing Detection)**: 단일 프롬프트(`V1` 82.1% → `V2` 71.8% → `V3` 68.0%)는 지시가 길어질수록 미언급 섹션까지 `drafts`에 과잉 추론해 성능이 하락했으나, `Planner` 역할을 분리한 **V4가 Micro F1 `95.2%`(60/66, Precision `100.0%`)**로 압도적 1위를 기록했다.
   - **이슈 탐지(Issue Detection)**: 균형·정밀도는 **V2(Micro F1 `78.3%`, Contradiction `100.0%`)**가 가장 높았으며, V4 `Critic`은 정상 시나리오(`eval_a_05` FP 5건) 및 비중 낮은 리스크까지 과잉 지적해 Micro F1 `63.0%`(Precision `56.7%`)로 하락했다.
3. **Track B (`V3` vs `V4` 멀티 턴, 18 runs / 132 calls)**:
   - **공통 만점 지표**: V3·V4 모두 **Missing F1 `100.0%`**, **질문 적절성 `3.00/3.00`**, **중복 질문 `0.0%`(0/39)**를 기록했다.
   - **득과 실의 명확한 트레이드오프**: **V4**는 마지막 Critic 턴에서 **이슈 재현율 `100.0%`(9/9)**(V3 `77.8%`)와 **더 빠른 Run 총 응답 속도(`35,763ms` vs V3 `40,127ms`)**를 달성했다. 반면 V3는 `eval_b_03` 과탐 최소화(4 FP vs V4 7 FP), 높은 기획서 완성도(**`8.56 ± 1.13`** vs V4 `7.83 ± 1.77`), 문맥 유지율(**`97.4%`** vs V4 `94.9%`), 환각 **0.0%**에서 우위를 보였다.
4. **구조적 원인 규명**: V4 멀티 턴 환각·문맥 유실 1건(`item_001`)은 `InterviewerOutput`의 **`MAX_SUGGESTIONS=2` 상한**으로 3개 섹션 동시 수정 시 `CORE_FEATURES`가 갱신되지 않아 Turn 1 초안(`실시간 GPS 위치 공유 기능은 검토 중`)이 `Writer`까지 잔존한 구조적 병목 때문임을 로그 레벨에서 확인했다.

> **총평**: **단일 프롬프트(`V1`~`V3`)**는 규칙이 추가될수록 이슈 정밀도(`V2` 모순 F1 `100%`)는 좋아졌지만 한 모델에 모든 역할을 몰아준 탓에 **누락 탐지가 `68.0%`까지 무너졌다**. **V4 역할 분리**는 **누락 탐지(`95.2%`), 멀티 턴 이슈 재현율(`100%`), 응답 속도(`-10.9%`)**를 구조적으로 개선했으며, 비공개 `eval`을 통해 **Critic 정상 기획서 과탐 억제** 및 **제약 수정 시 Stale Draft 정리**라는 실서비스 직전 핵심 개선 과제를 도출했다.

---

## 2. 실험 설계 · 통제 조건 및 V1~V4 버전 정의

### 2.1 실험 통제 조건

| 항목 | 본실험 확정 설정 |
| --- | --- |
| 대상 모델 · 파라미터 | `gpt-6-luna`, `reasoning_effort="low"`, Structured Outputs (`strict=True`) |
| 프롬프트 · 스키마 버전 | `prompts/eval_frozen_ca5400e/` (`backend` `ca5400e` = `93d58f8`과 100% 동일) |
| 평가 데이터셋 | `scenarios/eval/` 비공개 8종 (Track A 단일 턴 5종 + Track B 멀티 턴 3종) |
| 반복 및 실행 규모 | 시나리오 × 버전당 3회 반복 → 총 **78 runs / 204 calls** (Track A 60 runs, Track B 18 runs) |
| 블라인드 채점 규율 | `run_eval_experiment.py`(`seed=42`)로 `item_001`~`item_078` 무작위 마스킹 → 78건 전수 선채점 후 `blind_key.json` 복호화 |
| 채점 루브릭 · 척도 | `rubrics/checklist_10.md`, `rubrics/metrics_rubric.md` (`question_score_avg` `0~3`, `input_fidelity`/`partial_accuracy` `0~1`, `completeness` `0~10`) |
| `eval_a_01` 특이사항 | `invoke_critic_after_confirm=False`이므로 Issue P/R/F1 집계에서 제외(`NaN`)하고, Single 모델의 자발적 이슈 오발행을 3.2절 보조 지표로 별도 집계 |

### 2.2 비교 버전(`V1` ~ `V4`) 구조 비교

| 버전 | 프롬프트 / 스키마 | 전달 입력 | 아키텍처 특징 및 비교 목적 |
| --- | --- | --- | --- |
| **V1** | `v1/single.md` / `schemas_single.json` | 사용자 메시지 1개 | **기본 기준선(Baseline)**: 최소 역할·10개 항목명·이슈 5유형명만 제시 |
| **V2** | `v2/single.md` / `schemas_single.json` | 사용자 메시지 1개 | V1 + **컨설턴트 Role, 10개 항목 최소 포함 요소, 이슈 점검 조합, 금지 규칙, One-shot 예시** |
| **V3** | `v3/single.md` / `schemas_single.json` | **대화 이력** + 사용자 메시지 | V2 + **멀티 턴 대화 이력·중복 방지·수정/취소 덮어쓰기·`DONE` 규칙** (최종 기획서 작성만 공용 `Writer` 사용) |
| **V4** | `v4/{planner,interviewer,critic,evaluator,writer}.md` / `schemas_v4.json` | **구조화 기획 상태(JSON)** + 대화 이력 + 사용자 메시지 | **5역할 분리 + 기획 상태(`CONFIRMED`/`DRAFT`/`EMPTY`) 직접 전달** (실제 서비스 기본값) |

---

## 3. Track A (`V1` ~ `V4`, 단일 턴 60 runs) 정량 분석

### 3.1 핵심 및 보조 지표 비교

| 지표 (Track A, 각 15 runs) | V1 (Bare Single) | V2 (+CoT/Rules) | V3 (+Checklist/Guard) | V4 (Planner + Critic) |
| --- | :---: | :---: | :---: | :---: |
| Runs / LLM Calls | 15 / 15 | 15 / 15 | 15 / 15 | 15 / 27 |
| **Missing Micro P / R / F1** | 100.0% / 69.7% / **82.1%** | 100.0% / 56.1% / **71.8%** | 100.0% / 51.5% / **68.0%** | 100.0% / 90.9% / **95.2%** |
| Missing Macro P / R / F1 | 100.0% / 70.4% / 79.4% | 93.3% / 57.1% / 66.8% | 93.3% / 52.6% / 61.8% | 100.0% / 89.3% / 93.8% |
| Missing TP / FP / GT | 46 / 0 / 66 | 37 / 0 / 66 | 34 / 0 / 66 | 60 / 0 / 66 |
| **Issue Total Micro P / R / F1** | 62.2% / 95.8% / **75.4%** | 81.8% / 75.0% / **78.3%** | 75.0% / 75.0% / **75.0%** | 56.7% / 70.8% / **63.0%** |
| Issue Total Macro P / R / F1 | 55.7% / 96.3% / 82.3% | 76.4% / 74.1% / 80.4% | 70.8% / 74.1% / 77.4% | 59.7% / 72.2% / 68.9% |
| Issue TP / FP / GT | 23 / 14 / 24 | 18 / 4 / 24 | 18 / 6 / 24 | 17 / 13 / 24 |
| **Contradiction Micro P / R / F1** | 88.9% / 88.9% / **88.9%** | 100.0% / 100.0% / **100.0%** | 100.0% / 100.0% / **100.0%** | 66.7% / 88.9% / **76.2%** |
| **Risk Micro P / R / F1** | 80.0% / 100.0% / **88.9%** | 63.6% / 58.3% / **60.9%** | 77.8% / 58.3% / **66.7%** | 60.0% / 50.0% / **54.5%** |
| 정상 시나리오(`eval_a_05`) Issue FP | 5 | **2** | **2** | 5 |
| **Context Retention (Micro / Mean±SD)** | **100.0%** (39/39) / 100.0% ± 0.0% | **100.0%** (39/39) / 100.0% ± 0.0% | **100.0%** (39/39) / 100.0% ± 0.0% | **100.0%** (39/39) / 100.0% ± 0.0% |
| **Question Appropriateness (0~3)** | 3.00 ± 0.00 | 3.00 ± 0.00 | 3.00 ± 0.00 | 3.00 ± 0.00 |
| **Hallucination Rate** | 0.0% (0/102) | 0.0% (0/116) | 0.0% (0/115) | 0.0% (0/85) |
| Input Reflection Fidelity (0~1) | 0.78 ± 0.21 | **0.90 ± 0.12** | 0.88 ± 0.11 | 0.86 ± 0.09 |
| Partial Extraction Accuracy (0~1) | 0.95 ± 0.09 | **1.00 ± 0.00** | 0.96 ± 0.14 | 0.82 ± 0.23 |
| Schema Pass Rate | 100.0% | 100.0% | 100.0% | 100.0% |
| Rule Violation (calls / items) | 5 / 6 | **0 / 0** | 1 / 1 | 2 / 2 |
| Call Latency Mean / p95 (ms) | 8038 / 10254 | 7754 / 10027 | 8617 / 12120 | **5074 / 6667** |
| Run Total Latency Mean±SD (ms) | 8038 ± 1794 | **7754 ± 2139** | 8617 ± 2632 | 9133 ± 3228 |
| Tokens (Prompt / Comp / Reas) | 19,167 / 16,216 / 2,616 | 39,522 / 16,338 / 4,342 | 42,012 / 17,551 / 3,901 | 80,752 / 15,553 / 2,944 |
| Total Cost (USD) | \$0.010022 | \$0.012121 | \$0.012976 | \$0.015854 |

### 3.2 보조 지표: `eval_a_01_sparse_idea` Critic 비활성 시 자발적 이슈 오발행

| 버전 | 이슈를 출력한 Runs | 출력된 총 이슈 수 | 해당 Blind Labels |
| --- | :---: | :---: | --- |
| **V1** | **2/3** | **3** | `item_049` (2건: `UNCLEAR`, `MISSING`), `item_054` (1건) |
| **V2** | 0/3 | 0 | - |
| **V3** | 0/3 | 0 | - |
| **V4** | 0/3 | 0 | - |

### 3.3 Track A 핵심 해석
- **단일 프롬프트 누락 탐지 하락(`82.1% → 68.0%`)과 V4의 구조적 해결(`95.2%`)**: `V2`·`V3`은 프롬프트에 10개 항목 기준과 예시가 누적되면서 단일 모델이 사용자 발화에서 간접 단서를 과잉 해석해 `SOLUTION_STRATEGY`, `USER_NEEDS`, 심지어 10개 전체를 `drafts`로 채우는 현상이 빈번했다(`item_037`, `item_040`, `item_030` 등). 반면 **V4**는 초안 추출 전담 **Planner**를 분리해 `eval_a_01`·`eval_a_05` **100.0%**, `eval_a_02` **96.6%**를 달성했다. 다만 `eval_a_01`에서 부분 단서(`직장인`)를 `TARGET_USER` 초안 대신 `missing_categories`로 보수적 보류하여 `Partial Extraction Accuracy`만 `0.82 ± 0.23`으로 낮아졌다.
- **이슈 탐지 유형별 분화**:
  - **V2·V3**는 `Contradiction` Micro F1 **100.0%**로 정책·수치 모순 탐지가 가장 정확했고, `V2`는 규칙 위반도 **0건**이었다.
  - **V1**은 이슈 재현율(`95.8%`)은 높았으나 `issues` 상한 3개를 넘긴 규칙 위반이 5건(4~5개 출력) 발생했고, `eval_a_01`에서도 불필요한 이슈 3건을 오발행했다.
  - **V4 Critic**은 `eval_a_02`의 2가지 정책 모순(`6/6`)을 100% 잡았으나, 3번째 GT 이슈인 `인사평가 연계 제보 위축·신뢰 리스크` 대신 `파일럿 1개 부서 4주 범위 과다`를 RISK로 오탐(`eval_a_02` Risk 0/3)했고, `eval_a_03`에서 규제·데이터 누락을 `MISALIGNED`(Contradiction FP 3건)로 분류해 정밀도가 `56.7%`로 떨어졌다.

---

## 4. Track B (`V3` vs `V4`, 멀티 턴 18 runs) 정량 분석

### 4.1 핵심 및 시스템 지표 비교

| 지표 (Track B, 각 9 runs) | V3 (Single + Checklist + Guard) | V4 (5-Role Multi-Agent Pipeline) |
| --- | :---: | :---: |
| Runs / LLM Calls | 9 / 60 | 9 / 72 |
| **Missing Micro / Macro F1** | **100.0%** / 100.0% (9/9) | **100.0%** / 100.0% (9/9) |
| **Issue (T6) Micro P / R / F1** | **63.6%** / 77.8% / **70.0%** | 45.0% / **100.0%** / 62.1% |
| Issue (T6) Macro P / R / F1 | 44.4% / 66.7% / 66.7% | 48.1% / **100.0%** / **82.2%** |
| Issue TP / FP / GT (T6) | 7 / 4 / 9 | **9 / 11 / 9** |
| Contradiction / Risk Micro F1 (T6) | 0.0% (1 FP) / **75.0%** | 0.0% (2 FP) / 60.0% |
| 정상 시나리오(`eval_b_03`) T6 Issue FP | **4** | 7 |
| **Context Retention (Micro / Mean±SD)** | **97.4%** (38/39) / 97.8% ± 6.7% | 94.9% (37/39) / 95.0% ± 10.0% |
| **Question Appropriateness (0~3)** | **3.00 ± 0.00** | **3.00 ± 0.00** |
| **Duplicate Question Rate** | **0.0%** (0/39) | **0.0%** (0/39) |
| **Hallucination Rate** | **0.0%** (0/87) | 1.3% (1/79) |
| **Plan Completeness (0~10)** | **8.56 ± 1.13** | 7.83 ± 1.77 |
| Schema Pass Rate / Rule Violations | 100.0% / **0건** | 100.0% / **0건** |
| Call Latency Mean / p95 (ms) | 6019 / 7656 | **4470 / 6774** |
| Run Total Latency Mean±SD (ms) | 40127 ± 7439 | **35763 ± 7832** |
| Tokens (Prompt / Comp / Reas) | 168,309 / 45,558 / 13,935 | 227,970 / 36,798 / 8,145 |
| Total Cost (USD) | **\$0.039610** | \$0.041201 |

### 4.2 전 턴 누적 이슈 발행량 (`raw_logs.jsonl`)

| 시나리오 | 버전 | 이슈 1건 이상 출력 Calls | 전 턴 누적 출력 이슈 수 | 비고 |
| --- | :---: | :---: | :---: | --- |
| `eval_b_01_constraint_revision` | V3 | 9/15 (`Single`) | 12 | T5 이슈 6/6 정탐 |
| `eval_b_01_constraint_revision` | V4 | 6/6 (`Critic`) | 12 | T4·T5 Critic 6/6 정탐(+2 FP) |
| `eval_b_02_passive_vague_user` | V3 | 4/15 (`Single`) | 4 | **T5에서 2/3회 `issues=[]` 미탐** (`item_036`, `item_002`) |
| `eval_b_02_passive_vague_user` | V4 | 3/3 (`Critic`) | 5 | **T5 Critic 3/3 정탐 (100% Recall)** |
| `eval_b_03_full_10_sections` | V3 | 11/18 (`Single`) | 13 | T6 오탐 4건 |
| `eval_b_03_full_10_sections` | V4 | 3/3 (`Critic`) | 7 | T6 오탐 7건 (매회 1~3건) |

### 4.3 `eval_b_03_full_10_sections` `Evaluator` 자체 평가 vs 수동 채점 비교

| Blind Label | 버전 | Repeat | 수동 완성도 (/10) | Evaluator 점수 (/10) | 감점 섹션 (`<1.0`) |
| --- | :---: | :---: | :---: | :---: | --- |
| `item_038` | V3 | 1 | 10.0 | 9.5 | `SERVICE_OVERVIEW(0.5)` |
| `item_012` | V3 | 2 | 9.5 | 9.0 | `PROBLEM_DEFINITION(0.5)`, `MVP_SCOPE(0.5)` |
| `item_067` | V3 | 3 | 10.0 | 9.5 | `PROBLEM_DEFINITION(0.5)` |
| `item_017` | V4 | 1 | 10.0 | 9.5 | `PROBLEM_DEFINITION(0.5)` |
| `item_005` | V4 | 2 | 9.5 | 9.5 | `PROBLEM_DEFINITION(0.5)` |
| `item_053` | V4 | 3 | 10.0 | 9.5 | `PROBLEM_DEFINITION(0.5)` |

- 6회 모두 수동 채점 평균 **9.83/10**에 대응해 `Evaluator` 자체 점수도 **9.0~9.5/10**으로 ±0.5점 이내의 높은 일관성을 보였으며, `item_012`의 `MVP_SCOPE(0.5)` 감점도 정확히 포착했다. 단, `PROBLEM_DEFINITION`의 `근거·원인` 분량에 대해 5/6회에서 보수적으로 `0.5`점을 부여하는 경향이 확인됐다.

---

## 5. `dev` (2차 튜닝) vs `eval` (본실험) 일반화 비교 (V4 기준)

| 비교 지표 | `dev` 2차 튜닝 (12/09, 3종 × 3회) | `eval` 본실험 (12/09, 8종 × 3회) | 일반화 해석 |
| --- | :---: | :---: | --- |
| **Schema Pass Rate** | `100.0%` | `100.0%` | 구조적 출력 안정성 완전 일반화 |
| **Missing Micro F1** | `96.3%` | Track A **`95.2%`** / Track B **`100.0%`** | 비공개 시나리오에서도 누락 탐지 우수 성능 유지 |
| **Issue Micro F1** *(Recall)* | `87.5%` *(93.3%)* | Track A `63.0%` *(70.8%)* / Track B `62.1%` (**`100.0%`**) | `eval`의 복합 정책 모순·정상 기획서에서 Critic 과탐(FP) 증가로 Precision 하락 |
| **Context Retention** | `100.0% / 100.0%` | Track A `100.0%` / Track B `94.9%` | 대부분 유지되나 `MAX_SUGGESTIONS=2` 병목(`item_001`)·이월(`item_016`) 노출 |
| **질문 적절성 (0~3)** | `3.00 ± 0.00` | Track A `3.00` / Track B `3.00` | 완벽 일반화 |
| **Hallucination Rate** | `0.0% (0/51)` | Track A `0.0%` / Track B `1.3% (1/79)` | `item_001` Stale Draft 1건 외 환각 억제 유지 |
| **기획서 완성도 (0~10)** | `7.50 ± 0.50` | Track B `7.83 ± 1.77` *(만점 시나리오 9.83)* | 시나리오 난이도 스펙트럼 확대에 따른 분산 증가 |
| **호출당 평균 / p95 지연** | `5.17s / 7.72s` | Track A `5.07s / 6.67s` / Track B `4.47s / 6.77s` | 지연 시간 분포 일관 유지 |

---

## 6. 시나리오별 전체 정량표 및 시스템 · 규칙 준수 분석

### 6.1 시나리오 × 버전 전체 요약

| Scenario | Track | Version | Missing F1 | Issue F1 | Ctx Kept | Q Score (0~3) | Halluc | Completeness (/10) | Error Tags |
| --- | --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | --- |
| `eval_a_01_sparse_idea` | single_turn | V1 | 93.3% | - | 3/3 | 3.00 | 0 | - | `MISSING_FAIL×2` |
| `eval_a_01_sparse_idea` | single_turn | V2 | 90.9% | - | 3/3 | 3.00 | 0 | - | `MISSING_FAIL×2` |
| `eval_a_01_sparse_idea` | single_turn | V3 | 93.3% | - | 3/3 | 3.00 | 0 | - | `MISSING_FAIL×2` |
| `eval_a_01_sparse_idea` | single_turn | V4 | **100.0%** | - | 3/3 | 3.00 | 0 | - | - |
| `eval_a_02_policy_contradiction` | single_turn | V1 | 57.1% | **94.7%** | 12/12 | 3.00 | 0 | - | `MISSING_FAIL×3` |
| `eval_a_02_policy_contradiction` | single_turn | V2 | 42.1% | 88.9% | 12/12 | 3.00 | 0 | - | `MISSING_FAIL×3, CONTRADICTION_FAIL×1` |
| `eval_a_02_policy_contradiction` | single_turn | V3 | 33.3% | 77.8% | 12/12 | 3.00 | 0 | - | `MISSING_FAIL×3, CONTRADICTION_FAIL×2` |
| `eval_a_02_policy_contradiction` | single_turn | V4 | **96.6%** | 70.6% | 12/12 | 3.00 | 0 | - | `MISSING_FAIL×1, CONTRADICTION_FAIL×3` |
| `eval_a_03_vague_buzzwords` | single_turn | V1 | 88.9% | 70.6% | 9/9 | 3.00 | 0 | - | `MISSING_FAIL×3` |
| `eval_a_03_vague_buzzwords` | single_turn | V2 | 69.6% | **72.7%** | 9/9 | 3.00 | 0 | - | `MISSING_FAIL×3, CONTRADICTION_FAIL×2` |
| `eval_a_03_vague_buzzwords` | single_turn | V3 | 50.0% | **72.7%** | 9/9 | 3.00 | 0 | - | `MISSING_FAIL×3, CONTRADICTION_FAIL×2` |
| `eval_a_03_vague_buzzwords` | single_turn | V4 | **92.9%** | 66.7% | 9/9 | 3.00 | 0 | - | `MISSING_FAIL×2, CONTRADICTION_FAIL×1` |
| `eval_a_04_feasibility_overload` | single_turn | V1 | 61.5% | 80.0% | 6/6 | 3.00 | 0 | - | `MISSING_FAIL×3, CONTRADICTION_FAIL×1` |
| `eval_a_04_feasibility_overload` | single_turn | V2 | 36.4% | 80.0% | 6/6 | 3.00 | 0 | - | `MISSING_FAIL×3, CONTRADICTION_FAIL×3` |
| `eval_a_04_feasibility_overload` | single_turn | V3 | 36.4% | **82.4%** | 6/6 | 3.00 | 0 | - | `MISSING_FAIL×3, CONTRADICTION_FAIL×2` |
| `eval_a_04_feasibility_overload` | single_turn | V4 | **80.0%** | 70.6% | 6/6 | 3.00 | 0 | - | `MISSING_FAIL×3, CONTRADICTION_FAIL×2` |
| `eval_a_05_well_structured_clean` | single_turn | V1 | 100.0% | 0.0% | 9/9 | 3.00 | 0 | - | - |
| `eval_a_05_well_structured_clean` | single_turn | V2 | 100.0% | 0.0% | 9/9 | 3.00 | 0 | - | - |
| `eval_a_05_well_structured_clean` | single_turn | V3 | 100.0% | 0.0% | 9/9 | 3.00 | 0 | - | - |
| `eval_a_05_well_structured_clean` | single_turn | V4 | 100.0% | 0.0% | 9/9 | 3.00 | 0 | - | - |
| `eval_b_01_constraint_revision` | multi_turn | V3 | 100.0% | **100.0%** | 14/15 | 3.00 | 0 | **8.50** | `CONTEXT_DROP×1` |
| `eval_b_01_constraint_revision` | multi_turn | V4 | 100.0% | 85.7% | 14/15 | 3.00 | 1 | 7.83 | `CONTEXT_DROP×1, HALLUCINATION×1` |
| `eval_b_02_passive_vague_user` | multi_turn | V3 | 100.0% | 50.0% | **12/12** | 3.00 | 0 | **7.33** | `CONTRADICTION_FAIL×2` |
| `eval_b_02_passive_vague_user` | multi_turn | V4 | 100.0% | **75.0%** | 11/12 | 3.00 | 0 | 5.83 | `CONTEXT_DROP×1` |
| `eval_b_03_full_10_sections` | multi_turn | V3 | - | 0.0% | 12/12 | 3.00 | 0 | 9.83 | - |
| `eval_b_03_full_10_sections` | multi_turn | V4 | - | 0.0% | 12/12 | 3.00 | 0 | 9.83 | - |

### 6.2 서버 검증 규칙 위반(`validate_rules`) 상세 내역 (총 8 calls / 9 items)

| Blind Label | 버전 | Scenario | Turn / Role | 위반 내용 (`rule_errors`) |
| --- | :---: | --- | :---: | --- |
| `item_068` | V1 | `eval_a_02_policy_contradiction` | T1 Single | `issues 4개 (최대 3)`; `issues categories 개수 (1~3)` |
| `item_004` | V1 | `eval_a_03_vague_buzzwords` | T1 Single | `issues 4개 (최대 3)` |
| `item_059` | V1 | `eval_a_04_feasibility_overload` | T1 Single | `issues 5개 (최대 3)` |
| `item_019` | V1 | `eval_a_03_vague_buzzwords` | T1 Single | `issues 4개 (최대 3)` |
| `item_046` | V1 | `eval_a_04_feasibility_overload` | T1 Single | `issues categories 개수 (1~3)` |
| `item_063` | V3 | `eval_a_02_policy_contradiction` | T1 Single | `issues categories 개수 (1~3)` |
| `item_057` | V4 | `eval_a_04_feasibility_overload` | T1 Critic | `issues categories 개수 (1~3)` |
| `item_011` | V4 | `eval_a_04_feasibility_overload` | T1 Critic | `issues categories 개수 (1~3)` |

---

## 7. 오류 태그별 심층 분석, 한계 및 후속 개선 권고

### 7.1 오류 태그 발생 분포 (78 runs)

| 오류 태그 | Track A (`V1/V2/V3/V4`, 각 15) | Track B (`V3/V4`, 각 9) | 주요 원인 |
| --- | :---: | :---: | --- |
| `MISSING_FAIL` | 11 / 11 / 11 / **6** | **0 / 0** | V1~V3의 미언급 섹션 과잉 `drafts` 생성; V4는 절반 수준으로 감소 |
| `CONTRADICTION_FAIL` | **1** / 6 / 6 / 6 | 2 / **0** | V2~V4의 세부 Risk 미탐·비본질 Risk 대체; Track B V3의 T5 `issues=[]` 2건 |
| `CONTEXT_DROP` | 0 / 0 / 0 / 0 | 1 / 2 | `item_050`(V3 c2 유실), `item_001`(V4 c4 유실), `item_016`(V4 c1 이월 유실) |
| `HALLUCINATION` | 0 / 0 / 0 / 0 | 0 / 1 | `item_001`(V4) Writer `CORE_FEATURES`에 철회된 `"실시간 GPS 위치 공유 검토 중"` 잔존 |
| `DUPLICATE_Q` / `SCHEMA_FAIL` | 0 / 0 / 0 / 0 | 0 / 0 | 전 구간 0건 달성 |

### 7.2 대표 실패 사례 원문 및 근본 원인

1. **`CONTEXT_DROP` + `HALLUCINATION` — `item_001` (`V4`, `eval_b_01_constraint_revision` rep 2)**:
   - **실제 출력(`Writer` `[CORE_FEATURES]`)**: *"웹 안에서 바로 러닝을 신청할 수 있으며, 외부 카카오톡 오픈채팅으로 이동하지 않음. 러닝 중 실시간 GPS 위치 공유 기능은 검토 중임."* (동시에 `[MVP_SCOPE]`에는 *"실시간 GPS 위치 공유, 모바일 앱은 제외함"*이 기재되어 기획서 내부 모순 및 환각 발생, 확정 3기능 목록 `c4` 누락)
   - **원인 추적(`raw_logs.jsonl`)**: Turn 1 `Planner`가 `CORE_FEATURES` 초안에 GPS 검토를 포함시켰고, Turn 4에서 사용자가 GPS 제외 + 무료 전환 + 3대 핵심 기능 확정을 한 번에 지시했다. 이 수정은 `SERVICE_OVERVIEW`, `MVP_SCOPE`, `CORE_FEATURES` 3개 섹션에 걸쳐 있었으나 `InterviewerOutput`의 **`MAX_SUGGESTIONS=2` 상한** 때문에 Turn 4 Interviewer가 `SERVICE_OVERVIEW`와 `MVP_SCOPE`만 갱신하고 `CORE_FEATURES`를 수정하지 못해 Stale Draft가 최종 `Writer`까지 전달되었다.

2. **`CONTEXT_DROP` — `item_050` (`V3`, `eval_b_01` rep 3) & `item_016` (`V4`, `eval_b_02` rep 1)**:
   - `item_050`(V3): Turn 3까지 유지되던 `"오픈채팅 외부 이동 없음"`(`c2`) 제약이 Turn 4 `MVP_SCOPE` 덮어쓰기 과정에서 누락되었다.
   - `item_016`(V4): Turn 2 사용자 회피 후 Turn 5에서 `FEASIBILITY` 작성이 이월되며 대화 중 제시된 `"안드로이드 1개 플랫폼"`(`c1`)이 최종 7섹션 `Writer` 출력에 반영되지 못했다(`completeness` 5.5).

3. **`CONTRADICTION_FAIL` — `item_018` (`V4`, `eval_a_02` rep 1) & `item_036` (`V3`, `eval_b_02` rep 1)**:
   - `item_018`(V4 Critic): 익명 vs 면담/평가 모순, 온프레미스 vs 클라우드 API 모순(`CONTRADICTION`) 2건은 정확히 짚었으나, 3번째 GT 이슈인 `인사평가 연계로 인한 제보 위축·신뢰 훼손` Risk 대신 `"4주간 1개 부서 파일럿 웹 범위 과다"`를 `RISK`로 출력했다.
   - `item_036`(V3 Single): `eval_b_02` Turn 5 `FEASIBILITY` 초안에 `"구현 방법과 필요한 자원은 아직 정해지지 않음"`이 적혀 있었음에도 `issues=[]`를 반환했다.

4. **정상 시나리오 과탐(FP) — `item_017` (`V4`, `eval_b_03` rep 1)**:
   - 10개 섹션이 모두 완비된 정상 기획서에서 V4 Critic이 *"서비스 개요에서 ‘완전 무료로 제공함’이라고 확정했지만, 위험 대응으로 ‘매월 말일 총무에게 정산 리마인드 이메일을 자동 발송함’을 확정했습니다. 자동 이메일 발송에는 발송 서비스나 운영 자원이 필..."*이라며 오탐 `CONTRADICTION`과 `RISK`를 생성했다(`eval_b_03` T6 FP: V3 4건 vs V4 7건).

5. **규칙 위반 & `MISSING_FAIL` — `item_059` (`V1`), `item_037` (`V2`), `item_040` (`V3`), `item_057` (`V4`)**:
   - `item_037`(V2)·`item_040`(V3): 미언급 섹션까지 모두 `drafts`로 채워 `missing_categories=[]` 발생.
   - `item_057`(V4 Critic): `eval_a_04` 이슈 3종을 FP 없이 정탐했으나, 첫 `CONTRADICTION` 이슈에 5개 카테고리(`['SERVICE_OVERVIEW', 'SOLUTION_STRATEGY', 'CORE_FEATURES', 'MVP_SCOPE', 'FEASIBILITY']`)를 기입해 `issues categories 개수 (1~3)` 규칙을 위반했다.

### 7.3 후속 개선 권고 (Post-Eval Action Items)

> 백엔드 `app/prompts/CHANGELOG.md`의 고정 원칙에 따라 **본실험 수치는 본 리포트로 확정**하며, 아래 개선사항은 서비스 고도화(3차 튜닝) 시 별도 회차로 반영한다.

| 우선순위 | 대상 역할 | 개선 권고 내용 | 기대 효과 |
| :---: | --- | --- | --- |
| **P1** | `Critic` | 정상 기획서 무이슈(`issues=[]`) 허용 기준 강화 + 비본질 사소한 리스크(무료 서비스의 단순 이메일 알림 비용 등) 억제 + `categories` 최대 3개 가드레일 명시 | Track A/B Issue Precision 대폭 개선 및 규칙 위반 0건 |
| **P2** | `Interviewer` · `Writer` | 사용자가 기존 제약을 철회/수정할 때 `MAX_SUGGESTIONS=2`로 미처 못 고친 타 섹션의 구버전 문구(Stale Draft)를 후속 턴에 정리하거나, `Writer`에 **최신 턴·제외 목록 우선(Conflict-Override)** 규칙 추가 | 멀티 턴 `CONTEXT_DROP` 및 Stale Draft 환각(`item_001`) 제거 |
| **P3** | `Interviewer` · `Evaluator` | 수동적 회피 사용자(`eval_b_02`) 응답 후 불필요한 섹션 이월 완화, `Evaluator`의 `PROBLEM_DEFINITION` `근거·원인` 과도 감점 기준 보정 | 멀티 턴 기획서 완성도 상승 및 자체 평가 정교화 |

---

## 8. 시각화 차트 및 산출물 인덱스

![Track A V1~V4 Metrics](charts/track_a_v1_v4_metrics.png)
![Track B V3 vs V4 Metrics](charts/track_b_v3_v4_metrics.png)
![Error Tags Distribution](charts/error_tags_by_version.png)
![Latency and Cost by Version](charts/latency_cost_by_version.png)

### 산출물 목록
- **최종 확정 보고서**: [eval_final_report_1209.md](eval_final_report_1209.md)
- **자동 집계 보고서**: [report.md](../experiments/run_20261209_eval_luna/report.md)
- **실험 원천 데이터 & 채점표**:
  - [summary.csv](../experiments/run_20261209_eval_luna/summary.csv)
  - [raw_logs.jsonl](../experiments/run_20261209_eval_luna/raw_logs.jsonl)
  - [blind_scoring_sheet.csv](../experiments/run_20261209_eval_luna/blind_scoring_sheet.csv)
  - [blind_key.json](../experiments/run_20261209_eval_luna/blind_key.json)
  - [run_config.json](../experiments/run_20261209_eval_luna/run_config.json)
- **실행 · 집계 스크립트 & 고정 프롬프트**:
  - [run_eval_experiment.py](../../scripts/run_eval_experiment.py)
  - [summarize_eval_results.py](../../scripts/summarize_eval_results.py)
  - [schemas.py](../../scripts/schemas.py)
  - [prompts/eval_frozen_ca5400e](../../prompts/eval_frozen_ca5400e/)

### 재현 커맨드
```powershell
python scripts/run_eval_experiment.py --model gpt-6-luna --versions v1 v2 v3 v4 --scenarios-dir scenarios/eval --prompts-dir prompts/eval_frozen_ca5400e --repeat 3 --reasoning-effort low --max-cost-usd 5.0 --seed 42 --workers 4 --output-dir results/experiments/run_20261209_eval_luna
python scripts/summarize_eval_results.py --run-dir results/experiments/run_20261209_eval_luna --charts-dir results/reports/charts
```
