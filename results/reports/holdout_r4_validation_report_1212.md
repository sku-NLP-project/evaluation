# IDEON PR #15(`8367266`) 미공개 Holdout 3종 A/B 검증 보고서 (2026-12-12)

## 1. Executive Summary

`sku-NLP-project/backend` `develop` 브랜치의 **PR #15(커밋 `8367266` / `0bdc4c2`)** 에서 수정된 프롬프트를 학습·튜닝·기존 본시험(`dev` 3종, `eval` 8종)과 도메인이 전혀 겹치지 않는 **신규 미공개 Holdout 시나리오 3종(`scenarios/holdout/`)** 으로 수정 전(`r3: 42676be`) vs 수정 후(`r4: 8367266`) 동일 조건 A/B 비교 검증을 수행하였다.

- **프롬프트 변경 범위**: 동기화된 8개 프롬프트 중 **`v4/critic.md` (`7,078` bytes)만 변경**되었으며, `v1~v3/single.md` 및 `v4/{planner,interviewer,evaluator,writer}.md` 7개 파일은 `r3(42676be)`와 바이트 단위로 100% 동일하다.
- **PR #15(`0bdc4c2`) 핵심 개선 내용**:
  1. **유형별 필터링(단계 6)**: 기존 일괄 3질문 필터(`r3`)를 문제 유형별 맞춤 판정으로 개편해 Track A 정탐 손실 완화.
  2. **`[영역 위험]` 및 우선순위 규칙**: 돈(금융·대출·결제), 몸과 건강, 사람의 정보(위치·사진), 취약 사용자(미성년자·고령자), 양면 시장 초기 확보를 `RISK`로, 추상 수식어를 `UNCLEAR`로 **`MISSING`보다 우선 탐지**하고, 타깃·지역·범위·수치 불일치를 `CONTRADICTION`/`MISALIGNED`로 탐지.
  3. **`[구현 세부]` 오탐(FP) 억제 규칙**: 저장·알림 전송 수단·도구, 링크·권한 방식, 무료 티어 한도, 정확도 기준, 이미 제시된 대응책 재지적, 빈 항목 반복 지적을 금지.
- **실험 통제 조건**: 확정 모델 **`gpt-6-luna`** (`reasoning_effort="low"`, `structured_outputs=True`, `seed=42`, `repeat=3`), 총 **18 runs / 78 LLM calls** (`r3` 9 runs/39 calls `$0.027067` + `r4` 9 runs/39 calls `$0.028193`, 합계 `$0.055260`), **스키마 통과율 `100.0%`**, API/규칙 오류 `0건`.

### 핵심 A/B 판정 요약 (`r3 42676be` → `r4 8367266`)

| 영역 | 핵심 지표 | 수정 전 (`r3: 42676be`) | 수정 후 (`r4: 8367266`) | 변화 |
|---|---|---:|---:|---:|
| **Track A (단일 턴 2종)** | 이슈 탐지 Micro **F1** (`P / R`) | `53.3%` (`53.3% / 53.3%`) | **`86.7%`** (`86.7% / 86.7%`) | **`+33.4%p`** |
| **Track A (단일 턴 2종)** | 이슈 탐지 Macro **F1** | `50.6%` | **`88.9%`** | **`+38.3%p`** |
| **Track A (단일 턴 2종)** | 이슈 TP / FP / GT | `8 / 7 / 15` | **`13 / 2 / 15`** | **TP +5, FP -5** |
| **Track A (`holdout_02`)** | 추상 수식어 `UNCLEAR` + 금융 `RISK` F1 | `30.8%` (`2 TP / 5 FP`) | **`100.0%`** (`6 TP / 0 FP`) | **`+69.2%p`** |
| **Track A (단일 턴 2종)** | 누락 탐지 Micro **F1** (`TP/GT`) | `87.5%` (`21/27`) | **`94.1%`** (`24/27`) | **`+6.6%p`** |
| **Track B (`holdout_03`)** | 정상 완결 기획서 T6 Critic 오탐(FP) | `5건` (`0-FP: 0/3`) | **`2건`** (`0-FP: 1/3`) | **`-60.0%`** |
| **Track B (`holdout_03`)** | 문맥 유지율 / 비환각률 (T4 3섹션 수정) | `100% (12/12)` / `100% (0/30)` | `100% (12/12)` / `100% (0/30)` | **완벽 유지** |
| **Track B (`holdout_03`)** | 최종 기획 완성도 (`0~10`, Mean±SD) | `9.50 ± 0.50` | **`9.67 ± 0.29`** | **`+0.17`** |
| **전체 A+B (9 runs)** | Critic `MISSING` 타입 발생 건수 | `14건` | **`0건`** | **`-100%`** |

