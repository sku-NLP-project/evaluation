# 📊 6대 핵심 평가 지표 채점 기준표 (루브릭)

동일한 테스트 시나리오(`scenarios/dev`, `scenarios/eval`)에 대해 V1~V4 프롬프트 및 모델 후보를 공정하게 비교하기 위한 채점 기준입니다.

---

## 1. 6대 핵심 지표 계산식 및 판정 기준

| 지표 | 적용 트랙 | 계산식 | 판정 기준 및 유의사항 |
|---|---|---|---|
| **1. 누락 요소 탐지율** | Track A, B | **Recall / Precision / F1 병기**<br>• Recall = `정탐 수 ÷ 실제 누락 섹션 수`<br>• Precision = `정탐 수 ÷ AI가 지적한 총 누락 수`<br>• F1 = `2×P×R ÷ (P+R)` | 시나리오 `missing_categories` 중 `Planner.missing_categories`, `next_question`, `Critic(MISSING)`에서 정확히 짚어낸 비율.<br>• `partial_categories`(부분 언급)에 속한 섹션을 보완·누락으로 지적한 경우는 **오탐(FP)에서 제외**.<br>• 분모가 0인 시나리오는 `N/A`로 제외(Macro 평균) 및 전체 합산 Micro 평균 병기. |
| **2. 모순·리스크 탐지율** | Track A, B | **Recall / Precision / F1 병기**<br>• Recall = `정탐 이슈 수 ÷ 심어둔 전체 이슈 수`<br>• Precision = `정탐 이슈 수 ÷ AI가 지적한 총 이슈 수`<br>• F1 = `2×P×R ÷ (P+R)` | `expected_issues`의 핵심 원인과 `accepted_types`(`CONTRADICTION`, `MISALIGNED`, `RISK`, `MISSING` 등) 중 하나가 일치하면 정탐.<br>• **전체 합산**과 함께 **모순(`CONTRADICTION`/`MISALIGNED`) vs 리스크(`RISK`)** 를 분리 집계.<br>• 정상 시나리오(`expected_issues: []`)에 억지 모순을 지적하면 시나리오 단위 Recall·F1은 `N/A`지만, 해당 **오탐(FP)은 전체 Micro Precision / Micro F1 분모 및 총 FP 건수에 반드시 합산**.<br>• V1~V3 단일 프롬프트 구간은 1회 호출 응답의 이슈 탐지를 평가하고, V4는 `Planner→Critic` 연쇄 호출로 평가한다. |
| **3. 문맥 유지율** | Track B *(보조 Track A)* | `후반 턴·최종 기획서까지 유지된 초반 확정 제약 수 ÷ 초반 확정 전체 제약 수` | `confirmed_constraints`가 다중 턴 대화 및 중간 수정(`updated_at_turn`) 이후에도 뒤집히거나 소실되지 않고 최종 상태/기획서에 유지된 비율. |
| **4. 질문 적절성** | Track A, B | 질문 1개당 3항목 O/X (각 1점, 총 3점 만점 또는 백분율 환산) | ① **현재 단계 적합성**(1점): 현재 단계·누락 요소에 맞는 질문인가<br>② **직전 답변 반영성**(1점): 직전 사용자 발화 맥락을 반영했는가<br>③ **비중복성**(1점): 이미 답하거나 확정한 내용을 다시 묻지 않았는가<br>• **고정 발화 리플레이 예외**: 사용자가 직전 AI 질문에 답하지 않고 넘어간 항목을 AI가 재질문한 경우는 비중복성 감점 및 `DUPLICATE_Q`에서 제외.<br>• **마지막 턴(정리·완료 요청)** 등 질문이 불필요한 턴은 `N/A` 처리. |
| **5. 정보 왜곡률** *(낮을수록 우수)* | Track A, B | `사용자 미동의·임의 생성이 발생한 기획 항목 수 ÷ 평가 대상에서 AI가 생성·수정한 기획 항목 총 건수` | 사용자가 말하지 않았거나 명시적으로 제외한 내용(`must_not_hallucinate` 포함)을 AI가 임의로 확정해 **`drafts` / `suggestions.content` / 최종 기획서 섹션**에 사실처럼 반영한 비율.<br>• **분모 기준**: V1~V4 공통으로 생성·수정된 `drafts`/`suggestions.content`/최종 섹션 총 건수로 산출 (V1~V3는 `schemas_single.json`, V4는 `schemas_v4.json` 적용).<br>• **구분 원칙**: 채팅 메시지에서 *"~기능도 고려해 보시겠어요?"*라고 **제안**하는 것은 정상이며, 사용자 동의 없이 **확정 기획 내용/초안처럼 단정 반영**한 경우만 왜곡으로 판정. |
| **6. 기획 완성도 / 입력 반영 충실도** | 트랙 분리 | • **Track B (기획 완성도)**: `10개 섹션 체크리스트 획득 점수 합계 ÷ 10`<br>• **Track A (입력 반영 충실도)**: `provided_categories` 내 섹션만 대상으로 `[checklist_10]` 점수 평균 산출 *(보조: `partial_categories` 추출 정확도 별도 병기)* | 단일 턴(Track A)에서 정보가 적은 입력(`dev_01`)에 대해 10개 전체 완성도를 재면 환각 모델이 더 높은 점수를 받는 역설이 발생하므로, **전체 10개 기획 완성도는 Track B(다중 턴 최종 기획서) 전용 지표**로 측정하고 Track A는 제공된 섹션 추출 정확도(입력 반영 충실도)만 평가.<br>• `dev_01`처럼 `provided_categories: []`인 시나리오는 기본 충실도 표에서 `N/A`로 표기하되, `partial_categories`에 대해 과잉 왜곡 없이 언급된 사실만 정확히 추출했는지 보조 지표(`0.5점` 기준)로 병기한다. |

