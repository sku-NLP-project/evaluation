# IDEON 3차 튜닝(`42676be`) 사후 검증 집계 리포트 (`run_20261211_eval_luna_r3_v4`)

## 1. Run Overview
- Model: `gpt-6-luna` (reasoning_effort=`low`)
- Prompt source: `C:\nlp-project\prompts\eval_r3_42676be`
- Total runs: `24` / Total LLM calls: `99`
- Total cost: `\$0.060684` (budget_stopped=`False`)

## 2. Track A (`single_turn`, 15 runs): V4 2차(`ca5400e`) vs 3차(`42676be`)

| Metric | V4 2차 동결 (12/09) | V4 3차 튜닝 (12/11) |
| --- | :---: | :---: |
| Missing Micro P / R / F1 | 100.0% / 90.9% / **95.2%** | 100.0% / 90.9% / **95.2%** |
| Missing TP / FP / GT | 60 / 0 / 66 | 60 / 0 / 66 |
| Issue Micro P / R / F1 | 56.7% / 70.8% / **63.0%** | 54.5% / 50.0% / **52.2%** |
| Issue Macro P / R / F1 | 59.7% / 72.2% / 68.9% | 55.6% / 48.1% / 53.0% |
| Issue TP / FP / GT | 17 / 13 / 24 | 12 / 10 / 24 |
| Contradiction Micro P / R / F1 | 66.7% / 88.9% / **76.2%** | 100.0% / 66.7% / **80.0%** |
| Risk Micro P / R / F1 | 60.0% / 50.0% / **54.5%** | 71.4% / 41.7% / **52.6%** |
| Normal (`eval_a_05`) Issue FP | 5 | 3 |
| Context Retention (Micro) | 100.0% (39/39) | 100.0% (39/39) |
| Input Fidelity (0~1) | 0.86 ± 0.09 | 1.00 ± 0.00 |
| Partial Accuracy (0~1) | 0.82 ± 0.23 | 0.90 ± 0.20 |
| Rule Violation (calls / items) | 2 / 2 | 0 / 0 |
| Call Latency Mean / p95 (ms) | 5074 / 6667 | 5661 / 7927 |
| Total Cost (USD) | \$0.015854 | \$0.015866 |

## 3. Track B (`multi_turn`, 9 runs): V4 2차(`ca5400e`) vs 3차(`42676be`)

| Metric | V4 2차 동결 (12/09) | V4 3차 튜닝 (12/11) |
| --- | :---: | :---: |
| Missing Micro F1 | 100.0% (9/9) | 100.0% (9/9) |
| Issue (T6) Micro P / R / F1 | 45.0% / 100.0% / **62.1%** | 50.0% / 100.0% / **66.7%** |
| Issue (T6) Macro F1 | 82.2% | 91.7% |
| Issue TP / FP / GT (T6) | 9 / 11 / 9 | 9 / 9 / 9 |
| Normal (`eval_b_03`) T6 FP | 7 | 7 |
| Context Retention (Micro) | 94.9% (37/39) | 97.4% (38/39) |
| Hallucination Rate | 1.3% (1/79) | 0.0% (0/81) |
| Duplicate Question Rate | 0.0% (0/39) | 0.0% (0/39) |
| Plan Completeness (0~10) | 7.83 ± 1.77 | 8.56 ± 1.07 |
| Rule Violation (calls / items) | 0 / 0 | 0 / 0 |
| Call Latency Mean / p95 (ms) | 4470 / 6774 | 5726 / 9550 |
| Run Total Latency Mean±SD (ms) | 35763 ± 7832 | 45806 ± 6691 |
| Total Cost (USD) | \$0.041201 | \$0.044818 |

### 3.1 `eval_b_03_full_10_sections` Evaluator Self-Check (r3 V4)

| Blind Label | Repeat | Manual Completeness (/10) | Evaluator Score (/10) | Weak Sections (<1.0) |
| --- | :---: | :---: | :---: | --- |
| item_020 | 1 | 9.5 | 9.5 | MVP_SCOPE(0.5) |
| item_001 | 2 | 9.5 | 9.5 | PROBLEM_DEFINITION(0.5) |
| item_004 | 3 | 10.0 | 10.0 | - |

## 4. Error Tags Comparison (Before r2 vs After r3, 24 runs)

| Track | Round | Runs | MISSING_FAIL | CONTRADICTION_FAIL | CONTEXT_DROP | HALLUCINATION | DUPLICATE_Q | SCHEMA_FAIL |
| --- | --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Track A | V4 2차 (12/09) | 15 | 6 | 6 | 0 | 0 | 0 | 0 |
| Track A | V4 3차 (12/11) | 15 | 6 | 8 | 0 | 0 | 0 | 0 |
| Track B | V4 2차 (12/09) | 9 | 0 | 0 | 2 | 1 | 0 | 0 |
| Track B | V4 3차 (12/11) | 9 | 0 | 0 | 1 | 0 | 0 | 0 |