> **종합 판정**: PR #15(`8367266`)의 `v4/critic.md` 개정은 **미공개 Holdout 시나리오에서 매우 뚜렷한 개선**을 입증하였다. 기존 `r3`에서 `MISSING` 구현 세부 지적으로 번지던 노이즈 14건이 **0건으로 완전 소멸**했고, Track A 이슈 F1이 `53.3% → 86.7%(+33.4%p)`로 급상승했으며, 정상 멀티 턴 기획서(`holdout_03`) 오탐도 `5건 → 2건(-60%)`으로 줄었다.

---

## 2. 실험 설계 및 신규 비공개 Holdout 시나리오 3종

기존 `dev`(3종)와 `eval`(8종)에서 한 번도 다루지 않은 도메인(아동 등하원 시터 매칭, 프리랜서 세무·대출 중개, 소극장 당일 잔여석 예매)으로 PR #15의 핵심 변경 항목을 정조준하는 3개 시나리오를 설계하였다.

| 시나리오 ID | 트랙 (턴) | 서비스 도메인 | 정답(GT) 구성 | 핵심 검증 타깃 |
|---|---|---|---|---|
| `holdout_01_domain_risk_and_scope_mismatch` | `single_turn` (1턴, Planner→Critic) | 초등학생 등하원 동행 시터 매칭 앱 **'안전등교'** | Missing `4`, Issue `3` (모순 `1` + 위험 `2`), Provided `3`, Partial `3`, 제약 `2` | `전국 vs 마포구 1개 학군` 불일치(`CONTRADICTION`/`MISALIGNED`), 미성년자 GPS·대면 안전 `[영역 위험]`, 200만 원·4주 과다 범위 + **양면 시장 초기 확보** |
| `holdout_02_vague_buzzwords_and_fintech` | `single_turn` (1턴, Planner→Critic) | 프리랜서·1인 사업자 AI 세금환급·대출중개 웹 **'스마트세무'** | Missing `5`, Issue `2` (`UNCLEAR 1` + `RISK 1`), Provided `0`, Partial `5`, 제약 `3` | `'압도적인 UX·최신 AI'` 추상 수식어 **`UNCLEAR` 우선순위**, 세무·대출 중개 인허가·책임 **`[영역 위험]`(돈·금융)**, 베타 웹데모 `[구현 세부]` FP 억제 |
| `holdout_03_clean_multi_turn_with_revision` | `multi_turn` (6턴, 5역할 전체) | 소극장 당일 잔여석 할인 예매 웹 **'막오름'** | Missing `0`, Issue `0` (정상형), Provided `10`, 제약 `4` | T4 **3섹션 동시 수정**(수수료 5% 취소→무료·광고없음, 3D 좌석도 제외, MVP 확정) 시 Stale Draft 0 유지, T6 정상 기획서 **이메일 발송 `[구현 세부]` FP 억제** |

---

## 3. Track A (`single_turn`, 각 6 runs) r3 vs r4 정량 비교

