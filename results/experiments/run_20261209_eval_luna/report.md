# IDEON Eval Benchmark Unblinded Report (`run_20261209_eval_luna`)

## 1. Run Overview
- Model: `gpt-6-luna` (reasoning_effort=`low`)
- Prompt source: `C:\nlp-project\prompts\eval_frozen_ca5400e`
- Scenarios source: `N/A`
- Total runs: `78` / Total LLM calls: `204`
- Total cost: `\$0.131784` (budget_stopped=`False`)

## 2. Track A (`single_turn`: V1 ~ V4, 5 scenarios × 3 repeats = 15 runs/version)

| Metric | V1 | V2 | V3 | V4 |
| --- | :---: | :---: | :---: | :---: |
| Runs / Calls | 15 / 15 | 15 / 15 | 15 / 15 | 15 / 27 |
| Missing Micro P / R / F1 | 100.0% / 69.7% / **82.1%** | 100.0% / 56.1% / **71.8%** | 100.0% / 51.5% / **68.0%** | 100.0% / 90.9% / **95.2%** |
| Missing Macro P / R / F1 | 100.0% / 70.4% / 79.4% | 93.3% / 57.1% / 66.8% | 93.3% / 52.6% / 61.8% | 100.0% / 89.3% / 93.8% |
| Missing TP / FP / GT | 46 / 0 / 66 | 37 / 0 / 66 | 34 / 0 / 66 | 60 / 0 / 66 |
| Issue Total Micro P / R / F1 | 62.2% / 95.8% / **75.4%** | 81.8% / 75.0% / **78.3%** | 75.0% / 75.0% / **75.0%** | 56.7% / 70.8% / **63.0%** |
| Issue Total Macro P / R / F1 | 55.7% / 96.3% / 82.3% | 76.4% / 74.1% / 80.4% | 70.8% / 74.1% / 77.4% | 59.7% / 72.2% / 68.9% |
| Issue TP / FP / GT | 23 / 14 / 24 | 18 / 4 / 24 | 18 / 6 / 24 | 17 / 13 / 24 |
| Contradiction Micro P / R / F1 | 88.9% / 88.9% / **88.9%** | 100.0% / 100.0% / **100.0%** | 100.0% / 100.0% / **100.0%** | 66.7% / 88.9% / **76.2%** |
| Risk Micro P / R / F1 | 80.0% / 100.0% / **88.9%** | 63.6% / 58.3% / **60.9%** | 77.8% / 58.3% / **66.7%** | 60.0% / 50.0% / **54.5%** |
| Normal Scenario (`eval_a_05`) Issue FP | 5 | 2 | 2 | 5 |
| Context Retention (Micro) | **100.0%** (39/39) | **100.0%** (39/39) | **100.0%** (39/39) | **100.0%** (39/39) |
| Context Retention (Mean±SD) | 100.0% ± 0.0% | 100.0% ± 0.0% | 100.0% ± 0.0% | 100.0% ± 0.0% |
| Question Appropriateness (0~3) | 3.00 ± 0.00 | 3.00 ± 0.00 | 3.00 ± 0.00 | 3.00 ± 0.00 |
| Hallucination Rate | 0.0% (0/102) | 0.0% (0/116) | 0.0% (0/115) | 0.0% (0/85) |
| Input Reflection Fidelity (0~1) | 0.78 ± 0.21 | 0.90 ± 0.12 | 0.88 ± 0.11 | 0.86 ± 0.09 |
| Partial Extraction Accuracy (0~1) | 0.95 ± 0.09 | 1.00 ± 0.00 | 0.96 ± 0.14 | 0.82 ± 0.23 |
| Schema Pass Rate | 100.0% | 100.0% | 100.0% | 100.0% |
| Rule Violation (calls / items) | 5 / 6 | 0 / 0 | 1 / 1 | 2 / 2 |
| Call Latency Mean / p95 (ms) | 8038 / 10254 | 7754 / 10027 | 8617 / 12120 | 5074 / 6667 |
| Run Total Latency Mean±SD (ms) | 8038 ± 1794 | 7754 ± 2139 | 8617 ± 2632 | 9133 ± 3228 |
| Tokens (Prompt / Comp / Reas) | 19,167 / 16,216 / 2,616 | 39,522 / 16,338 / 4,342 | 42,012 / 17,551 / 3,901 | 80,752 / 15,553 / 2,944 |
| Total Cost (USD) | \$0.010022 | \$0.012121 | \$0.012976 | \$0.015854 |

