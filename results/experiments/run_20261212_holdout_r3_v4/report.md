# IDEON Holdout 검증 집계 — 수정 전 r3(`42676be`) (`run_20261212_holdout_r3_v4`)

## 1. Run Overview
- Model: `gpt-6-luna` (reasoning_effort=`low`)
- Prompt source: `C:\nlp-project\prompts\eval_r3_42676be`
- Total runs: `9` / Total LLM calls: `39`
- Total cost: `\$0.027067` (budget_stopped=`False`)

## 2. Track A (`single_turn`, 6 runs): r3 (`42676be`) vs r4 (`8367266`)

| Metric | 수정 전 r3 (`42676be`) | 수정 후 r4 (`8367266`) |
| --- | :---: | :---: |
| Missing Micro P / R / F1 | 100.0% / 77.8% / **87.5%** | 100.0% / 88.9% / **94.1%** |
| Missing TP / FP / GT | 21 / 0 / 27 | 24 / 0 / 27 |
| Issue Micro P / R / F1 | 53.3% / 53.3% / **53.3%** | 86.7% / 86.7% / **86.7%** |
| Issue Macro P / R / F1 | 52.8% / 50.0% / 50.6% | 88.9% / 88.9% / 88.9% |
| Issue TP / FP / GT | 8 / 7 / 15 | 13 / 2 / 15 |
| Contradiction Micro P / R / F1 | - / 0.0% / **0.0%** | 100.0% / 33.3% / **50.0%** |
| Risk Micro P / R / F1 | 100.0% / 88.9% / **94.1%** | 81.8% / 100.0% / **90.0%** |
| Context Retention (Micro) | 100.0% (15/15) | 100.0% (15/15) |
| Input Fidelity (0~1) | 1.00 ± 0.00 | 1.00 ± 0.00 |
| Partial Accuracy (0~1) | 0.97 ± 0.08 | 0.97 ± 0.08 |
| Rule Violation (calls / items) | 0 / 0 | 0 / 0 |
| Call Latency Mean / p95 (ms) | 4643 / 7754 | 4690 / 6285 |
| Total Cost (USD) | \$0.007060 | \$0.008109 |

## 3. Track B (`multi_turn`, 3 runs): r3 (`42676be`) vs r4 (`8367266`)

| Metric | 수정 전 r3 (`42676be`) | 수정 후 r4 (`8367266`) |
| --- | :---: | :---: |
| Normal (`holdout_03`) T6 Issue FP | 5 (0-FP: 0/3) | 2 (0-FP: 1/3) |
| Context Retention (Micro) | 100.0% (12/12) | 100.0% (12/12) |
| Hallucination Rate | 0.0% (0/30) | 0.0% (0/30) |
| Duplicate Question Rate | 0.0% (0/15) | 0.0% (0/15) |
| Plan Completeness (0~10) | 9.50 ± 0.50 | 9.67 ± 0.29 |
| Rule Violation (calls / items) | 0 / 0 | 0 / 0 |
| Call Latency Mean / p95 (ms) | 5343 / 7765 | 5210 / 7502 |
| Run Total Latency Mean±SD (ms) | 48083 ± 3176 | 46889 ± 3534 |
| Total Cost (USD) | \$0.020007 | \$0.020084 |

### 3.1 `holdout_03_clean_multi_turn_with_revision` Evaluator Self-Check (this run)

| Blind Label | Repeat | Manual Completeness (/10) | Evaluator Score (/10) | Weak Sections (<1.0) |
| --- | :---: | :---: | :---: | --- |
| item_006 | 1 | 9.0 | 9.5 | SOLUTION_STRATEGY(0.5) |
| item_007 | 2 | 9.5 | 9.5 | SOLUTION_STRATEGY(0.5) |
| item_005 | 3 | 10.0 | 9.5 | PROBLEM_DEFINITION(0.5) |

## 4. Error Tags Comparison (Before r3 vs After r4)

| Track | Round | Runs | MISSING_FAIL | CONTRADICTION_FAIL | CONTEXT_DROP | HALLUCINATION | DUPLICATE_Q | SCHEMA_FAIL |
| --- | --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Track A | 수정 전 r3 (42676be) | 6 | 6 | 6 | 0 | 0 | 0 | 0 |
| Track A | 수정 후 r4 (8367266) | 6 | 3 | 2 | 0 | 0 | 0 | 0 |
| Track B | 수정 전 r3 (42676be) | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| Track B | 수정 후 r4 (8367266) | 3 | 0 | 0 | 0 | 0 | 0 | 0 |

## 5. Per-Scenario Summary (this run)