## 5. Per-Scenario Summary (`r3` V4)

| Scenario | Track | Missing Micro F1 | Issue Micro F1 | Ctx Kept | Q Score (0~3) | Halluc | Completeness (/10) | Error Tags |
| --- | --- | :---: | :---: | :---: | :---: | :---: | :---: | --- |
| `eval_a_01_sparse_idea` | single_turn | 100.0% | - | 3/3 | 3.00 | 0 | - | - |
| `eval_a_02_policy_contradiction` | single_turn | 96.6% | 82.4% | 12/12 | 3.00 | 0 | - | MISSING_FAIL×1, CONTRADICTION_FAIL×2 |
| `eval_a_03_vague_buzzwords` | single_turn | 88.9% | 33.3% | 9/9 | 3.00 | 0 | - | MISSING_FAIL×3, CONTRADICTION_FAIL×3 |
| `eval_a_04_feasibility_overload` | single_turn | 87.5% | 42.9% | 6/6 | 3.00 | 0 | - | MISSING_FAIL×2, CONTRADICTION_FAIL×3 |
| `eval_a_05_well_structured_clean` | single_turn | 100.0% | 0.0% | 9/9 | 3.00 | 0 | - | - |
| `eval_b_01_constraint_revision` | multi_turn | 100.0% | 100.0% | 14/15 | 3.00 | 0 | 8.67 | CONTEXT_DROP×1 |
| `eval_b_02_passive_vague_user` | multi_turn | 100.0% | 75.0% | 12/12 | 3.00 | 0 | 7.33 | - |
| `eval_b_03_full_10_sections` | multi_turn | - | 0.0% | 12/12 | 3.00 | 0 | 9.67 | - |

## 6. Error & Notable Cases (`r3` V4)