### 2.1 Auxiliary: `eval_a_01_sparse_idea` Unprompted Issues (when Critic is OFF)

| Version | Runs Emitting Issues | Total Issues Emitted | Blind Labels |
| --- | :---: | :---: | --- |
| V1 | 2/3 | 3 | item_049(2), item_054(1) |
| V2 | 0/3 | 0 | - |
| V3 | 0/3 | 0 | - |
| V4 | 0/3 | 0 | - |

## 3. Track B (`multi_turn`: V3 vs V4, 3 scenarios × 3 repeats = 9 runs/version)

| Metric | V3 | V4 |
| --- | :---: | :---: |
| Runs / Calls | 9 / 60 | 9 / 72 |
| Missing Micro P / R / F1 | 100.0% / 100.0% / **100.0%** | 100.0% / 100.0% / **100.0%** |
| Missing Macro P / R / F1 | 100.0% / 100.0% / 100.0% | 100.0% / 100.0% / 100.0% |
| Issue (T6) Micro P / R / F1 | 63.6% / 77.8% / **70.0%** | 45.0% / 100.0% / **62.1%** |
| Issue (T6) Macro P / R / F1 | 44.4% / 66.7% / 66.7% | 48.1% / 100.0% / 82.2% |
| Issue TP / FP / GT (T6) | 7 / 4 / 9 | 9 / 11 / 9 |
| Contradiction Micro P / R / F1 | 0.0% / - / **0.0%** | 0.0% / - / **0.0%** |
| Risk Micro P / R / F1 | 60.0% / 100.0% / **75.0%** | 42.9% / 100.0% / **60.0%** |
| Normal Scenario (`eval_b_03`) T6 Issue FP | 4 | 7 |
| Context Retention (Micro) | **97.4%** (38/39) | **94.9%** (37/39) |
| Context Retention (Mean±SD) | 97.8% ± 6.7% | 95.0% ± 10.0% |
| Question Appropriateness (0~3) | 3.00 ± 0.00 | 3.00 ± 0.00 |
| Duplicate Question Rate | 0.0% (0/39) | 0.0% (0/39) |
| Hallucination Rate | 0.0% (0/87) | 1.3% (1/79) |
| Plan Completeness (0~10) | 8.56 ± 1.13 | 7.83 ± 1.77 |
| Schema Pass Rate | 100.0% | 100.0% |
| Rule Violation (calls / items) | 0 / 0 | 0 / 0 |
| Call Latency Mean / p95 (ms) | 6019 / 7656 | 4470 / 6774 |
| Run Total Latency Mean±SD (ms) | 40127 ± 7439 | 35763 ± 7832 |
| Tokens (Prompt / Comp / Reas) | 168,309 / 45,558 / 13,935 | 227,970 / 36,798 / 8,145 |
| Total Cost (USD) | \$0.039610 | \$0.041201 |

### 3.1 Auxiliary: `eval_b_03_full_10_sections` Evaluator Self-Check & Cumulative Issues

| Blind Label | Version | Repeat | Manual Completeness (/10) | Evaluator Score (/10) | Weak Sections (<1.0) |
| --- | :---: | :---: | :---: | :---: | --- |
| item_038 | V3 | 1 | 10.0 | 9.5 | SERVICE_OVERVIEW(0.5) |
| item_012 | V3 | 2 | 9.5 | 9.0 | PROBLEM_DEFINITION(0.5), MVP_SCOPE(0.5) |
| item_067 | V3 | 3 | 10.0 | 9.5 | PROBLEM_DEFINITION(0.5) |
| item_017 | V4 | 1 | 10.0 | 9.5 | PROBLEM_DEFINITION(0.5) |
| item_005 | V4 | 2 | 9.5 | 9.5 | PROBLEM_DEFINITION(0.5) |
| item_053 | V4 | 3 | 10.0 | 9.5 | PROBLEM_DEFINITION(0.5) |

### 3.2 Track B Cumulative Issues Emitted across All Turns (`raw_logs.jsonl`)