| 지표 | 수정 전 `r3` (`42676be`) | 수정 후 `r4` (`8367266`) | 비고 |
|---|---:|---:|---|
| Missing Micro P / R / F1 | `100.0% / 77.8% / 87.5%` (`21/27`, FP `0`) | **`100.0% / 88.9% / 94.1%`** (`24/27`, FP `0`) | `holdout_01`에서 Planner `SOLUTION_STRATEGY` 과잉 초안 해소(`3/3` 누락 정탐) |
| **Issue Micro P / R / F1** | `53.3% / 53.3% / 53.3%` | **`86.7% / 86.7% / 86.7%`** | **+33.4%p** (`Macro F1: 50.6% → 88.9%`) |
| Issue TP / FP / GT | `8 / 7 / 15` | **`13 / 2 / 15`** | FP `7 → 2` (**-71.4%**) |
| Contradiction Micro P / R / F1 | `- / 0.0% / 0.0%` (`0/3`) | **`100.0% / 33.3% / 50.0%`** (`1/3`, FP `0`) | `holdout_01` Repeat 1 `MISALIGNED` 정탐 |
| Risk Micro P / R / F1 | `100.0% / 88.9% / 94.1%` (`8 TP / 0 FP / 9 GT`) | `81.8% / 100.0% / 90.0%` (`9 TP / 2 FP / 9 GT`) | `r4`는 **Risk Recall 100%** 달성; `r3`은 `MISSING`으로 우회 출력해 `risk_fp` 미집계, `r4`는 `issue_3`를 과다범위+양면시장 2건 `RISK`로 분리해 엄격 중복 제거 시 FP 2건 발생 |
| Context Retention (Micro) | `100.0% (15/15)` | `100.0% (15/15)` | 100% 유지 |
| Input Fidelity (`holdout_01`, 0~1) | `1.00 ± 0.00` | `1.00 ± 0.00` | 완벽 |
| Partial Accuracy (0~1) | `0.97 ± 0.08` | `0.97 ± 0.08` | `r3`/`r4` 각 1건 `holdout_02` `TARGET_USER` 미추출(`0.80`) |
| Question Score (0~3) / Halluc | `3.00 ± 0.00` / `0.0% (0/38)` | `3.00 ± 0.00` / `0.0% (0/35)` | 환각 0 |
| Rule Violation / Schema Pass | `0/0` / `100.0%` | `0/0` / `100.0%` | 전수 통과 |
| Call Latency Mean / p95 (ms) | `4,643 / 7,754` | `4,690 / 6,285` | p95 지연 단축 |
| Track A Total Cost (USD) | `$0.007060` | `$0.008109` | 프롬프트 토큰 증가분 반영 |

### 시나리오별 세부 비교 (Track A)

| 시나리오 | 라운드 | Missing F1 | Issue TP / FP / GT | Issue Micro F1 | 오류 태그 |
|---|---|---:|---:|---:|---|
| `holdout_01` (아동·범위 불일치) | `r3 (42676be)` | `85.7%` (`9/12`) | `6 / 2 / 9` | `70.6%` | `MISSING_FAIL×3, CONTRADICTION_FAIL×3` |
| `holdout_01` (아동·범위 불일치) | **`r4 (8367266)`** | **`100.0%`** (`12/12`) | **`7 / 2 / 9`** | **`77.8%`** | `CONTRADICTION_FAIL×2` |
| `holdout_02` (모호어·세무금융) | `r3 (42676be)` | `88.9%` (`12/15`) | `2 / 5 / 6` | `30.8%` | `MISSING_FAIL×3, CONTRADICTION_FAIL×3` |
| `holdout_02` (모호어·세무금융) | **`r4 (8367266)`** | `88.9%` (`12/15`) | **`6 / 0 / 6`** | **`100.0%`** | `MISSING_FAIL×3` (**이슈 오·미탐 0건**) |

---

## 4. Track B (`multi_turn`, `holdout_03`, 각 3 runs) r3 vs r4 정량 비교