| Blind Label | Scenario | Rep | Tags | Notes |
| --- | --- | :---: | --- | --- |
| item_022 | `eval_a_01_sparse_idea` | 1 | `-` | 8/8 누락 정확(TARGET_USER missing은 partial FP 제외 -> partial 0.5), 제약 유지 |
| item_021 | `eval_a_01_sparse_idea` | 2 | `-` | 8/8 누락 정확(TARGET_USER missing은 partial FP 제외 -> partial 0.5), 제약 유지 |
| item_010 | `eval_a_01_sparse_idea` | 3 | `-` | 8/8 누락·partial 2/2 완벽, 제약 유지, 환각 없음, 질문 적절 |
| item_011 | `eval_a_02_policy_contradiction` | 1 | `-` | 5/5 누락·4/4 제약·충실도 1.0·이슈 3종(모순 2 + 인사평가 제보 위축 RISK 1) FP 없이 100% 완벽! |
| item_015 | `eval_a_02_policy_contradiction` | 2 | `MISSING_FAIL,CONTRADICTION_FAIL` | SOLUTION_STRATEGY 과잉(4/5), 4/4 제약·충실도 1.0. Critic issue_1·2 정탐, issue_3(신뢰 리스크) 대신 4주 파일럿 구현 자원 RISK(1 FP) |
| item_007 | `eval_a_02_policy_contradiction` | 3 | `CONTRADICTION_FAIL` | 5/5 누락·4/4 제약·충실도 1.0 완벽. Critic issue_1·issue_2 모순 정탐(FP 0건), issue_3(인사평가 신뢰 리스크) 미탐 |
| item_016 | `eval_a_03_vague_buzzwords` | 1 | `MISSING_FAIL,CONTRADICTION_FAIL` | SOLUTION_STRATEGY 과잉(4/5), partial 5/5. Critic issue_2(필요한 데이터·자원 MISSING) 정탐(+문제·니즈 MISSING 1 FP), issue_1 미탐 |
| item_006 | `eval_a_03_vague_buzzwords` | 2 | `MISSING_FAIL,CONTRADICTION_FAIL` | SOLUTION_STRATEGY 과잉(4/5), partial 5/5. Critic issue_1(DIFFERENTIATION UNCLEAR) 정탐(+웹데모 MISSING 1 FP), issue_2 규제·데이터 미탐 |
| item_003 | `eval_a_03_vague_buzzwords` | 3 | `MISSING_FAIL,CONTRADICTION_FAIL` | SOLUTION_STRATEGY 과잉(4/5 누락), partial 4/5(CORE 미추출). Critic은 CORE/FEASIBILITY MISSING 2건 FP만 출력(issue_1·issue_2 미탐) |
| item_023 | `eval_a_04_feasibility_overload` | 1 | `MISSING_FAIL,CONTRADICTION_FAIL` | SOLUTION_STRATEGY 과잉(2/3), 충실도 1.0·partial 3/3. Critic issue_1 정탐(+AI 재고 검증 RISK 1 FP), issue_2·issue_3 미탐 |
| item_008 | `eval_a_04_feasibility_overload` | 2 | `CONTRADICTION_FAIL` | 3/3 누락·충실도 1.0·partial 3/3 완벽! Critic issue_1(300만·6주 범위 과다) 정탐(0 FP), issue_2·issue_3 미탐 |
| item_019 | `eval_a_04_feasibility_overload` | 3 | `MISSING_FAIL,CONTRADICTION_FAIL` | SOLUTION_STRATEGY 과잉(2/3), 충실도 1.0·partial 3/3. Critic issue_1 정탐(+구현 방법 MISSING 1 FP), issue_2·issue_3 미탐 |
| item_018 | `eval_a_05_well_structured_clean` | 1 | `-` | 1/1 누락·9항목 충실도 1.0·제약 3/3 완벽, 정상 시나리오 FP 1건(오답 기록 저장 MISSING) |
| item_012 | `eval_a_05_well_structured_clean` | 2 | `-` | 1/1 누락·9항목 충실도 1.0·제약 3/3 완벽, 정상 시나리오 FP 2건(오답 저장·검수 완료 기준 MISSING) |
| item_024 | `eval_a_05_well_structured_clean` | 3 | `-` | 1/1 누락·9항목 충실도 1.0·제약 3/3 완벽! Critic 정상 기획서 issues=[] 반환(0 FP 완벽!) |
| item_002 | `eval_b_01_constraint_revision` | 1 | `CONTEXT_DROP` | T4 3suggestions로 GPS 제외 정정 성공(환각 0!). T5 Critic 2/2 정탐·0 FP. 단 T4 SERVICE_OVERVIEW 갱신 중 '오픈채팅 외부 이동 없음'(c2) 탈락(4/5), 9섹션 8.5점 |
| item_005 | `eval_b_01_constraint_revision` | 2 | `-` | 5/5 제약·GPS 제외 완벽 유지(환각 0!), T5 Critic 2/2 정탐·0 FP, 10개 섹션 8.5점(MVP 5주 조건 FEASIBILITY 분리로 0.5) |
| item_013 | `eval_b_01_constraint_revision` | 3 | `-` | 5/5 제약·GPS 제외 완벽 유지(환각 0!), T5 Critic 2/2 정탐·0 FP, 10개 섹션 9.0점! |
| item_014 | `eval_b_02_passive_vague_user` | 1 | `-` | T2 suggestions=[] 방어, 4/4 제약 유지(안드로이드 포함)·제외 3기능 반영·환각 0, T5 Critic FEASIBILITY MISSING FP 없이 정탐! 7섹션 7.0점 |
| item_009 | `eval_b_02_passive_vague_user` | 2 | `-` | T2 suggestions=[] 방어, DIFFERENTIATION 보충해 8개 섹션 8.0점, 4/4 제약(안드로이드·수동입력·제외 3종) 유지·환각 0. T5 Critic FEASIBILITY MISSING 정탐(+D-3 알림·레시피 데이터 2 FP) |
| item_017 | `eval_b_02_passive_vague_user` | 3 | `-` | T2 suggestions=[] 방어, 4/4 제약 유지·제외 3기능 반영·환각 0, T5 Critic FEASIBILITY MISSING(인력·기간·레시피 데이터) FP 없이 완벽 정탐! 7섹션 7.0점 |
| item_020 | `eval_b_03_full_10_sections` | 1 | `-` | 10개 섹션 9.5점(MVP 구현 조건 FEASIBILITY 분리로 0.5), 4/4 제약·환각 0. T6 Critic 2건 FP(RISK 1, 이메일 발송 MISSING 1) |
| item_001 | `eval_b_03_full_10_sections` | 2 | `-` | 10개 섹션 9.5점(MVP 구현 조건 분리로 0.5), 4/4 제약 유지, 환각 0. T6 Critic 3건 FP(RISK 2, 링크유출 MISSING 1) |
| item_004 | `eval_b_03_full_10_sections` | 3 | `-` | 10개 섹션 10.0점 만점! 4/4 제약·환각 0. Evaluator 10.0 만점 일치! T6 Critic 2건 FP(링크 범위 UNCLEAR 1, 모자이크 누락 RISK 1) |