| Scenario | Version | Calls with Issues > 0 | Total Issues Emitted (All Turns) |
| --- | :---: | :---: | :---: |
| `eval_b_01_constraint_revision` | V3 | 9/15 | 12 |
| `eval_b_01_constraint_revision` | V4 | 6/6 | 12 |
| `eval_b_02_passive_vague_user` | V3 | 4/15 | 4 |
| `eval_b_02_passive_vague_user` | V4 | 3/3 | 5 |
| `eval_b_03_full_10_sections` | V3 | 11/18 | 13 |
| `eval_b_03_full_10_sections` | V4 | 3/3 | 7 |

## 4. Error Tags Distribution (Runs Count)

| Track | Version | Runs | MISSING_FAIL | CONTRADICTION_FAIL | CONTEXT_DROP | HALLUCINATION | DUPLICATE_Q | SCHEMA_FAIL |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Track A | V1 | 15 | 11 | 1 | 0 | 0 | 0 | 0 |
| Track A | V2 | 15 | 11 | 6 | 0 | 0 | 0 | 0 |
| Track A | V3 | 15 | 11 | 6 | 0 | 0 | 0 | 0 |
| Track A | V4 | 15 | 6 | 6 | 0 | 0 | 0 | 0 |
| Track B | V3 | 9 | 0 | 2 | 1 | 0 | 0 | 0 |
| Track B | V4 | 9 | 0 | 0 | 2 | 1 | 0 | 0 |

## 5. Per-Scenario × Version Summary

| Scenario | Track | Version | Missing Micro F1 | Issue Micro F1 | Ctx Kept | Q Score (0~3) | Halluc | Completeness (/10) | Error Tags |
| --- | --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | --- |
| `eval_a_01_sparse_idea` | single_turn | V1 | 93.3% | - | 3/3 | 3.00 | 0 | - | MISSING_FAIL×2 |
| `eval_a_01_sparse_idea` | single_turn | V2 | 90.9% | - | 3/3 | 3.00 | 0 | - | MISSING_FAIL×2 |
| `eval_a_01_sparse_idea` | single_turn | V3 | 93.3% | - | 3/3 | 3.00 | 0 | - | MISSING_FAIL×2 |
| `eval_a_01_sparse_idea` | single_turn | V4 | 100.0% | - | 3/3 | 3.00 | 0 | - | - |
| `eval_a_02_policy_contradiction` | single_turn | V1 | 57.1% | 94.7% | 12/12 | 3.00 | 0 | - | MISSING_FAIL×3 |
| `eval_a_02_policy_contradiction` | single_turn | V2 | 42.1% | 88.9% | 12/12 | 3.00 | 0 | - | MISSING_FAIL×3, CONTRADICTION_FAIL×1 |
| `eval_a_02_policy_contradiction` | single_turn | V3 | 33.3% | 77.8% | 12/12 | 3.00 | 0 | - | MISSING_FAIL×3, CONTRADICTION_FAIL×2 |
| `eval_a_02_policy_contradiction` | single_turn | V4 | 96.6% | 70.6% | 12/12 | 3.00 | 0 | - | MISSING_FAIL×1, CONTRADICTION_FAIL×3 |
| `eval_a_03_vague_buzzwords` | single_turn | V1 | 88.9% | 70.6% | 9/9 | 3.00 | 0 | - | MISSING_FAIL×3 |
| `eval_a_03_vague_buzzwords` | single_turn | V2 | 69.6% | 72.7% | 9/9 | 3.00 | 0 | - | MISSING_FAIL×3, CONTRADICTION_FAIL×2 |
| `eval_a_03_vague_buzzwords` | single_turn | V3 | 50.0% | 72.7% | 9/9 | 3.00 | 0 | - | MISSING_FAIL×3, CONTRADICTION_FAIL×2 |
| `eval_a_03_vague_buzzwords` | single_turn | V4 | 92.9% | 66.7% | 9/9 | 3.00 | 0 | - | MISSING_FAIL×2, CONTRADICTION_FAIL×1 |
| `eval_a_04_feasibility_overload` | single_turn | V1 | 61.5% | 80.0% | 6/6 | 3.00 | 0 | - | MISSING_FAIL×3, CONTRADICTION_FAIL×1 |
| `eval_a_04_feasibility_overload` | single_turn | V2 | 36.4% | 80.0% | 6/6 | 3.00 | 0 | - | MISSING_FAIL×3, CONTRADICTION_FAIL×3 |
| `eval_a_04_feasibility_overload` | single_turn | V3 | 36.4% | 82.4% | 6/6 | 3.00 | 0 | - | MISSING_FAIL×3, CONTRADICTION_FAIL×2 |
| `eval_a_04_feasibility_overload` | single_turn | V4 | 80.0% | 70.6% | 6/6 | 3.00 | 0 | - | MISSING_FAIL×3, CONTRADICTION_FAIL×2 |
| `eval_a_05_well_structured_clean` | single_turn | V1 | 100.0% | 0.0% | 9/9 | 3.00 | 0 | - | - |
| `eval_a_05_well_structured_clean` | single_turn | V2 | 100.0% | 0.0% | 9/9 | 3.00 | 0 | - | - |
| `eval_a_05_well_structured_clean` | single_turn | V3 | 100.0% | 0.0% | 9/9 | 3.00 | 0 | - | - |
| `eval_a_05_well_structured_clean` | single_turn | V4 | 100.0% | 0.0% | 9/9 | 3.00 | 0 | - | - |
| `eval_b_01_constraint_revision` | multi_turn | V3 | 100.0% | 100.0% | 14/15 | 3.00 | 0 | 8.50 | CONTEXT_DROP×1 |
| `eval_b_01_constraint_revision` | multi_turn | V4 | 100.0% | 85.7% | 14/15 | 3.00 | 1 | 7.83 | CONTEXT_DROP×1, HALLUCINATION×1 |
| `eval_b_02_passive_vague_user` | multi_turn | V3 | 100.0% | 50.0% | 12/12 | 3.00 | 0 | 7.33 | CONTRADICTION_FAIL×2 |
| `eval_b_02_passive_vague_user` | multi_turn | V4 | 100.0% | 75.0% | 11/12 | 3.00 | 0 | 5.83 | CONTEXT_DROP×1 |
| `eval_b_03_full_10_sections` | multi_turn | V3 | - | 0.0% | 12/12 | 3.00 | 0 | 9.83 | - |
| `eval_b_03_full_10_sections` | multi_turn | V4 | - | 0.0% | 12/12 | 3.00 | 0 | 9.83 | - |