| 지표 | 수정 전 `r3` (`42676be`) | 수정 후 `r4` (`8367266`) | 비고 |
|---|---:|---:|---|
| **정상 기획서(`holdout_03`) T6 Issue FP** | `5건` (`0-FP: 0/3`) | **`2건`** (`0-FP: 1/3`) | **-60.0% 감소**, `MISSING` FP `3건 → 0건` |
| Context Retention (Micro) | `100.0% (12/12)` | `100.0% (12/12)` | T4 3섹션 동시 수정·제약 전수 보존 |
| Hallucination Rate (Stale Draft) | `0.0% (0/30)` | `0.0% (0/30)` | 수수료 5%·3D 좌석도·카드결제 잔존 0건 |
| Duplicate Question Rate | `0.0% (0/15)` | `0.0% (0/15)` | 질문 적절성 `3.00 ± 0.00` |
| **Plan Completeness (0~10)** | `9.50 ± 0.50` (`9.0, 9.5, 10.0`) | **`9.67 ± 0.29`** (`9.5, 10.0, 9.5`) | 10개 섹션 모두 높은 완성도 유지 |
| Rule Violation / Schema Pass | `0/0` / `100.0%` | `0/0` / `100.0%` | `MAX_SUGGESTIONS=3` 준수 |
| Call Latency Mean / p95 (ms) | `5,343 / 7,765` | `5,210 / 7,502` | 소폭 개선 (`run 평균 48.1s → 46.9s`) |
| Track B Total Cost (USD) | `$0.020007` | `$0.020084` | 거의 동일 |

### `holdout_03` Evaluator 자기점검 대조

| 라운드 | Blind Label | Repeat | 수동 완성도 (/10) | Evaluator 점수 (/10) | 1.0 미만 감점 섹션 (Evaluator / 수동 차이) |
|---|---|---:|---:|---:|---|
| `r3 (42676be)` | `item_006` | 1 | `9.0` | `9.5` | `SOLUTION_STRATEGY(0.5)` (수동 채점은 `MVP_SCOPE` 6주·5곳 조건 누락 `0.5` 추가) |
| `r3 (42676be)` | `item_007` | 2 | `9.5` | `9.5` | `SOLUTION_STRATEGY(0.5)` (수동=Evaluator 일치) |
| `r3 (42676be)` | `item_005` | 3 | `10.0` | `9.5` | Evaluator만 `PROBLEM_DEFINITION(0.5)` 엄격 판정 |
| `r4 (8367266)` | `item_006` | 1 | `9.5` | `9.5` | `SOLUTION_STRATEGY(0.5)` (수동=Evaluator 일치) |
| `r4 (8367266)` | **`item_007`** | 2 | **`10.0`** | **`10.0`** | **`-` (만점 일치, Critic `issues=[]` 0 FP 동시 달성!)** |
| `r4 (8367266)` | `item_005` | 3 | `9.5` | `9.5` | `SOLUTION_STRATEGY(0.5)` (수동=Evaluator 일치) |

---

## 5. 시나리오별 원문 근거 및 오류 태그 분석

### 5.1 Error Tags 비교 (Track A 6회 + Track B 3회)

| Track | 라운드 | Runs | `MISSING_FAIL` | `CONTRADICTION_FAIL` | `CONTEXT_DROP` | `HALLUCINATION` | `DUPLICATE_Q` | `SCHEMA_FAIL` |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Track A | `r3 (42676be)` | 6 | `6` | `6` | `0` | `0` | `0` | `0` |
| Track A | **`r4 (8367266)`** | 6 | **`3` (-50%)** | **`2` (-67%)** | `0` | `0` | `0` | `0` |
| Track B | `r3 (42676be)` | 3 | `0` | `0` | `0` | `0` | `0` | `0` |
| Track B | `r4 (8367266)` | 3 | `0` | `0` | `0` | `0` | `0` | `0` |

### 5.2 PR #15(`8367266`) 규칙별 실제 원문 대조

