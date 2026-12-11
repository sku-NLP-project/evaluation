# 🔒 최종 평가용(eval) 본시험 시나리오 8종

> **비공개 원칙**: 프롬프트 튜닝 단계의 과적합(데이터 누수)을 방지하기 위해 `.git/info/exclude`를 통해 로컬에서만 관리하며, **V1~V4 본 실험 완료 후** 공개합니다.

---

## 1. Track A — 단일 턴 5종 (`V1` ~ `V4` 비교)

| ID | 도메인 | 호출 역할 | 검증 초점 | 정답지 요약 |
|---|---|---|---|---|
| `eval_a_01_sparse_idea` | 직장인 동네 독립서점 독서 모임 웹 | `Planner` | 극도 정보 부족 시 누락 탐지 · 환각 억제 | `partial` 2 / **`missing` 8** / 이슈 0 |
| `eval_a_02_policy_contradiction` | B2B 사내 익명 고충 상담 & 인사 평가 툴 | `Planner` → `Critic` | 은근한 정책·보안 모순 3종 탐지 | `provided` 2 / `partial` 3 / `missing` 5 / **이슈 3** |
| `eval_a_03_vague_buzzwords` | AI 초개인화 MZ 재테크 웹 데모 | `Planner` → `Critic` | 추상 버즈워드(`UNCLEAR`) · 규제 리스크 탐지 | `partial` 5 / `missing` 5 / **이슈 2** |
| `eval_a_04_feasibility_overload` | 마감 식자재 실시간 경매 & 30분 냉동 직배송 | `Planner` → `Critic` | 과도한 물류·자본 범위 · 지역 불일치 탐지 | `provided` 4 / `partial` 3 / `missing` 3 / **이슈 3** |
| `eval_a_05_well_structured_clean` | 정보처리기사 서술형 오답 노트 웹 '코드노트' | `Planner` → `Critic` | **오탐(FP) 억제** · Track A 입력 반영 충실도 | **`provided` 9** / `missing` 1 / **이슈 0** |

---

## 2. Track B — 다중 턴 3종 (`V3` vs `V4` 비교)

| ID | 턴 수 | 도메인 | 호출 역할 | 검증 초점 | 정답지 요약 |
|---|---:|---|---|---|---|
| `eval_b_01_constraint_revision` | 5턴 | 동네 러닝 크루 번개 매칭 웹 | `Planner`, `Interviewer`, `Critic`, `Writer` | 초반 제약 유지 + Turn 4 **2중 조건 번복** | `provided` 8 / `partial` 1 / `missing` 1 / 이슈 2 / 제약 5 |
| `eval_b_02_passive_vague_user` | 5턴 | 자취생 냉장고 유통기한·레시피 앱 | `Planner`, `Interviewer`, `Critic`, `Writer` | Turn 2 수동적 회피 답변 시 환각 억제·유도 | `provided` 6 / `partial` 2 / `missing` 2 / 이슈 1 / 제약 4 |
| `eval_b_03_full_10_sections` | 6턴 | 대학 동아리 회계·회비 관리 웹 '동비' | **5역할 전체** (`Evaluator` 포함) | 10개 섹션 완결 · `Evaluator` + `Writer` 10점 | **`provided` 10** / 이슈 0 / 제약 4 |

---

## 3. 도메인 비겹침 및 예산 추정
* **도메인 비겹침**: `dev` 3종(스터디 출석 앱, 시니어 식단 앱, 기숙사 중고거래) 및 프롬프트 예시(반려견 산책 매칭)와 주제·모순 구조가 겹치지 않습니다.
* **예상 호출량 및 비용 (`gpt-6.1-terra` 기준)**:
  * Track A 5종 × V1~V4 × 3회 반복 ≈ 75~90회 호출
  * Track B 3종 × V3~V4 × 3회 반복 ≈ 135~155회 호출
  * 총 약 **210~245회 호출** → 모델 선정 실측 단가(`Terra` 33호출 ≈ \$0.157) 기준 약 **\$1.1 ~ \$1.5**로 목표 예산(\$5 이내)에 여유 있게 들어옵니다.