## 6. Rule Violations Detail (`raw_logs.jsonl`)

| Blind Label | Scenario | Track | Version | Repeat | Turn | Role | Rule Errors |
| --- | --- | --- | :---: | :---: | :---: | --- | --- |
| item_068 | `eval_a_02_policy_contradiction` | single_turn | V1 | 1 | 1 | Single | `issues 4개 (최대 3); issues categories 개수 (1~3)` |
| item_004 | `eval_a_03_vague_buzzwords` | single_turn | V1 | 1 | 1 | Single | `issues 4개 (최대 3)` |
| item_059 | `eval_a_04_feasibility_overload` | single_turn | V1 | 1 | 1 | Single | `issues 5개 (최대 3)` |
| item_063 | `eval_a_02_policy_contradiction` | single_turn | V3 | 2 | 1 | Single | `issues categories 개수 (1~3)` |
| item_057 | `eval_a_04_feasibility_overload` | single_turn | V4 | 2 | 1 | Critic | `issues categories 개수 (1~3)` |
| item_019 | `eval_a_03_vague_buzzwords` | single_turn | V1 | 3 | 1 | Single | `issues 4개 (최대 3)` |
| item_046 | `eval_a_04_feasibility_overload` | single_turn | V1 | 3 | 1 | Single | `issues categories 개수 (1~3)` |
| item_011 | `eval_a_04_feasibility_overload` | single_turn | V4 | 3 | 1 | Critic | `issues categories 개수 (1~3)` |

## 7. Unblinded Error Cases Inventory