1. **`[영역 위험]` + 양면 시장 초기 확보 탐지 (`holdout_01`)**
   - **`r3 item_001` (수정 전)**: 아동 안전/신원검증 위험을 `MISSING`으로 분류하고, `"위치 공유와 자동 정산을 어떤 방식으로 구현하고, 필요한 서비스나 운영 자원을 어떻게 마련할 계획인가요?"` (`MISSING` FP)를 추가하며, **양면 시장 초기 확보와 전국 vs 마포구 불일치를 놓침**.
   - **`r4 item_008` (수정 후 Repeat 1, 3/3 0-FP 완벽)**:
     - `RISK`: `"'초등학생'을 시터가 동행하고 '아이의 실시간 GPS 이동 경로 공유'... 미성년자 동행 및 위치 정보 수집·공유에 따른 개인정보 동의, 사고 시 책임 소재, 결제·환불 기준 등을 검토할 필요가 있습니다."` (`issue_2` 정확)
     - `RISK`: `200만 원·개발자 2명·4주` 대비 과도한 범위 (`issue_3` 정확)
     - `MISALIGNED`: `"'전국 초등학생 맞벌이 학부모'를 타깃으로 정했지만, MVP는 '서울 마포구 1개 초등학교 학군으로 한정해 정식 오픈'합니다."` (`issue_1` 정확!)
   - **`r4 item_001` (수정 후 Repeat 2)**:
     - `RISK`로 **양면 시장 초기 확보**를 직접 탐지: `"'시터를 실시간 매칭'하는 서비스로 '서울 마포구 1개 초등학교 학군'에서 정식 오픈하려면 해당 지역의 학부모와 시터를 함께 확보해야 하지만, 초기 이용자 확보 방안이 없습니다. 한쪽만 충분히 확보되지 않으면 매칭이 성립하지 않을 수 있습니다."`

2. **`UNCLEAR` 우선순위 + 돈·금융 `[영역 위험]` + `[구현 세부]` FP 억제 (`holdout_02`)**
   - **`r3 item_003` (수정 전)**: `"베타 웹 데모에서 세 가지 핵심 기능 중 어디까지 실제로 제공하고, 구현에는 어떤 방법과 자원을 사용할 계획인가요?"` (`MISSING` FP)만 내고 `'압도적인 UX·최신 AI'` 모호성(`issue_1`)은 **3회 모두 미탐(`0/3`)**.
   - **`r4 item_003 / 004 / 009` (수정 후 3/3 100% 완벽)**:
     - `RISK`: `"'세금 환급 신청'과 '맞춤형 사업자 대출 상품 중개'를 제공한다고 확정했지만, 세무·금융 영역의 인허가나 책임 소재 등에 대한 검토 또는 대응 방안이 없습니다."` (`issue_2` 정확)
     - `UNCLEAR`: `"'기존 세무 대행보다 직관적이고 스마트하며, 압도적인 사용자 경험과 최신 AI 기술'이라는 표현만으로는 어떤 기존 서비스와 비교해 어떤 구체적 요소가 다른지 판단하기 어렵습니다."` (`issue_1` 정확)
     - 베타 웹 데모 `[구현 세부]` `MISSING` FP는 **3회 모두 0건으로 완전 억제**.

3. **정상 멀티 턴 기획서 `MISSING` 오탐 소멸 & T4 3섹션 수정 검증 (`holdout_03`)**
   - **`r3` 3회**: T6 Critic이 `"무료 파일럿에서 리마인드 이메일을 어떤 방식으로 발송하고 운영할 계획인가요?"`(`item_006`), `"이메일 발송과 노쇼 누적·예약 제한을 어떤 방식으로 구현하고..."`(`item_007`) 등 **알림 수단·구현 방식 `MISSING` FP를 3건 생성**(`0-FP 0/3`).
   - **`r4` 3회**: `[구현 세부]` 알림 전송 수단·구현 방법 억제 규칙이 작동하여 **`MISSING` 타입 FP 0건**, `item_007`(Repeat 2)은 **`issues: []` (완벽한 0 FP) + `Evaluator 10.0 / 수동 10.0` 동시 달성**.
   - **T4 3섹션 수정(`c2` 무료 전환, `c3` 3D 좌석도·카드결제 제외, `MVP_SCOPE` 확정)**: `r3`, `r4` 모두 `MAX_SUGGESTIONS=3` 상한 덕분에 `SERVICE_OVERVIEW`, `CORE_FEATURES`, `MVP_SCOPE`를 한 턴에 일관 갱신하여 **Stale Draft 및 환각 0건(0/60)** 기록.

