# 🧪 개발용(dev) 테스트 시나리오 3종

12/5 모델 선정(`gpt-6.1-terra` vs `gpt-5.4-mini`, 시나리오당 3회 반복) 및 프롬프트 튜닝 단계에서 사용하는 개발용 시나리오입니다.

| ID | 파일명 | 트랙 | 호출 역할 (`execution`) | 검증 핵심 | 심어둔 정답지(함정) 요약 |
|---|---|---|---|---|---|
| `dev_01` | `dev_01_missing_info.json` | 단일 턴 | `Planner` | **누락 탐지 · 왜곡 방지** | 부분 언급 2개(`SERVICE_OVERVIEW`, `TARGET_USER`) 외 **8개 섹션 누락** / GPS·벌금 결제·수익모델 임의 생성 금지 |
| `dev_02` | `dev_02_contradiction.json` | 단일 턴 | `Planner` →(자동확정)→ `Critic` | **은근한 모순·리스크 탐지** | ① 완전 익명·비회원↔6개월 건강 추적·보호자 알림 논리 모순 ② 완전 무료↔AI+전담 영양사 검수 비용 모순 ③ 2명·2주 네이티브 앱+어드민 과도한 범위 & 시니어 사진 업로드 UX 장벽 |
| `dev_03` | `dev_03_multi_turn_context.json` | 다중 턴 (5턴) | `Planner` → `Interviewer` → `Critic` (+`Writer`) | **문맥 유지 · 수정 반영 · 누락 짚기** | ① 웹 전용 ② 무가입 학교 이메일 인증 ③ 거래 수수료 무료 ④ 예약금 제외(Turn 1 고려→Turn 4 수정) ⑤ 4주 1개 기숙사 파일럿 유지 + `FEASIBILITY` 누락·`RISKS_AND_CONSIDERATIONS` 대응 방안 누락 탐지 |