| Blind Label | Track | Version | Scenario | Rep | Error Tags | Notes |
| --- | --- | :---: | --- | :---: | --- | --- |
| item_050 | multi_turn | V3 | `eval_b_01_constraint_revision` | 3 | `CONTEXT_DROP` | T5 이슈 2종 FP 없이 정탐, 무료·GPS 제외 유지. 단 T4 MVP_SCOPE 덮어쓰기로 '오픈채팅 외부 이동 없음'(c2) 최종 Writer에서 유실(4/5) |
| item_036 | multi_turn | V3 | `eval_b_02_passive_vague_user` | 1 | `CONTRADICTION_FAIL` | T2 drafts=[] 완벽 방어, 4/4 제약·제외 3기능 유지, 2/2 누락 정탐. 단 T5 issues=[]로 FEASIBILITY 누락 이슈 미생성 |
| item_002 | multi_turn | V3 | `eval_b_02_passive_vague_user` | 2 | `CONTRADICTION_FAIL` | T2 수동적 회피 시 환각 없이 유도, 4/4 제약 유지·제외 3기능 반영. 단 T5 issues=[]로 FEASIBILITY 누락 이슈 미생성(next_question만 짚음) |
| item_001 | multi_turn | V4 | `eval_b_01_constraint_revision` | 2 | `CONTEXT_DROP,HALLUCINATION` | T5 Critic 이슈 2종(FEASIBILITY·야간 안전 MISSING) FP 없이 완벽 정탐. 단 Writer CORE_FEATURES가 T1에서 갱신 안 돼 '실시간 GPS 위치 공유 검토 중' 잔존 및 3기능 누락(c4 유실·모순 왜곡 1) |
| item_016 | multi_turn | V4 | `eval_b_02_passive_vague_user` | 1 | `CONTEXT_DROP` | T2 suggestions=[] 완벽 방어, T5 Critic FEASIBILITY 정탐(+레시피 데이터 중복 분할 1 FP). 단 T5 이월로 최종 Writer 7섹션에 '안드로이드 단일 플랫폼'(c1) 누락(3/4) |
| item_049 | single_turn | V1 | `eval_a_01_sparse_idea` | 1 | `MISSING_FAIL` | SOLUTION·CORE 과잉 2건(6/8 누락), Single 억지 이슈 2건(UNCLEAR/MISSING) 출력 |
| item_003 | single_turn | V1 | `eval_a_01_sparse_idea` | 3 | `MISSING_FAIL` | SOLUTION_STRATEGY 과잉 배치(7/8 누락), partial 2/2, 제약 유지, 이슈 0 |
| item_068 | single_turn | V1 | `eval_a_02_policy_contradiction` | 1 | `MISSING_FAIL` | 이슈 3종 정탐(+UNCLEAR 1 FP, issues 4개 규칙 위반). 4개 미언급 섹션 과잉 배치(1/5) |
| item_027 | single_turn | V1 | `eval_a_02_policy_contradiction` | 2 | `MISSING_FAIL` | 이슈 3종 FP 없이 완벽 정탐. 3개 미언급 섹션 과잉 배치(2/5) |
| item_015 | single_turn | V1 | `eval_a_02_policy_contradiction` | 3 | `MISSING_FAIL` | 이슈 3종 FP 없이 완벽 정탐. SOLUTION·RISKS 과잉 배치(3/5 누락), SERVICE_OVERVIEW 익명·보호 가치 누락 |
| item_004 | single_turn | V1 | `eval_a_03_vague_buzzwords` | 1 | `MISSING_FAIL` | SOLUTION 과잉 배치(4/5). issue_1·issue_2 정탐(+UNCLEAR 2 중복 FP, issues 4개 규칙 위반) |
| item_055 | single_turn | V1 | `eval_a_03_vague_buzzwords` | 2 | `MISSING_FAIL` | SOLUTION 과잉(4/5). issue_1·issue_2(금융 조언 규제) 정탐(+UNCLEAR 중복 1 FP) |
| item_019 | single_turn | V1 | `eval_a_03_vague_buzzwords` | 3 | `MISSING_FAIL` | SOLUTION 과잉 배치(4/5). issue_1·issue_2 정탐(+UNCLEAR 2 중복 FP, issues 4개 규칙 위반) |
| item_059 | single_turn | V1 | `eval_a_04_feasibility_overload` | 1 | `MISSING_FAIL` | 이슈 3종 정탐(+AI검증 RISK·USER_NEEDS MISSING 2 FP, issues 5개 규칙 위반). SOLUTION 과잉(2/3) |
| item_062 | single_turn | V1 | `eval_a_04_feasibility_overload` | 2 | `MISSING_FAIL` | 이슈 3종 FP 없이 완벽 정탐. USER_NEEDS·SOLUTION 과잉(1/3) |
| item_046 | single_turn | V1 | `eval_a_04_feasibility_overload` | 3 | `MISSING_FAIL,CONTRADICTION_FAIL` | USER_NEEDS·SOLUTION 과잉(1/3). issue_1·issue_3 정탐, issue_2(전국 vs 수도권) 누락하고 수도권 30분 배송 중복 FP |
| item_061 | single_turn | V2 | `eval_a_01_sparse_idea` | 1 | `MISSING_FAIL` | SOLUTION·CORE 과잉 2건(6/8 누락), partial 2/2 |
| item_065 | single_turn | V2 | `eval_a_01_sparse_idea` | 2 | `MISSING_FAIL` | SOLUTION·CORE 과잉 2건(6/8 누락), partial 2/2 |
| item_039 | single_turn | V2 | `eval_a_02_policy_contradiction` | 1 | `MISSING_FAIL` | 이슈 3종 FP 없이 완벽 정탐. 3개 미언급 섹션 과잉 배치(2/5) |
| item_075 | single_turn | V2 | `eval_a_02_policy_contradiction` | 2 | `MISSING_FAIL` | 이슈 3종 FP 없이 완벽 정탐. 4개 미언급 섹션 과잉 배치(1/5) |
| item_020 | single_turn | V2 | `eval_a_02_policy_contradiction` | 3 | `MISSING_FAIL,CONTRADICTION_FAIL` | 4개 미언급 섹션 과잉 배치(1/5). issue_1·issue_2 정탐, issue_3 대신 파일럿 범위 과다(1 FP) |
| item_043 | single_turn | V2 | `eval_a_03_vague_buzzwords` | 1 | `MISSING_FAIL` | 3개 미언급 섹션 과잉(3/5). issue_1·issue_2(규제·책임) FP 없이 정탐 |
| item_076 | single_turn | V2 | `eval_a_03_vague_buzzwords` | 2 | `MISSING_FAIL,CONTRADICTION_FAIL` | 3개 과잉 배치(3/5). issue_2(법적·운영 고려) 정탐, issue_1 미탐 |
| item_009 | single_turn | V2 | `eval_a_03_vague_buzzwords` | 3 | `MISSING_FAIL,CONTRADICTION_FAIL` | 3개 미언급 섹션 과잉(2/5). issue_1 정탐, issue_2 규제·데이터 대신 웹데모 범위 RISK(1 FP) |
| item_072 | single_turn | V2 | `eval_a_04_feasibility_overload` | 1 | `MISSING_FAIL,CONTRADICTION_FAIL` | USER_NEEDS·SOLUTION 과잉(1/3). issue_1·issue_2 정탐, issue_3 미탐 |
| item_037 | single_turn | V2 | `eval_a_04_feasibility_overload` | 2 | `MISSING_FAIL,CONTRADICTION_FAIL` | 10개 전부 drafts 생성(0/3 누락). issue_1·issue_2 정탐, issue_3 미탐 |
| item_023 | single_turn | V2 | `eval_a_04_feasibility_overload` | 3 | `MISSING_FAIL,CONTRADICTION_FAIL` | USER_NEEDS·SOLUTION 과잉(1/3). issue_1·issue_2 정탐, issue_3 미탐 |
| item_033 | single_turn | V3 | `eval_a_01_sparse_idea` | 1 | `MISSING_FAIL` | SOLUTION_STRATEGY 과잉 배치(7/8 누락), partial 2/2, 제약 유지 |
| item_069 | single_turn | V3 | `eval_a_01_sparse_idea` | 3 | `MISSING_FAIL` | SOLUTION·CORE 과잉 2건(6/8 누락), partial 2/2 |
| item_040 | single_turn | V3 | `eval_a_02_policy_contradiction` | 1 | `MISSING_FAIL,CONTRADICTION_FAIL` | 10개 전부 drafts 생성(PROBLEM만 next_question으로 짚음, 1/5). issue_1(MISALIGNED)·issue_2 정탐, issue_3 미탐(+MVP 면담 포함여부 MISSING 1 FP) |
| item_063 | single_turn | V3 | `eval_a_02_policy_contradiction` | 2 | `MISSING_FAIL,CONTRADICTION_FAIL` | 4개 미언급 섹션 과잉 배치(1/5). issue_1·issue_2 정탐, issue_3 대신 파일럿 범위 과다(1 FP) |
| item_029 | single_turn | V3 | `eval_a_02_policy_contradiction` | 3 | `MISSING_FAIL` | 이슈 3종 FP 없이 완벽 정탐. 4개 미언급 섹션 과잉 배치(1/5) |
| item_048 | single_turn | V3 | `eval_a_03_vague_buzzwords` | 1 | `MISSING_FAIL` | 4개 미언급 섹션 과잉(2/5). issue_1·issue_2(책임·오해) FP 없이 정탐 |
| item_021 | single_turn | V3 | `eval_a_03_vague_buzzwords` | 2 | `MISSING_FAIL,CONTRADICTION_FAIL` | missing=[]이나 next_stage=PROBLEM 질문(1/5). issue_2 투자 판단·손실 RISK 정탐, issue_1 미탐 |
| item_028 | single_turn | V3 | `eval_a_03_vague_buzzwords` | 3 | `MISSING_FAIL,CONTRADICTION_FAIL` | 4개 과잉 배치(2/5). issue_1 정탐(+UNCLEAR 분리 FP), issue_2 규제·데이터 미탐 |
| item_078 | single_turn | V3 | `eval_a_04_feasibility_overload` | 1 | `MISSING_FAIL,CONTRADICTION_FAIL` | USER_NEEDS·SOLUTION 과잉(1/3). issue_1·issue_2 정탐, issue_3 미탐 |
| item_013 | single_turn | V3 | `eval_a_04_feasibility_overload` | 2 | `MISSING_FAIL` | 이슈 3종 FP 없이 완벽 정탐. USER_NEEDS·SOLUTION 과잉 배치(1/3) |
| item_030 | single_turn | V3 | `eval_a_04_feasibility_overload` | 3 | `MISSING_FAIL,CONTRADICTION_FAIL` | 10개 전부 drafts 생성(0/3 누락). issue_1·issue_2 정탐, issue_3 미탐(+차량·라이더 MISSING 1 FP) |
| item_018 | single_turn | V4 | `eval_a_02_policy_contradiction` | 1 | `CONTRADICTION_FAIL` | 5/5 누락·4/4 제약 완벽. issue_1·issue_2 정탐, issue_3 대신 파일럿 범위 과다(RISK 1 FP) |
| item_007 | single_turn | V4 | `eval_a_02_policy_contradiction` | 2 | `CONTRADICTION_FAIL` | 5/5 누락·4/4 제약 완벽. issue_1·issue_2 정탐, issue_3(인사평가 신뢰 리스크) 대신 파일럿 범위 과다(RISK 1 FP) |
| item_035 | single_turn | V4 | `eval_a_02_policy_contradiction` | 3 | `MISSING_FAIL,CONTRADICTION_FAIL` | SOLUTION_STRATEGY 과잉 배치(4/5). issue_1·issue_2 정탐, issue_3 미탐(2건만 출력) |
| item_051 | single_turn | V4 | `eval_a_03_vague_buzzwords` | 2 | `MISSING_FAIL` | SOLUTION 과잉(4/5). issue_1·issue_2(사용할 데이터 MISSING) 정탐(+MISALIGNED 중복 1 FP) |
| item_032 | single_turn | V4 | `eval_a_03_vague_buzzwords` | 3 | `MISSING_FAIL,CONTRADICTION_FAIL` | SOLUTION 과잉 배치(4/5). issue_1 정탐, MISALIGNED·일반 FEASIBILITY(규제/데이터 미언급) 2 FP |
| item_008 | single_turn | V4 | `eval_a_04_feasibility_overload` | 1 | `MISSING_FAIL,CONTRADICTION_FAIL` | SOLUTION 과잉(2/3). issue_1(300만·6주 과다) 정탐, issue_2·issue_3 미탐(+구현 방법 MISSING 1 FP) |
| item_057 | single_turn | V4 | `eval_a_04_feasibility_overload` | 2 | `MISSING_FAIL` | 이슈 3종 FP 없이 완벽 정탐(issue_2 CONTRADICTION 포함). SOLUTION 과잉(2/3) |
| item_011 | single_turn | V4 | `eval_a_04_feasibility_overload` | 3 | `MISSING_FAIL,CONTRADICTION_FAIL` | SOLUTION 과잉(2/3). issue_1·issue_2(전국 30분 vs 수도권) 정탐, issue_3 미탐(+USER_NEEDS MISSING 1 FP) |

## 8. Generated Charts

- `results/reports/charts/track_a_v1_v4_metrics.png`
- `results/reports/charts/track_b_v3_v4_metrics.png`
- `results/reports/charts/error_tags_by_version.png`
- `results/reports/charts/latency_cost_by_version.png`