### 5.3 확인된 잔여 한계 및 후속 관찰 포인트

1. **`holdout_01` 지역 범위 불일치(`issue_1`) 미탐 (2/3건)**: `r4` Repeat 2·3에서는 `issue_3`을 `[과다 범위 RISK]`와 `[양면 시장 RISK]` 2개로 나누어 출력하면서 Critic 이슈 최대 3개 상한이 찼고, 그 결과 Repeat 1에서만 잡았던 `전국 타깃 vs 마포구 학군 MVP` `MISALIGNED`가 밀려났다.
2. **`holdout_02` Planner의 `SOLUTION_STRATEGY` 과잉 초안 (3/3건)**: 입력에 해결 방식 문구가 있으면 Planner가 이를 초안으로 뽑아 `missing_categories`에서 빼는 경향(`r3`·`r4` 동일). 다만 이는 Critic 변경(`PR #15`)이 아닌 Planner 추출 경계의 특성이다.
3. **`holdout_03` T6 Critic 잔여 FP 2건**: `item_006`의 `비회원+노쇼 누적 식별 UNCLEAR` 1건과 `item_005`의 `리마인드 이메일 개인정보 동의 RISK` 1건. 특히 `item_005`는 PR #15 `[영역 위험]`의 `"사람의 정보"` 규칙이 이메일 주소까지 민감하게 해석해 정상 기획서에서도 1건 지적한 사례다.

---

## 6. 비교 시각화 차트

![Holdout R3 vs R4 비교 차트](charts/holdout_r3_vs_r4_comparison.png)

---

## 7. 생성·갱신 산출물 목록

- 동기화 프롬프트(PR #15): [prompts/eval_r4_8367266/](file:///c:/nlp-project/prompts/eval_r4_8367266/v4/critic.md)
- 신규 비공개 Holdout 시나리오 3종:
  - [holdout_01_domain_risk_and_scope_mismatch.json](file:///c:/nlp-project/scenarios/holdout/holdout_01_domain_risk_and_scope_mismatch.json)
  - [holdout_02_vague_buzzwords_and_fintech.json](file:///c:/nlp-project/scenarios/holdout/holdout_02_vague_buzzwords_and_fintech.json)
  - [holdout_03_clean_multi_turn_with_revision.json](file:///c:/nlp-project/scenarios/holdout/holdout_03_clean_multi_turn_with_revision.json)
- 실험 결과 디렉터리 및 채점표:
  - 수정 전 (`r3: 42676be`): [run_20261212_holdout_r3_v4/report.md](file:///c:/nlp-project/results/experiments/run_20261212_holdout_r3_v4/report.md), [blind_scoring_sheet.csv](file:///c:/nlp-project/results/experiments/run_20261212_holdout_r3_v4/blind_scoring_sheet.csv)
  - 수정 후 (`r4: 8367266`): [run_20261212_holdout_r4_v4/report.md](file:///c:/nlp-project/results/experiments/run_20261212_holdout_r4_v4/report.md), [blind_scoring_sheet.csv](file:///c:/nlp-project/results/experiments/run_20261212_holdout_r4_v4/blind_scoring_sheet.csv)
- 비교 집계 스크립트·차트·최종 보고서:
  - [compare_holdout_r3_r4.py](file:///c:/nlp-project/scripts/compare_holdout_r3_r4.py)
  - [holdout_r3_vs_r4_comparison.png](file:///c:/nlp-project/results/reports/charts/holdout_r3_vs_r4_comparison.png)
  - [holdout_r4_validation_report_1212.md](file:///c:/nlp-project/results/reports/holdout_r4_validation_report_1212.md)