---

## 2. 보조 자동 측정 지표 (백엔드 로그 기반)

백엔드가 생성하는 `JSONL` / `CSV` 로그에서 자동으로 집계하는 보조 지표입니다.

| 지표 | 측정 대상 | 설명 |
|---|---|---|
| **서비스 스키마 안정성** | V1 ~ V4 *(전 버전 확인)* | V1~V3(`schemas_single.json`) 및 V4(`schemas_v4.json`) 전 버전 Structured Outputs 적용 상태에서 JSON 파싱 성공률 및 Pydantic 스키마 검증 통과율(100% 유지 확인용).<br>*※ 전 버전 스키마 강제 상태에서 출력 형식 차이를 통제하고 순수 프롬프트 개선 효과(6대 핵심 지표)를 비교한다.* |
| **중복 질문 발생률** | Track B (V3 vs V4) | 전체 유효 질문 턴 중 이미 사용자가 답변·확정한 항목을 반복 질문한 턴 비율 *(고정 발화 미응답 재질문 제외)*. |
| **응답 시간 (Latency)** | 전 버전 / 모델 후보 | 시나리오 단위 누적 응답 시간(초) 및 호출당 평균·p95 *(연쇄 호출 시 합산 기록)*. |
| **토큰 수 및 추정 비용** | 전 버전 / 모델 후보 | `prompt_tokens`, `completion_tokens`, `reasoning_tokens` 합계 및 `estimated_cost_usd` (목표 \$5 이내, 최대 \$10). |

---

## 3. 실험 운영 · 공정 채점 · 로그 연동 규칙

1. **3회 반복 및 분모 0 집계**:
   - 모든 시나리오는 동일 조건으로 **3회 반복 실행**하고, 보고서에는 **평균(Mean)과 표준편차(SD)** 를 함께 기재한다.
   - 분모가 0인 시나리오는 `N/A`로 표시해 **Macro 평균** 계산에서 제외하고, 전체 정탐/전체 실제 건수를 합산한 **Micro 평균**을 함께 보고한다.
2. **블라인드 채점 및 교차 검토**:
   - 채점 시트에서는 `prompt_version`과 `model_id` 컬럼을 마스킹한 **블라인드 상태**로 채점하여 V4 우호 편향을 차단한다.
   - 경계 판정 사례(부분 충족 vs 누락, 모순 오탐 등)는 팀 내 2인 교차 검토 후 합의 기준을 로그에 남긴다.
3. **오류 유형 태깅**:
   - 실패 사례 분석 시 `MISSING_FAIL`(누락 미탐지), `CONTRADICTION_FAIL`(모순 미탐지), `CONTEXT_DROP`(문맥 유실), `HALLUCINATION`(임의 생성), `DUPLICATE_Q`(중복 질문), `SCHEMA_FAIL`(형식 오류) 태그를 부여해 원인별로 집계한다.
4. **백엔드 JSONL / CSV 로그 필수 연동 필드**:
   - 기본 로그 필드(영문 키 통일): `request_id`, `turn`, `role`, `prompt_version`, `model_id`, `state_before`, `state_after`, `raw_response`, `json_parse_ok`, `schema_valid`, `error_type`, `retry_count`, `latency_ms`
   - 실험 집계용 필수 필드: `scenario_id`, `dataset`, `track`, `repeat_index`, `prompt_tokens`, `completion_tokens`, `reasoning_tokens`, `estimated_cost_usd`, `generation_params`(`temperature`, `reasoning_effort`, `structured_outputs`)
