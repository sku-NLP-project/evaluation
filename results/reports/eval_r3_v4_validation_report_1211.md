# 🔧 IDEON 3차 튜닝(`42676be`) 본실험 후 사후 검증 보고서 (`gpt-6-luna`, V4)

- **상태**: **3차 튜닝 사후 검증 완료 (Post-Eval Verification)**
- **작성일**: 2026-12-11
- **대상 커밋**: `sku-NLP-project/backend` `develop` PR #14 (`42676be` — [prompts/eval_r3_42676be](../../prompts/eval_r3_42676be/))
- **대조 기준**: 12/09 동결 본실험 V4 (`ca5400e`, [run_20261209_eval_luna](../experiments/run_20261209_eval_luna/)) → [eval_final_report_1209.md](eval_final_report_1209.md)
- **신규 실행 경로**: [run_20261211_eval_luna_r3_v4](../experiments/run_20261211_eval_luna_r3_v4/) · [report.md](../experiments/run_20261211_eval_luna_r3_v4/report.md)

> **실험 원칙 준수 안내**: 백엔드 [CHANGELOG.md](https://github.com/sku-NLP-project/backend/blob/develop/app/prompts/CHANGELOG.md) 3장 원칙에 따라, **공식 본실험 수치는 12/09 동결판([eval_final_report_1209.md](eval_final_report_1209.md))으로 유지**한다. 본 보고서는 12/09 본실험 오류 G~K를 수정한 PR #14(`42676be`)의 실제 개선 효과와 트레이드오프를 동일 `eval` 8종·동일 루브릭으로 검증한 **3차 튜닝 사후 검증 결과**이다.

---

## 1. Executive Summary

확정 모델 **`gpt-6-luna`**(`reasoning_effort="low"`, Structured Outputs)를 유지한 채 PR #14에서 수정된 **V4 프롬프트(`interviewer.md`, `critic.md`, `evaluator.md`, `writer.md`) 및 스키마 규칙(`MAX_SUGGESTIONS = 3`, `CriticIssue` 카테고리 3개 정규화)**을 `eval` 8종 × 3반복(**24 runs / 99 calls**, 비용 **\$0.060684**)으로 검증했다.

1. **멀티 턴(Track B) 4대 핵심 개선 — V3 수준 역전·동률 달성**:
   - **`HALLUCINATION` `0.0%` (`1.3% → 0.0%`, 0/81)**: `MAX_SUGGESTIONS = 3` 상향 + `interviewer.md` Stale Draft 점검 + `writer.md` 제외 우선 규칙으로 `eval_b_01`의 `"실시간 GPS 위치 공유 검토 중"` 잔존 환각이 **3/3회 완전 소멸**했다.
   - **문맥 유지율 `97.4%` (`94.9% → 97.4%`, 38/39)** 및 **기획 완성도 `8.56 ± 1.07` (`7.83 → 8.56`)**: `eval_b_02` 제약 이월 누락(`c1` 안드로이드)이 완전히 사라져(`12/12` 유지) V4 멀티 턴 완성도가 12/09 V3(`8.56 ± 1.13`, `97.4%`)과 동률로 올라섰고, `eval_b_01`은 `8.67`로 V3(`8.50`)을 넘어섰다.
   - **Track B 이슈 F1 향상**: **Micro F1 `62.1% → 66.7%`**, **Macro F1 `82.2% → 91.7%`** (T6 Recall `100.0%` 유지, FP `11 → 9` 감소).
   - **`Evaluator` 정합도 100%**: `eval_b_03` 3/3회 모두 수동 채점(`9.5 / 9.5 / 10.0`)과 `Evaluator` 총점(`9.5 / 9.5 / 10.0`)이 **±0.0점 일치**했다.
2. **규칙 위반 및 단일 턴 충실도 개선**:
   - **규칙 위반 `0건` (`2건 → 0건`)**: 전 99호출 `Schema Pass Rate 100.0%`, `Rule Violations 0건`을 기록했다.
   - **단일 턴 충실도·부분 추출·모순 F1 상승**: `Input Fidelity` **`0.86 → 1.00 ± 0.00`**, `Partial Accuracy` **`0.82 → 0.90 ± 0.20`**, `Contradiction Micro F1` **`76.2% → 80.0%`**(Precision **`100.0%`**), 정상 스펙 `eval_a_05` FP **`5건 → 3건`** (`item_024` 최초 `issues=[]` 달성).
3. **신규 트레이드오프 확인 (Track A Issue Recall 하락 & 지연 증가)**:
   - `critic.md`의 3문항 보수 필터와 일반론 금지 규칙이 단일 턴(`eval_a_03`, `eval_a_04`)에서 다소 강하게 작동해 **Track A Issue Recall이 `70.8%(17/24) → 50.0%(12/24)`**, **Issue Micro F1이 `63.0% → 52.2%`**로 하락했다.
   - 프롬프트 길이·제안 수 증가로 멀티 턴 Run 평균 지연이 **`35.8초 → 45.8초`**(+28.1%), Track B 비용이 **`\$0.0412 → \$0.0448`**(+8.8%)로 소폭 증가했다.

---

## 2. 본실험 오류 G~K별 해소 검증표 (`CHANGELOG.md` 3장 대조)

| # | 12/09 본실험 오류 | PR #14 수정 | 12/11 3차 검증 결과 | 판정 |
| :---: | --- | --- | --- | :---: |
| **G** | **Critic 과탐**: 정상 기획서 FP(`eval_a_05` 5건, `eval_b_03` 7건) | 무이슈(`[]`) 명시, 3문항 필터, 작은 운영비·일반론 금지 | `eval_a_05` FP `5→3건`(`item_024` `issues=[]`), `eval_b_03` 무료↔이메일 모순 오탐 `0건`. 단 `eval_a_03`·`eval_a_04` 실제 이슈도 같이 억제되어 Track A Issue Recall `70.8%→50.0%`, `eval_b_03` T6 FP는 7건 잔존 | **△ 일부 개선**<br>*(보수적 과억제 발생)* |
| **H** | **issue `categories` 4개 이상** (`item_057`·`item_011`) | 서버 앞 3개 정규화 + 출력 전 확인 | 전 99호출 `Rule Violations` **`2건 → 0건`**, Schema 통과 **`100.0%`** | **✅ 완전 해소** |
| **I** | **Stale Draft 환각** (`item_001` `"GPS 검토 중"` 잔존) | `MAX_SUGGESTIONS` 2→3 + 잔존 점검 + `Writer` 제외 우선 | `eval_b_01` 3/3회 `GPS 검토 중` 환각 **0건** (`1.3%→0.0%`). *(단 `item_002` T4 `SERVICE_OVERVIEW` 재작성 시 `c2` 오픈채팅 제약 1건 탈락)* | **✅ 환각 완전 해소** |
| **J** | **제약 이월 유실** (`item_016` 안드로이드 누락) | 제약·제외 이월 금지, 마무리 턴 일괄 반영 | `eval_b_02` 3/3회 **4/4 제약 100% 유지**, 완성도 `5.83 → 7.33` 회복 (`Track B` 전체 `7.83→8.56`) | **✅ 완전 해소** |
| **K** | **Evaluator 과감점** (`PROBLEM_DEFINITION` 5/6회 0.5) | 통계·수치 없이도 구체 원인·경험 인정 | `eval_b_03` 2/3회 `PROBLEM_DEFINITION` **1.0점** 회복, 수동 점수와 **3/3회 ±0.0점 완전 일치** | **✅ 완전 해소** |

---

## 3. 정량 비교: V4 2차 동결 (`ca5400e`) vs V4 3차 튜닝 (`42676be`)

*(참고 대조를 위해 12/09 본실험 V1~V3 기준선 중 Track A Issue 최고 버전 V2 및 Track B 대조군 V3 수치를 함께 병기)*

### 3.1 Track A (`single_turn`, 15 runs/버전)

| 지표 | `12/09` V2 *(단일 최고)* | `12/09` V4 *(2차 동결)* | **`12/11` V4 *(3차 튜닝)*** | 2차 → 3차 변화 |
| --- | :---: | :---: | :---: | :---: |
| **Missing Micro F1** *(TP/GT)* | 71.8% *(37/66)* | **95.2%** *(60/66)* | **95.2%** *(60/66)* | **0.0%p 유지** |
| **Issue Micro P / R / F1** | **81.8% / 75.0% / 78.3%** | 56.7% / 70.8% / 63.0% | 54.5% / 50.0% / **52.2%** | **-10.8%p** *(Recall 17→12)* |
| **Issue Macro P / R / F1** | 76.4% / 74.1% / **80.4%** | 59.7% / 72.2% / 68.9% | 55.6% / 48.1% / **53.0%** | -15.9%p |
| **Contradiction Micro F1** *(P/R)* | **100.0%** *(100/100)* | 76.2% *(66.7/88.9)* | **80.0%** (**100.0** / 66.7) | **+3.8%p** *(P +33.3%p)* |
| **Risk Micro F1** *(P/R)* | 60.9% *(63.6/58.3)* | 54.5% *(60.0/50.0)* | 52.6% (**71.4** / 41.7) | -1.9%p *(P +11.4%p)* |
| 정상(`eval_a_05`) Issue FP | **2** | 5 | **3** *(1·2·0건)* | **-2건** |
| Context Retention / Hallucination | 100.0% / 0.0% | 100.0% / 0.0% | **100.0% / 0.0%** | 유지 |
| **Input Reflection Fidelity (0~1)** | 0.90 ± 0.12 | 0.86 ± 0.09 | **1.00 ± 0.00** | **+0.14 (만점)** |
| **Partial Extraction Accuracy (0~1)** | **1.00 ± 0.00** | 0.82 ± 0.23 | **0.90 ± 0.20** | **+0.08** |
| 규칙 위반 (calls / items) | **0 / 0** | 2 / 2 | **0 / 0** | **완전 해소** |
| Call Latency Mean / p95 (ms) | 7,754 / 10,027 | **5,074 / 6,667** | 5,661 / 7,927 | +587ms / +1,260ms |
| Total Cost (USD) | \$0.012121 | \$0.015854 | \$0.015866 | +\$0.000012 |

### 3.2 Track B (`multi_turn`, 9 runs/버전)

| 지표 | `12/09` V3 *(단일 대조)* | `12/09` V4 *(2차 동결)* | **`12/11` V4 *(3차 튜닝)*** | 2차 → 3차 변화 |
| --- | :---: | :---: | :---: | :---: |
| **Missing Micro F1** | **100.0%** (9/9) | **100.0%** (9/9) | **100.0%** (9/9) | 유지 |
| **Issue (T6) Micro P / R / F1** | **63.6%** / 77.8% / **70.0%** | 45.0% / **100.0%** / 62.1% | 50.0% / **100.0%** / **66.7%** | **+4.6%p** *(FP 11→9)* |
| **Issue (T6) Macro F1** | 66.7% | 82.2% | **91.7%** | **+9.5%p** |
| 정상(`eval_b_03`) T6 FP | **4** | 7 | 7 *(2·3·2건)* | 유지 *(내용은 모순→누락/리스크)* |
| **Context Retention (Micro)** | **97.4%** (38/39) | 94.9% (37/39) | **97.4%** (38/39) | **+2.5%p (V3 동률)** |
| **Hallucination Rate** | **0.0%** (0/87) | 1.3% (1/79) | **0.0%** (0/81) | **-1.3%p (0건 해소)** |
| **질문 적절성(0~3) / 중복 질문율** | **3.00 / 0.0%** | **3.00 / 0.0%** | **3.00 / 0.0%** | 유지 |
| **Plan Completeness (0~10)** | **8.56 ± 1.13** | 7.83 ± 1.77 | **8.56 ± 1.07** | **+0.73 (V3 동률)** |
| Call Latency Mean / p95 (ms) | 6,019 / 7,656 | **4,470 / 6,774** | 5,726 / 9,550 | +1,256ms / +2,776ms |
| Run Total Latency Mean (ms) | 40,127 ± 7,439 | **35,763 ± 7,832** | 45,806 ± 6,691 | +10,043ms |
| Total Cost (USD) | **\$0.039610** | \$0.041201 | \$0.044818 | +\$0.003617 (+8.8%) |

### 3.3 `eval_b_03` `Evaluator` 자체 평가 vs 수동 채점 (3차 튜닝)

| Blind Label | Repeat | 수동 완성도 (/10) | Evaluator 점수 (/10) | 감점 섹션 (`<1.0`) |
| --- | :---: | :---: | :---: | --- |
| `item_020` | 1 | 9.5 | **9.5** | `MVP_SCOPE(0.5)` *(구현 조건 미포함 일치!)* |
| `item_001` | 2 | 9.5 | **9.5** | `PROBLEM_DEFINITION(0.5)` |
| `item_004` | 3 | 10.0 | **10.0** | `-` *(10/10 만점 일치!)* |

- 12/09 2차 동결판에서는 V4 `eval_b_03` 3회 전부에서 `PROBLEM_DEFINITION(0.5)` 감점이 발생했으나, 3차 튜닝 후 2/3회에서 `PROBLEM_DEFINITION(1.0)`으로 정상 회복되었고, `item_020`에서는 실제 `MVP_SCOPE` 누락(`0.5`)까지 사람과 동일하게 찾아냈다.

---

## 4. 시나리오별 성능 · 핵심 로그 사례 및 향후 과제

### 4.1 시나리오별 V4 2차 vs 3차 비교

| Scenario | Missing F1 (2차→3차) | Issue F1 (2차→3차) | Context (2차→3차) | Completeness (2차→3차) | 비고 |
| --- | :---: | :---: | :---: | :---: | --- |
| `eval_a_01_sparse_idea` | 100.0% → **100.0%** | - | 3/3 → 3/3 | - | `item_010` partial 2/2 |
| `eval_a_02_policy_contradiction` | 96.6% → **96.6%** | 70.6% → **82.4%** | 12/12 → 12/12 | - | `item_011` 3/3 정탐 0 FP, `item_007` 2/3 0 FP |
| `eval_a_03_vague_buzzwords` | **92.9%** → 88.9% | **66.7%** → 33.3% | 9/9 → 9/9 | - | `Critic`이 모호함/규제 미탐 증가 |
| `eval_a_04_feasibility_overload` | 80.0% → **87.5%** | **70.6%** → 42.9% | 6/6 → 6/6 | - | `item_008` 3/3 누락, `Critic` `issue_2`·`issue_3` 미탐 |
| `eval_a_05_well_structured_clean` | 100.0% → **100.0%** | 0% (5 FP → **3 FP**) | 9/9 → 9/9 | - | `item_024` 최초 `issues=[]` |
| `eval_b_01_constraint_revision` | 100.0% → **100.0%** | 85.7% → **100.0%** | 14/15 → 14/15 | 7.83 → **8.67** | 환각 `1→0` 완전 해소 (`item_002` `c2` 탈락 1건) |
| `eval_b_02_passive_vague_user` | 100.0% → **100.0%** | 75.0% → **75.0%** | 11/12 → **12/12** | 5.83 → **7.33** | `item_014`·`017` FP 0건, 4/4 제약 완전 회복 |
| `eval_b_03_full_10_sections` | - | 0% (7 FP → 7 FP) | 12/12 → 12/12 | **9.83** → 9.67 | 무료↔이메일 모순 오탐 완전 소멸 |

### 4.2 잔존 한계 (후속 미세 조정 포인트)
1. **`critic.md` 보수 필터 균형 조정**: 3문항 체크가 `eval_a_03`(추상 버즈워드·금융 규제), `eval_a_04`(`issue_2` 전국 vs 수도권 범위 불일치, `issue_3` 식품위생)까지 탈락시키면서 단일 턴 Recall(`70.8% → 50.0%`)이 하락했다. 반대로 `eval_b_03`에서는 *"저장/이메일 발송 방식이 없다"*는 `MISSING`과 *"영수증 모자이크 누락 위험"* `RISK`로 7 FP가 남아 있어, *"표현이 추상적(`UNCLEAR`)이거나 법규·안전·수익성이 불명확한 경우"*는 정탐으로 남기되 *"구현 세부의 추가 조건 미기재(`MISSING`)나 일반 운영상 우려(`RISK`)"*를 걸러내는 기준 분리가 필요하다.
2. **`interviewer.md` `SERVICE_OVERVIEW` 기존 제약 보존**: `item_002`(`eval_b_01` rep 1)에서 T4 `SERVICE_OVERVIEW`를 무료·무광고로 갱신하면서 기존 `"카카오톡 오픈채팅 외부 이동 없음"` 문구가 탈락해 1건의 `CONTEXT_DROP`이 남았다.

---

## 5. 비교 차트 및 산출물 인덱스

![V4 R2 vs R3 Comparison](charts/v4_r2_vs_r3_comparison.png)

- **3차 튜닝 사후 검증 보고서 (본 문서)**: [eval_r3_v4_validation_report_1211.md](eval_r3_v4_validation_report_1211.md)
- **3차 튜닝 비교 집계 리포트**: [run_20261211_eval_luna_r3_v4/report.md](../experiments/run_20261211_eval_luna_r3_v4/report.md)
- **3차 튜닝 원천 데이터·채점표**: [summary.csv](../experiments/run_20261211_eval_luna_r3_v4/summary.csv) · [raw_logs.jsonl](../experiments/run_20261211_eval_luna_r3_v4/raw_logs.jsonl) · [blind_scoring_sheet.csv](../experiments/run_20261211_eval_luna_r3_v4/blind_scoring_sheet.csv) · [blind_key.json](../experiments/run_20261211_eval_luna_r3_v4/blind_key.json)
- **동기화 프롬프트 & 비교 스크립트**: [prompts/eval_r3_42676be](../../prompts/eval_r3_42676be/) · [scripts/schemas.py](../../scripts/schemas.py) · [scripts/compare_v4_r2_r3.py](../../scripts/compare_v4_r2_r3.py)
- **공식 본실험 확정 보고서 (12/09 불변 기준)**: [eval_final_report_1209.md](eval_final_report_1209.md) · [ideon_evaluation_comprehensive_report_1211.md](ideon_evaluation_comprehensive_report_1211.md)