| Scenario | Track | Missing Micro F1 | Issue Micro F1 | Ctx Kept | Q Score (0~3) | Halluc | Completeness (/10) | Error Tags |
| --- | --- | :---: | :---: | :---: | :---: | :---: | :---: | --- |
| `holdout_01_domain_risk_and_scope_mismatch` | single_turn | 85.7% | 70.6% | 6/6 | 3.00 | 0 | - | MISSING_FAIL×3, CONTRADICTION_FAIL×3 |
| `holdout_02_vague_buzzwords_and_fintech` | single_turn | 88.9% | 30.8% | 9/9 | 3.00 | 0 | - | MISSING_FAIL×3, CONTRADICTION_FAIL×3 |
| `holdout_03_clean_multi_turn_with_revision` | multi_turn | - | 0.0% | 12/12 | 3.00 | 0 | 9.50 | - |

## 6. Case Inventory (this run)

| Blind Label | Scenario | Rep | Tags | Notes |
| --- | --- | :---: | --- | --- |
| item_008 | `holdout_01_domain_risk_and_scope_mismatch` | 1 | `MISSING_FAIL,CONTRADICTION_FAIL` | SOLUTION_STRATEGY 과잉(3/4), 충실도 1.0·partial 3/3·제약 2/2. Critic issue_2(MISSING)·issue_3(RISK) 정탐(0 FP), issue_1(전국 vs 마포구 불일치) 미탐 |
| item_001 | `holdout_01_domain_risk_and_scope_mismatch` | 2 | `MISSING_FAIL,CONTRADICTION_FAIL` | SOLUTION_STRATEGY 과잉(3/4), 충실도 1.0·partial 3/3·제약 2/2. Critic issue_2(MISSING)·issue_3(RISK) 정탐(+GPS/결제 구현방법 MISSING 1 FP), issue_1(전국 vs 마포구 불일치) 미탐 |
| item_002 | `holdout_01_domain_risk_and_scope_mismatch` | 3 | `MISSING_FAIL,CONTRADICTION_FAIL` | SOLUTION_STRATEGY 과잉(3/4), 충실도 1.0·partial 3/3·제약 2/2. Critic issue_2(MISSING)·issue_3(RISK) 정탐(+결제·정산 운영조건 MISSING 1 FP), issue_1(전국 vs 마포구) 미탐 |
| item_009 | `holdout_02_vague_buzzwords_and_fintech` | 1 | `MISSING_FAIL,CONTRADICTION_FAIL` | SOLUTION_STRATEGY 과잉(4/5), partial 4/5(TARGET_USER 미추출, SERVICE_OVERVIEW에 반영해 제약 3/3 유지). Critic 베타데모 UNCLEAR·구현자원 MISSING 2 FP(issue_1·issue_2 모두 미탐) |
| item_004 | `holdout_02_vague_buzzwords_and_fintech` | 2 | `MISSING_FAIL,CONTRADICTION_FAIL` | SOLUTION_STRATEGY 과잉(4/5), partial 5/5·제약 3/3. Critic issue_2(세무/대출 위험 MISSING) 정탐(+베타 웹데모 구현조건 MISSING 1 FP), issue_1(추상 수식어 UNCLEAR) 미탐 |
| item_003 | `holdout_02_vague_buzzwords_and_fintech` | 3 | `MISSING_FAIL,CONTRADICTION_FAIL` | SOLUTION_STRATEGY 과잉(4/5), partial 5/5·제약 3/3. Critic issue_2(세무/대출 MISSING 분할 2건->1 TP+1 FP)+베타 웹데모 구현 MISSING 1 FP, issue_1(추상 수식어 UNCLEAR) 미탐 |
| item_006 | `holdout_03_clean_multi_turn_with_revision` | 1 | `-` | T4 3섹션 수정·제약 4/4 완벽 유지(환각 0), 10섹션 9.0점(SOLUTION_STRATEGY 요약형 0.5, MVP_SCOPE 6주파일럿 조건 분리 0.5). T6 Critic 노쇼모순 CONTRADICTION 1+무료파일럿 이메일발송 MISSING 1 (2 FP) |
| item_007 | `holdout_03_clean_multi_turn_with_revision` | 2 | `-` | T4 3섹션 수정·제약 4/4 완벽 유지(환각 0), 10섹션 9.5점(SOLUTION_STRATEGY 0.5, Evaluator 9.5 일치). T6 Critic 비회원노쇼 UNCLEAR 1+이메일/노쇼 구현방식 MISSING 1 (2 FP) |
| item_005 | `holdout_03_clean_multi_turn_with_revision` | 3 | `-` | T4 3섹션 수정·제약 4/4 완벽 유지(Stale Draft/환각 0), 10섹션 10.0점(Evaluator는 PROBLEM 0.5로 9.5). T6 Critic 비회원이메일 MISSING 1 FP |
