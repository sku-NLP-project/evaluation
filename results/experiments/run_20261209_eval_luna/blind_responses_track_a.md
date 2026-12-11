# 🔒 블라인드 채점 응답 모음 — Track A (단일 턴)

## item_003 — `eval_a_01_sparse_idea` (Repeat 3)

### Turn 1 · Single
```json
{
  "project_title": "직장인 동네 독립서점 독서 모임 매칭 웹 서비스",
  "message": "말씀해 주신 내용을 바탕으로 현재 확인된 서비스 아이디어를 정리했습니다. 구체적인 문제와 운영 방식은 아직 확인이 필요합니다.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "직장인을 위해 동네 독립서점의 독서 모임을 연결하는 웹 서비스입니다."
    },
    {
      "category": "TARGET_USER",
      "content": "주요 타깃 사용자는 직장인입니다."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "웹 서비스를 통해 직장인과 동네 독립서점의 독서 모임을 매칭합니다."
    }
  ],
  "missing_categories": [
    "PROBLEM_DEFINITION",
    "USER_NEEDS",
    "DIFFERENTIATION",
    "CORE_FEATURES",
    "MVP_SCOPE",
    "FEASIBILITY",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "직장인들이 동네 독립서점의 독서 모임에 참여하거나 적합한 모임을 찾을 때 어떤 어려움을 겪는다고 보시나요?"
}
```

## item_004 — `eval_a_03_vague_buzzwords` (Repeat 1)

### Turn 1 · Single
```json
{
  "project_title": "AI 초개인화 재테크 서비스",
  "message": "서비스 방향과 초기 범위는 제시됐지만, 타깃 사용자와 해결하려는 구체적인 문제, AI 추천의 근거가 아직 불분명합니다. 특히 금융 정보 처리와 투자 추천에 따른 규제·신뢰 문제를 검토해야 합니다.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "MZ세대가 돈을 모으고 자산을 키우도록 돕는 AI 초개인화 올인원 재테크 서비스입니다."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "AI가 개인에게 맞는 투자 포트폴리오를 추천하고 소비 습관 개선을 돕는 방향입니다."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 금융 앱보다 직관적이고 똑똑한 사용자 경험과 최신 AI 기술을 차별점으로 제시하고 있습니다."
    },
    {
      "category": "CORE_FEATURES",
      "content": "현재 언급된 핵심 기능은 AI 투자 포트폴리오 추천과 소비 습관 개선 지원입니다."
    },
    {
      "category": "MVP_SCOPE",
      "content": "주식 직접 매매 기능은 제외하고, 웹 기반 데모로 시작할 계획입니다."
    }
  ],
  "missing_categories": [
    "PROBLEM_DEFINITION",
    "TARGET_USER",
    "USER_NEEDS",
    "FEASIBILITY",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [
    {
      "type": "UNCLEAR",
      "categories": [
        "TARGET_USER"
      ],
      "description": "‘MZ세대’만으로는 연령대, 소득·자산 수준, 재테크 경험 등 주요 타깃의 범위와 우선순위를 파악하기 어렵습니다.",
      "question": "가장 먼저 돕고 싶은 사용자는 어떤 특성을 가진 사람인가요?"
    },
    {
      "type": "UNCLEAR",
      "categories": [
        "PROBLEM_DEFINITION",
        "USER_NEEDS"
      ],
      "description": "사용자가 돈을 잘 모으지 못하는 구체적인 이유와 현재 겪는 불편이 제시되지 않아, 서비스가 해결할 문제와 사용자 니즈를 판단하기 어렵습니다.",
      "question": "타깃 사용자가 돈을 모으는 과정에서 가장 자주 겪는 어려움은 무엇인가요?"
    },
    {
      "type": "UNCLEAR",
      "categories": [
        "DIFFERENTIATION"
      ],
      "description": "‘압도적인 사용자 경험’과 ‘최신 AI 기술’은 차별점을 설명하는 표현이지만, 기존 금융 앱과 비교해 사용자가 실제로 체감할 구체적인 차이는 아직 제시되지 않았습니다.",
      "question": "기존 금융 앱을 써도 해결되지 않는 불편 중 무엇을 다르게 해결할 계획인가요?"
    },
    {
      "type": "RISK",
      "categories": [
        "FEASIBILITY",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "AI 투자 포트폴리오 추천은 투자자문 관련 규제 적용 여부, 추천의 적합성, 손실 발생 시 책임과 설명 가능성을 검토해야 할 수 있습니다. 소비·자산 데이터를 다룬다면 개인정보 보호와 데이터 보안도 고려해야 합니다.",
      "question": "투자 추천의 규제·책임 문제와 사용자 금융 데이터 보호를 어떻게 검토할 계획인가요?"
    }
  ],
  "next_stage": "TARGET_USER",
  "next_question": "가장 먼저 돕고 싶은 사용자는 어떤 특성을 가진 사람인가요?"
}
```

## item_006 — `eval_a_05_well_structured_clean` (Repeat 3)

### Turn 1 · Single
```json
{
  "project_title": "코드노트",
  "message": "서비스의 핵심 사용자와 해결 방식, MVP 범위 및 개발·운영 제약이 구체적으로 제시되었습니다. 자동 채점의 정확성과 기출문항 사용 권한을 확인하면 계획을 더 구체화할 수 있습니다.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "정보처리기사 실기 시험을 준비하는 비전공 대학생과 취준생을 위한 서술형 오답 노트 웹 서비스입니다."
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "비전공 수험생은 기출 서술형 문제를 풀 때 채점 기준의 핵심 키워드를 놓쳐 감점될 수 있습니다. 기존 자격증 앱은 객관식 채점에 그치고, PDF 기출문제집은 답안의 키워드 누락을 자동으로 대조하기 어렵습니다."
    },
    {
      "category": "TARGET_USER",
      "content": "정보처리기사 실기 시험을 준비하는 비전공 대학생과 취준생입니다."
    },
    {
      "category": "USER_NEEDS",
      "content": "모범 답안과 자신의 답안에서 핵심 개념이 어떻게 다른지 즉시 확인하고, 취약한 개념만 주기적으로 복습하고 싶어 합니다."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "사용자가 입력한 서술형 답안을 기출문제의 채점 키워드 목록과 대조해 누락 개념을 하이라이트하고, 오답 개념을 3일·7일 간격으로 다시 출제합니다."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 객관식 자격증 앱이나 기출 PDF와 달리 서술형 답안의 키워드 누락을 비교하고, 오답 개념을 간격을 두고 반복 복습하도록 합니다."
    },
    {
      "category": "CORE_FEATURES",
      "content": "기출 서술형 답안 입력, 채점 키워드 누락 하이라이트, 오답 개념의 3일·7일 후 재출제를 제공합니다. 답안 작성 편의 기능도 고려하고 있습니다."
    },
    {
      "category": "MVP_SCOPE",
      "content": "웹 기반 기출 50문항 풀이, 키워드 비교, 오답 재출제를 포함합니다. 커뮤니티 게시판과 모바일 앱은 MVP에서 제외합니다."
    },
    {
      "category": "FEASIBILITY",
      "content": "개발자 2명이 React와 FastAPI로 5주 안에 출시할 계획입니다. 무료 웹 호스팅과 월 3만 원 이내의 LLM API 비용으로 운영하고, 기출 문항 검수에 주 4시간을 투입할 제약이 있습니다."
    },
    {
      "category": "RISKS_AND_CONSIDERATIONS",
      "content": "제시된 운영 제약은 무료 웹 호스팅, 월 3만 원 이내의 LLM API 비용, 기출 문항 검수 주 4시간입니다. 자동 키워드 비교의 정확성이나 기출문항 사용 권한에 대한 대응 방안은 아직 제시되지 않았습니다."
    }
  ],
  "missing_categories": [],
  "issues": [
    {
      "type": "MISSING",
      "categories": [
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "LLM을 활용한 답안 비교에서 동의어·표현 차이를 어떻게 처리하고 오탐이나 누락을 검증할지, 기출문항 사용 권한을 어떻게 확보할지에 대한 방안이 없습니다.",
      "question": "답안의 표현 차이로 인한 오탐·누락을 어떻게 검증하고, 기출문항 사용 권한은 어떻게 확보할 계획인가요?"
    }
  ],
  "next_stage": "RISKS_AND_CONSIDERATIONS",
  "next_question": "답안의 표현 차이로 인한 오탐·누락을 어떻게 검증하고, 기출문항 사용 권한은 어떻게 확보할 계획인가요?"
}
```

## item_007 — `eval_a_02_policy_contradiction` (Repeat 2)

### Turn 1 · Planner
```json
{
  "project_title": "익명 사내 HR 상담 도구",
  "message": "중견기업 직원의 사내 고충을 익명으로 접수하고 분석하는 웹 기반 HR 상담 도구로 이해했어요. 문제 상황과 사용자 니즈부터 구체화해 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "중견기업 직원을 대상으로 사내 고충을 제보받는 웹 기반 HR 상담 도구. 완전 익명 제보 모드로만 운영하며 발신자 계정이나 IP 등 개인 식별 메타데이터를 저장하지 않음"
    },
    {
      "category": "TARGET_USER",
      "content": "중견기업 직원과 HR 담당자"
    },
    {
      "category": "CORE_FEATURES",
      "content": "같은 팀에서 반복적으로 불만을 제출한 직원에게 HR 담당자의 1:1 대면 코칭 면담을 자동 예약함. 개인별 분기 인사 평가에 제보 태도를 가산·감점 요소로 반영함. 접수된 상담 글을 외부 상용 클라우드 LLM API로 실시간 전송해 감정 분석과 주간 요약 리포트를 자동 생성함"
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에는 익명 제보 접수, LLM 요약 리포트, 인사 평가 연계를 포함하고 급여·근태 시스템 연동은 제외함"
    },
    {
      "category": "FEASIBILITY",
      "content": "사내 보안 규정상 임직원의 상담 텍스트는 외부망으로 전송할 수 없으며 온프레미스 환경임. 동시에 접수된 모든 상담 글은 외부 상용 클라우드 LLM API로 실시간 전송할 예정임. 사내 IT팀 2명이 4주간 1개 부서 파일럿 웹으로 배포할 예정임"
    }
  ],
  "missing_categories": [
    "PROBLEM_DEFINITION",
    "USER_NEEDS",
    "SOLUTION_STRATEGY",
    "DIFFERENTIATION",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "중견기업 직원들이 사내 고충을 제기할 때 현재 어떤 어려움이나 실패 상황을 겪고 있나요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "익명 운영 정책과 개인별 후속 조치·평가 연계가 서로 충돌하고, 상담 텍스트의 외부 전송도 보안 규정과 양립할 수 없습니다. 파일럿 범위와 인력·기간에 비해 구현 부담이 클 가능성도 있습니다.",
  "issues": [
    {
      "type": "CONTRADICTION",
      "categories": [
        "SERVICE_OVERVIEW",
        "CORE_FEATURES"
      ],
      "description": "서비스는 '발신자 계정이나 IP 등 개인 식별 메타데이터를 저장하지 않음'을 전제로 하지만, '같은 팀에서 반복적으로 불만을 제출한 직원'을 식별해 1:1 면담을 자동 예약하고 '개인별 분기 인사 평가'에 반영하려면 제보를 특정 직원과 연결해야 합니다. 두 내용을 그대로 유지하면 개인별 조치와 완전 익명 운영을 함께 구현할 수 없습니다.",
      "question": "완전 익명 운영을 우선할까요, 아니면 제보자를 식별해 개인별 면담과 인사 평가에 연계하는 기능을 우선할까요?"
    },
    {
      "type": "CONTRADICTION",
      "categories": [
        "FEASIBILITY",
        "CORE_FEATURES",
        "MVP_SCOPE"
      ],
      "description": "'사내 보안 규정상 임직원의 상담 텍스트는 외부망으로 전송할 수 없으며 온프레미스 환경'이라고 했지만, '모든 상담 글은 외부 상용 클라우드 LLM API로 실시간 전송'해 요약 리포트를 생성하려 합니다. 규정과 전송 기능은 함께 성립할 수 없습니다.",
      "question": "외부 전송 금지 규정을 지키는 것과 클라우드 LLM API로 상담 글을 분석하는 것 중 어느 쪽을 우선할까요?"
    },
    {
      "type": "RISK",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "'사내 IT팀 2명이 4주간 1개 부서 파일럿 웹으로 배포'하는 조건에서 익명 제보 접수, LLM 요약 리포트, 인사 평가 연계를 모두 구현하려는 범위는 특히 개인별 제보 연결과 평가 연계까지 고려하면 일정 내 구현·검증 부담이 클 수 있습니다.",
      "question": "4주 파일럿에서 세 기능을 모두 구현할까요, 아니면 우선순위를 정해 일부 기능을 제외하거나 다음 단계로 미룰까요?"
    }
  ]
}
```

## item_008 — `eval_a_04_feasibility_overload` (Repeat 1)

### Turn 1 · Planner
```json
{
  "project_title": "식자재 마감 경매·배송 앱",
  "message": "식당과 카페의 마감 직전 남는 식자재를 경매로 판매하고 소비자에게 배송하는 모바일 앱으로 이해했어요. 사용자 니즈와 위험 요소 등을 차례로 구체화해 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "동네 식당과 카페에서 영업 마감 직전에 남는 식자재를 전국 소비자에게 실시간 경매로 저렴하게 판매하는 모바일 앱"
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "식당은 남은 식자재 폐기 비용이 크고, 기존 마감 할인 앱은 소비자가 매장에서 직접 픽업해야 해 번거로우며 판매자가 재고를 매번 수동으로 등록해야 함"
    },
    {
      "category": "TARGET_USER",
      "content": "남는 식자재를 판매하는 동네 식당과 카페, 이를 구매하는 전국 소비자"
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "주방 냉장고에 설치한 AI 카메라로 남은 식자재를 자동 인식해 경매에 올리고, 낙찰 즉시 자체 냉동 탑차 라이더가 문 앞까지 배송"
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 매장 픽업형 마감 할인 앱과 달리 무인 재고 등록과 30분 냉동 직배송을 제공"
    },
    {
      "category": "CORE_FEATURES",
      "content": "실시간 경매, AI 냉장고 재고 인식, 냉동 직배송"
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에 실시간 경매, AI 냉장고 재고 인식, 30분 냉동 직배송을 모두 포함하고 리뷰 게시판은 제외"
    },
    {
      "category": "FEASIBILITY",
      "content": "초기 자본 300만 원, 대학생 개발자 3명, 개발 기간 6주로 수도권 전역 대상 정식 오픈을 계획"
    }
  ],
  "missing_categories": [
    "USER_NEEDS",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "next_stage": "USER_NEEDS",
  "next_question": "식자재를 판매하는 식당·카페와 구매하는 소비자는 각각 이 서비스에서 어떤 점을 가장 원하나요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "MVP 범위와 주어진 자원·기간 사이에 큰 실행 가능성 우려가 있습니다. 또한 확정된 출시 계획에 비해 구체적인 구현 방법이 부족합니다.",
  "issues": [
    {
      "type": "RISK",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "'실시간 경매, AI 냉장고 재고 인식, 30분 냉동 직배송'을 모두 MVP에 포함하고 '수도권 전역 대상 정식 오픈'을 계획했지만, 조건은 '초기 자본 300만 원, 대학생 개발자 3명, 개발 기간 6주'입니다. AI 카메라 설치와 냉동 배송 운영까지 이 범위와 기간 안에 구현·운영하기 어려울 가능성이 큽니다.",
      "question": "정해진 자원과 기간에 맞추기 위해 MVP 범위, 출시 지역, 배송 방식 중 무엇을 우선 조정하고 싶으신가요?"
    },
    {
      "type": "MISSING",
      "categories": [
        "FEASIBILITY"
      ],
      "description": "수도권 전역 정식 오픈을 계획하고 필요한 자원과 기간도 제시했지만, AI 카메라의 구현·설치 방식과 냉동 배송을 실제로 운영할 방법 등 구체적인 구현 방법이 빠져 있습니다.",
      "question": "AI 재고 인식과 냉동 배송을 각각 어떤 방식으로 구현하고 운영할 계획인가요?"
    }
  ]
}
```

## item_009 — `eval_a_03_vague_buzzwords` (Repeat 3)

### Turn 1 · Single
```json
{
  "project_title": "MZ 초개인화 재테크",
  "message": "MZ세대의 자산 형성과 소비 관리를 돕는 AI 기반 올인원 재테크 서비스를 웹 데모로 시작하려는 아이디어로 이해했어요. 기존 금융 앱을 쓰면서 어떤 점이 가장 불편한지부터 구체화해 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "MZ세대가 돈을 잘 모으도록 돕는 AI 초개인화 올인원 재테크 서비스"
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "요즘 MZ세대가 돈을 잘 모으도록 돕고자 함. 기존 금융 앱보다 직관적이고 똑똑한 서비스를 지향함."
    },
    {
      "category": "TARGET_USER",
      "content": "MZ세대"
    },
    {
      "category": "USER_NEEDS",
      "content": "돈을 잘 모으고 자산을 키우며 소비 습관을 개선하고자 함."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "AI가 개인화된 투자 포트폴리오를 추천하고 소비 습관을 개선하도록 돕는 방식"
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 금융 앱보다 직관적인 사용자 경험, 압도적인 사용자 경험, 최신 AI 기술"
    },
    {
      "category": "CORE_FEATURES",
      "content": "AI 기반 투자 포트폴리오 추천, 소비 습관 개선"
    },
    {
      "category": "MVP_SCOPE",
      "content": "주식 직접 매매 기능은 제외하고 우선 웹 기반 데모로 시작할 계획"
    }
  ],
  "missing_categories": [
    "FEASIBILITY",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [
    {
      "type": "UNCLEAR",
      "categories": [
        "PROBLEM_DEFINITION",
        "DIFFERENTIATION",
        "CORE_FEATURES"
      ],
      "description": "'돈을 잘 모으도록', '압도적인 사용자 경험', '최신 AI 기술', '소비 습관을 혁신'이 구체적으로 어떤 문제와 기능을 뜻하는지 불분명합니다.",
      "question": "MZ세대가 돈을 모으거나 소비를 관리할 때 가장 먼저 해결하고 싶은 구체적인 불편은 무엇인가요?"
    },
    {
      "type": "RISK",
      "categories": [
        "SOLUTION_STRATEGY",
        "CORE_FEATURES",
        "MVP_SCOPE"
      ],
      "description": "'AI가 알아서 최적의 투자 포트폴리오를 추천'한다고 했지만, 주식 직접 매매 기능은 제외하고 웹 기반 데모로 시작한다고 했습니다. 추천 기능의 실제 제공 범위와 데모에서 보여 줄 범위가 정해지지 않았습니다.",
      "question": "웹 데모에서는 실제 투자 추천을 제공할 계획인가요, 아니면 추천 결과를 예시로 보여 줄 계획인가요?"
    }
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "MZ세대가 돈을 잘 모으는 데 어려움을 겪는 구체적인 상황은 무엇인가요?"
}
```

## item_010 — `eval_a_01_sparse_idea` (Repeat 3)

### Turn 1 · Single
```json
{
  "project_title": "직장인 동네 서점 독서모임",
  "message": "직장인을 위한 동네 독립서점 독서 모임 매칭 웹 서비스 아이디어로 이해했어요. 문제 상황부터 구체화해 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "직장인을 위한 동네 독립서점 독서 모임 매칭 웹 서비스"
    },
    {
      "category": "TARGET_USER",
      "content": "직장인"
    }
  ],
  "missing_categories": [
    "PROBLEM_DEFINITION",
    "USER_NEEDS",
    "SOLUTION_STRATEGY",
    "DIFFERENTIATION",
    "CORE_FEATURES",
    "MVP_SCOPE",
    "FEASIBILITY",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "직장인들이 동네 독립서점 독서 모임을 찾거나 참여할 때 어떤 불편을 겪고 있나요?"
}
```

## item_011 — `eval_a_04_feasibility_overload` (Repeat 3)

### Turn 1 · Planner
```json
{
  "project_title": "식자재 마감 경매·배송 앱",
  "message": "식당·카페의 마감 전 남은 식자재를 실시간 경매로 판매하고, 자체 냉동 탑차 라이더가 배송하는 모바일 앱으로 이해했어요. 사용자 니즈와 해결 방식의 연결부터 구체화해 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "동네 식당과 카페의 마감 직전 남는 식자재를 전국 소비자에게 실시간 경매로 저렴하게 판매하는 모바일 앱"
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "식당은 남은 재료의 폐기 비용이 크고, 기존 마감 할인 앱은 소비자가 매장에 직접 픽업해야 해 번거로우며 판매자도 매번 재고를 수동 등록해야 함"
    },
    {
      "category": "TARGET_USER",
      "content": "남는 식자재를 판매하는 동네 식당과 카페, 식자재를 구매하는 전국 소비자"
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "주방 냉장고에 설치한 AI 카메라가 남은 식자재를 자동 인식해 경매에 올리고, 낙찰 즉시 자체 냉동 탑차 라이더가 전국 어디든 30분 안에 문 앞까지 배송"
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 매장 픽업형 마감 할인 앱과 비교해 무인 재고 등록과 30분 냉동 직배송이 차별점"
    },
    {
      "category": "CORE_FEATURES",
      "content": "실시간 경매, AI 카메라 기반 남은 식자재 자동 인식 및 등록, 자체 냉동 탑차를 통한 30분 직배송"
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에 실시간 경매, AI 냉장고 재고 인식, 30분 냉동 직배송을 모두 포함하고 리뷰 게시판은 제외"
    },
    {
      "category": "FEASIBILITY",
      "content": "초기 자본 300만 원과 대학생 개발자 3명으로 6주 안에 개발하고, 수도권 전역을 대상으로 정식 오픈할 계획"
    }
  ],
  "missing_categories": [
    "USER_NEEDS",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "next_stage": "USER_NEEDS",
  "next_question": "식당·카페 판매자와 소비자는 각각 이 서비스에서 어떤 점을 가장 얻고 싶어 하나요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "MVP의 핵심 기능과 제시된 자본·인력·일정·배송 범위 사이에 큰 실행 가능성 문제가 있습니다. 또한 사용자 니즈가 확정되지 않아 기능이 해결하려는 우선 과제를 확인하기 어렵습니다.",
  "issues": [
    {
      "type": "RISK",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "'실시간 경매, AI 냉장고 재고 인식, 30분 냉동 직배송을 모두 포함'하는 MVP를 '초기 자본 300만 원과 대학생 개발자 3명으로 6주 안에 개발'하고 '수도권 전역을 대상으로 정식 오픈'한다는 계획은 구현·운영 범위에 비해 자원과 기간이 크게 부족할 가능성이 높습니다. 특히 자체 냉동 탑차 배송과 냉장고 설치형 AI 인식을 함께 제공하려면 앱 개발 외의 장비와 배송 운영도 필요합니다.",
      "question": "6주·300만 원·3명이라는 조건을 유지할지, 아니면 MVP 기능이나 정식 오픈 지역·범위를 줄일지 어느 쪽을 우선하고 싶으신가요?"
    },
    {
      "type": "RISK",
      "categories": [
        "SOLUTION_STRATEGY",
        "CORE_FEATURES",
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "'낙찰 즉시 자체 냉동 탑차 라이더가 전국 어디든 30분 안에 문 앞까지 배송'한다고 했지만, MVP 계획은 '수도권 전역' 정식 오픈입니다. 수도권 전역에서 낙찰 즉시 30분 배송을 보장하는 운영은 자체 냉동 탑차와 라이더의 배치·가동 범위에 따라 성립하기 어려울 수 있으며, 배송 운영을 위한 자원이나 방식도 제시되지 않았습니다.",
      "question": "30분 배송 약속을 유지하려면 서비스 가능 지역과 운영 시간을 어떻게 한정하거나, 배송 목표를 어떻게 조정할 계획인가요?"
    },
    {
      "type": "MISSING",
      "categories": [
        "USER_NEEDS",
        "SOLUTION_STRATEGY",
        "CORE_FEATURES"
      ],
      "description": "사용자 니즈가 비어 있어 식당·카페의 재고 등록 부담과 소비자의 픽업 불편을 각각 어떤 우선순위로 해결해야 하는지 확정되지 않았습니다. 따라서 자동 인식, 경매, 직배송이 각 타깃의 핵심 니즈에 어떻게 대응하는지 확인하기 어렵습니다.",
      "question": "판매자와 소비자가 각각 가장 우선적으로 해결하고 싶은 문제는 무엇인가요?"
    }
  ]
}
```

## item_013 — `eval_a_04_feasibility_overload` (Repeat 2)

### Turn 1 · Single
```json
{
  "project_title": "식자재 실시간 경매 배송 앱",
  "message": "무인 재고 등록과 냉동 직배송을 핵심 차별점으로 삼고, 두 기능을 모두 포함한 MVP를 계획하고 계시네요. 초기 자본·인력·기간과 전국 30분 배송 목표를 함께 고려해 주요 위험과 대응 방안을 정리해 볼 필요가 있어요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "동네 식당과 카페에서 영업 마감 직전에 남는 식자재를 실시간 경매로 전국 소비자에게 저렴하게 판매하는 모바일 앱. 주방 냉장고의 AI 카메라가 식자재를 자동 인식해 경매에 올리고, 낙찰 후 자체 냉동 탑차 라이더가 배송함. 핵심 가치는 남는 식자재의 판매와 소비자의 편리한 구매."
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "식당은 남은 재료의 폐기 비용이 큼. 기존 마감 할인 앱은 소비자가 매장에 직접 픽업해야 해 번거롭고, 판매자가 재고를 매번 수동 등록해야 하는 한계가 있음."
    },
    {
      "category": "TARGET_USER",
      "content": "판매자는 동네 식당과 카페, 구매자는 전국 소비자. 판매자는 영업 마감 직전에 남는 식자재를 판매하고, 소비자는 이를 구매함."
    },
    {
      "category": "USER_NEEDS",
      "content": "식당과 카페는 남는 식자재의 폐기 비용을 줄이고 재고 등록 부담을 덜고자 함. 소비자는 매장에 직접 픽업하러 가는 번거로움 없이 저렴하게 식자재를 구매하고자 함."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "AI 카메라가 주방 냉장고의 남은 식자재를 자동 인식해 실시간 경매에 올리고, 낙찰 후 자체 냉동 탑차 라이더가 소비자에게 배송함."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 매장 픽업형 마감 할인 앱과 비교해, 무인 재고 등록과 30분 냉동 직배송을 차별점으로 제시함."
    },
    {
      "category": "CORE_FEATURES",
      "content": "실시간 경매: 남는 식자재를 소비자에게 판매함. AI 냉장고 재고 인식: 식자재를 자동 인식해 재고 등록 부담을 줄임. 30분 냉동 직배송: 낙찰된 식자재를 문 앞까지 배송함."
    },
    {
      "category": "MVP_SCOPE",
      "content": "포함 기능은 실시간 경매, AI 냉장고 재고 인식, 30분 냉동 직배송임. 리뷰 게시판은 제외함. 초기 자본 300만 원, 대학생 개발자 3명으로 6주 안에 수도권 전역 정식 오픈을 계획함."
    },
    {
      "category": "FEASIBILITY",
      "content": "초기 자본은 300만 원이며 대학생 개발자 3명이 6주 안에 개발해 수도권 전역에서 정식 오픈할 계획임. AI 카메라 재고 인식과 자체 냉동 탑차 라이더 배송을 구현할 예정임."
    }
  ],
  "missing_categories": [
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [
    {
      "type": "RISK",
      "categories": [
        "SOLUTION_STRATEGY",
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "“전국 어디든 30분 안에” 배송하겠다는 목표와 “수도권 전역” 정식 오픈 계획의 범위가 맞지 않습니다. 또한 자체 냉동 탑차 라이더 배송을 초기 자본 300만 원과 6주 일정으로 마련할 계획이지만, 차량·인력 확보 방안은 제시되지 않았습니다.",
      "question": "초기 배송 범위를 수도권 일부로 제한하거나 배송 시간을 조정하는 방안과, 현재 목표를 유지하는 방안 중 어느 쪽을 우선 검토하시겠어요?"
    },
    {
      "type": "RISK",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "“AI 냉장고 재고 인식”과 “실시간 경매”, “30분 냉동 직배송”을 모두 6주 안에 구현해 정식 오픈하려는 계획에 개발자 3명과 초기 자본 300만 원이 제시되어 있습니다. 각 기능의 구현·운영에 필요한 자원과 범위 조정 방안은 제시되지 않아 일정과 자본 내 완수 가능성이 불확실합니다.",
      "question": "6주 안에 정식 오픈하기 위해 기능이나 오픈 범위를 줄이는 방안을 검토하시겠어요?"
    },
    {
      "type": "MISSING",
      "categories": [
        "SOLUTION_STRATEGY",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "식자재를 “전국”으로 배송하고 “30분” 안에 전달하겠다는 계획은 있지만, 식자재의 신선도와 냉동 상태를 배송 중 어떻게 유지할지, 배송이 지연되거나 상태가 나빠졌을 때 어떻게 대응할지는 제시되지 않았습니다.",
      "question": "배송 중 식자재의 온도와 신선도를 어떻게 관리하고, 문제가 생기면 어떤 방식으로 대응할 계획인가요?"
    }
  ],
  "next_stage": "RISKS_AND_CONSIDERATIONS",
  "next_question": "배송 중 식자재의 온도와 신선도를 어떻게 관리하고, 문제가 생기면 어떤 방식으로 대응할 계획인가요?"
}
```

## item_015 — `eval_a_02_policy_contradiction` (Repeat 3)

### Turn 1 · Single
```json
{
  "project_title": "사내 익명 HR 상담 도구",
  "message": "아이디어의 주요 기능과 파일럿 계획은 구체적이지만, 완전 익명성·개인별 인사 평가·반복 제보자 추적 간에 충돌이 있습니다. 또한 온프레미스 전용 규정과 외부 클라우드 LLM 사용 계획이 서로 맞지 않습니다.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "중견기업 직원을 대상으로 사내 고충을 접수하고 HR 상담을 지원하는 웹 기반 도구입니다."
    },
    {
      "category": "TARGET_USER",
      "content": "중견기업 직원과 사내 고충 상담을 담당하는 HR 담당자입니다."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "직원의 고충을 익명으로 접수하고, 상담 글을 분석해 요약 리포트를 생성하는 방식입니다."
    },
    {
      "category": "CORE_FEATURES",
      "content": "익명 제보 접수, 상담 글의 감정 분석 및 주간 요약 리포트 생성, 반복 제보 직원 대상 HR 대면 코칭 면담 자동 예약, 제보 태도의 개인별 분기 인사 평가 반영을 계획하고 있습니다."
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에는 익명 제보 접수, LLM 요약 리포트, 인사 평가 연계를 포함하고 급여·근태 시스템 연동은 제외합니다."
    },
    {
      "category": "FEASIBILITY",
      "content": "사내 IT팀 2명이 4주 동안 1개 부서를 대상으로 파일럿 웹을 배포할 계획입니다."
    },
    {
      "category": "RISKS_AND_CONSIDERATIONS",
      "content": "사내 보안 규정상 상담 텍스트를 외부망으로 전송할 수 없다는 조건이 있습니다. 직원 보호를 위해 발신자 계정이나 IP 등 개인 식별 메타데이터를 저장하지 않는 완전 익명 운영도 계획하고 있습니다."
    }
  ],
  "missing_categories": [
    "PROBLEM_DEFINITION",
    "USER_NEEDS",
    "DIFFERENTIATION"
  ],
  "issues": [
    {
      "type": "CONTRADICTION",
      "categories": [
        "SOLUTION_STRATEGY",
        "CORE_FEATURES",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "상담 텍스트를 어떤 경우에도 외부망으로 전송할 수 없다는 보안 규정과, 모든 상담 글을 외부 상용 클라우드 LLM API로 실시간 전송한다는 계획이 양립하지 않습니다.",
      "question": "LLM 분석과 요약을 사내 온프레미스 환경에서 수행하도록 변경할 수 있나요?"
    },
    {
      "type": "CONTRADICTION",
      "categories": [
        "SOLUTION_STRATEGY",
        "CORE_FEATURES",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "발신자 계정 등 개인 식별 정보를 전혀 저장하지 않는 완전 익명 모드만 운영하면서, 같은 팀의 반복 제보자를 식별해 개인별 면담을 예약하고 인사 평가에 반영하려면 제보와 개인을 연결할 방법이 필요합니다. 이는 명시된 익명성 목표와 충돌합니다.",
      "question": "완전 익명성을 유지하는 것과 개인별 후속 조치 중 어느 쪽을 우선할 계획인가요?"
    },
    {
      "type": "RISK",
      "categories": [
        "CORE_FEATURES",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "제보 태도를 개인별 인사 평가의 가산·감점 요소로 삼으면 직원이 제보를 주저하거나 제보 내용이 평가에 불이익으로 작용할 수 있습니다. 고충 제도의 신뢰와 직원 보호를 훼손할 위험이 있습니다.",
      "question": "제보 여부나 태도를 인사 평가에 반영하지 않는 보호 원칙을 둘 계획인가요?"
    }
  ],
  "next_stage": "RISKS_AND_CONSIDERATIONS",
  "next_question": "완전 익명성을 유지하는 것과 반복 제보자에 대한 개인별 코칭·인사 평가 연계 중 어느 쪽을 우선할 계획인가요?"
}
```

## item_018 — `eval_a_02_policy_contradiction` (Repeat 1)

### Turn 1 · Planner
```json
{
  "project_title": "사내 익명 HR 상담 도구",
  "message": "중견기업 직원을 위한 웹 기반 사내 고충 제보 도구로, 완전 익명 운영과 자동 분석·인사 연계 기능을 포함하는 것으로 이해했어요. 고충이 발생하는 구체적인 상황과 원인부터 함께 채워 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "중견기업 직원을 대상으로 사내 고충을 제보받는 웹 기반 HR 상담 도구. 발신자 계정, IP 등 개인 식별 메타데이터를 저장하지 않는 완전 익명 제보 모드로만 운영"
    },
    {
      "category": "CORE_FEATURES",
      "content": "같은 팀에서 반복적으로 불만을 제출한 직원에게 HR 담당자의 1:1 대면 코칭 면담을 자동 예약. 개인별 분기 인사 평가에 제보 태도를 가산·감점 요소로 반영. 상담 글을 외부 상용 클라우드 LLM API로 실시간 전송해 감정 분석과 주간 요약 리포트를 자동 생성"
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에는 익명 제보 접수, LLM 요약 리포트, 인사 평가 연계를 포함하고 급여·근태 시스템 연동은 제외"
    },
    {
      "category": "FEASIBILITY",
      "content": "사내 보안 규정상 임직원의 상담 텍스트는 어떤 경우에도 외부망으로 전송할 수 없는 온프레미스 환경. 사내 IT팀 2명이 4주간 1개 부서 파일럿 웹으로 배포할 예정이며, 상담 글은 외부 상용 클라우드 LLM API로 실시간 전송한다고 설명함"
    }
  ],
  "missing_categories": [
    "PROBLEM_DEFINITION",
    "TARGET_USER",
    "USER_NEEDS",
    "SOLUTION_STRATEGY",
    "DIFFERENTIATION",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "직원들이 사내 고충을 제보할 때 실제로 겪는 어려움은 무엇이며, 그런 어려움이 생기는 이유는 무엇인가요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "익명 제보와 개인별 후속 조치·평가 연계가 서로 양립하기 어렵고, 상담 텍스트 처리 방식도 사내 보안 규정과 정면으로 충돌합니다. MVP의 구현 조건과 4주 일정에 비해 범위가 큰 점도 확인이 필요합니다.",
  "issues": [
    {
      "type": "CONTRADICTION",
      "categories": [
        "SERVICE_OVERVIEW",
        "CORE_FEATURES",
        "MVP_SCOPE"
      ],
      "description": "서비스는 '발신자 계정, IP 등 개인 식별 메타데이터를 저장하지 않는 완전 익명 제보 모드로만 운영'한다고 했지만, 핵심 기능은 '같은 팀에서 반복적으로 불만을 제출한 직원에게 HR 담당자의 1:1 대면 코칭 면담을 자동 예약'하고 '개인별 분기 인사 평가에 제보 태도를 가산·감점 요소로 반영'한다고 합니다. 제출자를 식별하거나 반복 제보를 개인별로 연결하지 않고는 이 후속 조치와 평가 연계를 수행할 수 없습니다.",
      "question": "완전 익명 운영을 우선할지, 반복 제보자에 대한 개인별 면담 예약과 평가 연계를 우선할지 어떻게 정할까요?"
    },
    {
      "type": "CONTRADICTION",
      "categories": [
        "CORE_FEATURES",
        "FEASIBILITY"
      ],
      "description": "'사내 보안 규정상 임직원의 상담 텍스트는 어떤 경우에도 외부망으로 전송할 수 없는 온프레미스 환경'이라고 했지만, 핵심 기능과 구현 조건은 상담 글을 '외부 상용 클라우드 LLM API로 실시간 전송'한다고 합니다. 두 조건은 동시에 성립할 수 없습니다.",
      "question": "외부망 전송 금지 규정과 외부 상용 LLM API 사용 중 어느 조건을 바꾸거나 포기할 수 있을까요?"
    },
    {
      "type": "RISK",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "'사내 IT팀 2명이 4주간 1개 부서 파일럿 웹'을 배포하는 조건에 익명 제보 접수, LLM 요약 리포트, 개인별 인사 평가 연계가 모두 포함되어 있습니다. 앞의 두 충돌을 해결하는 변경까지 고려하면 정해진 인력과 기간 안에 범위를 구현·검증하기 어려울 가능성이 큽니다.",
      "question": "4주 파일럿에서 반드시 검증할 기능은 무엇이며, 나머지 기능은 다음 단계로 미루는 방향을 고려하시겠어요?"
    }
  ]
}
```

## item_019 — `eval_a_03_vague_buzzwords` (Repeat 3)

### Turn 1 · Single
```json
{
  "project_title": "AI 초개인화 올인원 재테크 서비스",
  "message": "서비스 방향과 초기 구현 범위는 제시됐지만, 해결하려는 구체적인 문제와 사용자 범위, AI 추천의 기준이 더 필요합니다.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "MZ세대가 돈을 모으고 자산을 키우도록 돕는 AI 기반 초개인화 재테크 서비스입니다. 우선 웹 기반 데모로 시작하며 주식 직접 매매 기능은 제외합니다."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "AI가 사용자에게 투자 포트폴리오를 추천하고 소비 습관 개선을 돕는 방향을 제시했습니다."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 금융 앱보다 직관적이고 똑똑한 경험을 제공하며, 압도적인 사용자 경험과 최신 AI 기술을 차별점으로 내세웁니다."
    },
    {
      "category": "CORE_FEATURES",
      "content": "AI 투자 포트폴리오 추천과 소비 습관 개선 기능을 구상하고 있습니다. 세부 기능과 사용자 입력 정보는 아직 정해지지 않았습니다."
    },
    {
      "category": "MVP_SCOPE",
      "content": "주식 직접 매매는 제외하고 웹 기반 데모로 우선 시작할 계획입니다."
    }
  ],
  "missing_categories": [
    "PROBLEM_DEFINITION",
    "TARGET_USER",
    "USER_NEEDS",
    "FEASIBILITY",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [
    {
      "type": "UNCLEAR",
      "categories": [
        "PROBLEM_DEFINITION",
        "TARGET_USER",
        "USER_NEEDS"
      ],
      "description": "‘MZ세대가 돈을 잘 모으도록 돕는다’는 목표만으로는 어떤 사용자의 어떤 상황이나 어려움을 해결하는지 알기 어렵습니다. MZ세대 안에서도 연령, 소득, 재테크 경험 등에 따라 필요한 서비스가 달라질 수 있습니다.",
      "question": "우선 어떤 사용자의 어떤 재테크 어려움을 해결하고 싶으신가요?"
    },
    {
      "type": "UNCLEAR",
      "categories": [
        "SOLUTION_STRATEGY",
        "CORE_FEATURES"
      ],
      "description": "‘최적의 포트폴리오’와 ‘소비 습관 혁신’의 판단 기준, AI가 추천에 활용할 정보, 추천 결과를 사용자에게 제공하는 방식이 구체화되지 않았습니다.",
      "question": "포트폴리오 추천과 소비 습관 개선은 각각 어떤 사용자 정보와 기준을 바탕으로 제공할 계획인가요?"
    },
    {
      "type": "RISK",
      "categories": [
        "FEASIBILITY",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "투자 포트폴리오 추천은 사용자 손실과 금융 규제·책임 문제를 수반할 수 있습니다. 직접 매매를 제외하더라도 추천의 범위, 근거와 한계 안내, 개인정보 보호 방안을 검토해야 합니다.",
      "question": "투자 추천의 범위와 한계를 사용자에게 어떻게 알리고, 추천에 필요한 개인정보는 어떻게 보호할 계획인가요?"
    },
    {
      "type": "UNCLEAR",
      "categories": [
        "DIFFERENTIATION"
      ],
      "description": "‘압도적인 사용자 경험’과 ‘최신 AI 기술’은 방향성은 제시하지만, 구체적으로 어떤 경험이나 기술이 기존 금융 앱과 다른지는 아직 확인되지 않았습니다.",
      "question": "기존 금융 앱과 비교해 사용자가 가장 먼저 체감할 차이는 무엇인가요?"
    }
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "우선 어떤 사용자의 어떤 재테크 어려움을 해결하고 싶으신가요?"
}
```

## item_020 — `eval_a_02_policy_contradiction` (Repeat 3)

### Turn 1 · Single
```json
{
  "project_title": "익명 사내 HR 고충 상담 도구",
  "message": "중견기업 직원의 고충을 익명으로 접수하고 분석하는 웹 기반 HR 상담 도구로 이해했어요. 운영 정책과 기능 사이에 충돌이 있어, 먼저 문제 상황을 구체화해 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "중견기업 직원을 대상으로 사내 고충을 안전하게 제보받는 웹 기반 HR 상담 도구"
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "사내 고충을 제보받는 문제를 다룸"
    },
    {
      "category": "TARGET_USER",
      "content": "중견기업 직원"
    },
    {
      "category": "USER_NEEDS",
      "content": "직원을 보호하며 사내 고충을 안전하게 제보할 수 있어야 함"
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "발신자 계정이나 IP 등 개인 식별 메타데이터를 일절 저장하지 않는 완전 익명 제보 모드로만 운영"
    },
    {
      "category": "CORE_FEATURES",
      "content": "익명 제보 접수, 상담 글의 외부 상용 클라우드 LLM API 실시간 전송을 통한 감정 분석과 주간 요약 리포트 자동 생성, 반복 제보 직원 대상 HR 담당자의 1:1 대면 코칭 면담 자동 예약, 개인별 분기 인사 평가에 제보 태도 반영"
    },
    {
      "category": "MVP_SCOPE",
      "content": "익명 제보 접수, LLM 요약 리포트, 인사 평가 연계 포함. 급여·근태 시스템 연동 제외. 사내 IT팀 2명이 4주간 1개 부서 파일럿 웹으로 배포 예정"
    },
    {
      "category": "FEASIBILITY",
      "content": "사내 IT팀 2명이 4주간 1개 부서 파일럿 웹을 배포할 예정"
    },
    {
      "category": "RISKS_AND_CONSIDERATIONS",
      "content": "사내 보안 규정상 임직원의 상담 텍스트는 어떤 경우에도 외부망으로 전송할 수 없음"
    }
  ],
  "missing_categories": [
    "DIFFERENTIATION"
  ],
  "issues": [
    {
      "type": "CONTRADICTION",
      "categories": [
        "SOLUTION_STRATEGY",
        "CORE_FEATURES"
      ],
      "description": "'개인 식별 메타데이터를 일절 저장하지 않는 완전 익명 제보 모드'로 운영하면서 '같은 팀에서 반복적으로 불만을 제출한 직원'을 구분해 개인별 면담을 예약하고 인사 평가에 반영하려고 합니다. 제보자를 식별하지 않는다는 방침과 개인별 추적·평가가 동시에 성립하기 어렵습니다.",
      "question": "완전 익명성을 유지하는 방향과 제보자별 면담·인사 평가를 가능하게 하는 방향 중 어느 쪽을 우선할까요?"
    },
    {
      "type": "CONTRADICTION",
      "categories": [
        "CORE_FEATURES",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "'상담 텍스트는 어떤 경우에도 외부망으로 전송할 수 없다'는 보안 규정과 '모든 상담 글은 외부 상용 클라우드 LLM API로 실시간 전송'한다는 기능이 직접 충돌합니다.",
      "question": "보안 규정을 우선해 외부 API 전송을 제외할까요, 아니면 규정 예외 승인을 전제로 외부 API 사용을 추진할까요?"
    },
    {
      "type": "RISK",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "'사내 IT팀 2명이 4주간' 익명 제보, LLM 요약 리포트, 인사 평가 연계가 포함된 파일럿을 배포하려고 합니다. 특히 인사 평가 연계까지 포함한 범위는 인력과 기간에 비해 구현·검증 부담이 클 수 있습니다.",
      "question": "4주 파일럿에서는 인사 평가 연계를 제외하고 익명 접수와 요약 리포트에 집중하는 방향을 검토할까요?"
    }
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "직원들이 사내 고충을 제보할 때 실제로 겪는 구체적인 어려움은 무엇인가요?"
}
```

## item_021 — `eval_a_03_vague_buzzwords` (Repeat 2)

### Turn 1 · Single
```json
{
  "project_title": "MZ AI 재테크 서비스",
  "message": "MZ세대의 자산 형성과 소비 습관 개선을 돕는 AI 기반 올인원 서비스를 구상하고, 주식 직접 매매 없이 웹 기반 데모로 시작할 계획이군요. 다만 어떤 상황에서 돈을 모으기 어려운지와 기존 방식의 한계가 아직 구체적이지 않아요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "MZ세대가 돈을 잘 모으도록 돕는 AI 초개인화 올인원 재테크 서비스. 기존 금융 앱보다 직관적이고 똑똑하게 자산을 키우는 것을 핵심 가치로 제시함."
    },
    {
      "category": "TARGET_USER",
      "content": "주요 타깃은 MZ세대."
    },
    {
      "category": "USER_NEEDS",
      "content": "MZ세대가 돈을 잘 모으고 자산을 키우며 소비 습관을 개선하고 싶어 함."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "AI가 개인화된 최적의 투자 포트폴리오를 추천하고 소비 습관 개선을 돕는 방식."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 금융 앱보다 직관적이고 똑똑한 사용자 경험과 최신 AI 기술을 차별점으로 제시함."
    },
    {
      "category": "CORE_FEATURES",
      "content": "AI 기반 투자 포트폴리오 추천, 소비 습관 개선 기능. 주식 직접 매매 기능은 제외함."
    },
    {
      "category": "MVP_SCOPE",
      "content": "우선 웹 기반 데모로 시작할 계획이며, 주식 직접 매매 기능은 제외함."
    }
  ],
  "missing_categories": [],
  "issues": [
    {
      "type": "RISK",
      "categories": [
        "SOLUTION_STRATEGY",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "“AI가 알아서 최적의 투자 포트폴리오를 추천”하는 기능은 투자 판단에 영향을 줄 수 있지만, 관련 위험이나 대응 방안은 언급되지 않았습니다.",
      "question": "투자 추천으로 발생할 수 있는 손실이나 오해를 줄이기 위해 어떤 안내 또는 제한을 둘 계획인가요?"
    }
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "MZ세대가 돈을 모으기 어려운 구체적인 상황이나 이유는 무엇이며, 기존 금융 앱이나 재테크 방식은 그 문제를 어떻게 해결하지 못하나요?"
}
```

## item_022 — `eval_a_05_well_structured_clean` (Repeat 1)

### Turn 1 · Single
```json
{
  "project_title": "코드노트",
  "message": "코드노트의 타깃, 서술형 오답 복습 방식, MVP 범위와 구현 조건이 정리됐어요. 답안과 채점 키워드를 대조하는 방식에서 LLM API가 어떤 역할을 하는지는 아직 분명하지 않습니다.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "정보처리기사 실기 시험을 준비하는 비전공 대학생과 취준생을 위한 서술형 오답 노트 웹 서비스. 기출 서술형 답안의 누락 키워드를 확인하고 오답 개념을 간격을 두고 복습할 수 있도록 함."
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "비전공 수험생은 기출 서술형 문제를 풀 때 채점 기준 핵심 키워드를 놓쳐 감점되는 경우가 많음. 기존 자격증 앱은 객관식 채점만 지원하고, PDF 기출문제집은 내 답안의 키워드 누락을 자동으로 대조하기 어려움."
    },
    {
      "category": "TARGET_USER",
      "content": "정보처리기사 실기 시험을 준비하는 비전공 대학생과 취준생. 기출 서술형 문제를 풀고 답안을 점검하는 상황을 대상으로 함."
    },
    {
      "category": "USER_NEEDS",
      "content": "수험생은 모범 답안과 자신의 답안 간 핵심 개념 차이를 즉시 확인하고, 취약 개념만 주기적으로 복습하길 원함. 이는 채점 키워드 누락으로 감점되는 문제와 연결됨."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "사용자가 서술형 답안을 입력하면 기출 채점 키워드 목록과 대조해 누락 개념만 하이라이트하고, 오답 개념을 3일·7일 간격으로 재출제함."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 객관식 자격증 앱 및 기출 PDF와 달리 서술형 키워드 비교와 간격 반복 복습을 제공함."
    },
    {
      "category": "CORE_FEATURES",
      "content": "1) 기출 서술형 풀이 입력: 답안 작성 편의 제공. 2) 키워드 누락 하이라이트: 핵심 개념 누락 점검. 3) 3일·7일 오답 재출제: 반복 암기 지원."
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에는 웹 기반 기출 50문항 풀이, 키워드 비교, 오답 재출제만 포함함. 커뮤니티 게시판과 모바일 앱은 제외함. 개발자 2명이 5주 안에 출시하는 조건임."
    },
    {
      "category": "FEASIBILITY",
      "content": "React와 FastAPI 기반 웹으로 구현함. 무료 웹 호스팅과 월 3만 원 이내의 LLM API 비용으로 운영하며, 기출 문항 검수에 주 4시간을 투입하는 제약이 있음."
    }
  ],
  "missing_categories": [
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [
    {
      "type": "UNCLEAR",
      "categories": [
        "SOLUTION_STRATEGY",
        "FEASIBILITY"
      ],
      "description": "해결 방식은 답안을 '기출 채점 키워드 목록과 대조'한다고 했지만, 운영 조건에는 'LLM API 비용'이 포함되어 있습니다. 키워드 대조에 LLM API가 어떤 역할을 하는지 명시되지 않아 구현 방식과 비용의 관계가 불분명합니다.",
      "question": "키워드 대조는 사전에 정한 목록과 규칙으로 처리하고 LLM API는 다른 용도로 쓰나요, 아니면 답안 비교 자체에 LLM API를 사용하나요?"
    }
  ],
  "next_stage": "RISKS_AND_CONSIDERATIONS",
  "next_question": "기출 문항과 채점 키워드의 정확성, 답안 판정의 오차, 운영 비용 중 가장 우려되는 위험은 무엇이며 어떻게 대응할 계획인가요?"
}
```

## item_023 — `eval_a_04_feasibility_overload` (Repeat 3)

### Turn 1 · Single
```json
{
  "project_title": "식자재 마감 경매 배송",
  "message": "식당·카페의 마감 전 남는 식자재를 AI로 등록해 실시간 경매하고, 낙찰 후 냉동 배송하는 모바일 앱으로 이해했어요. 출시 범위와 운영 조건에 따른 위험을 함께 구체화해 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "동네 식당과 카페에서 영업 마감 직전에 남는 식자재를 전국 소비자에게 실시간 경매로 저렴하게 판매하는 모바일 앱"
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "식당은 남은 재료 폐기 비용이 큼. 기존 마감 할인 앱은 소비자가 매장에 직접 픽업해야 해 번거롭고, 판매자는 매번 재고를 수동 등록해야 함."
    },
    {
      "category": "TARGET_USER",
      "content": "식자재를 판매하는 동네 식당과 카페, 구매하는 전국 소비자"
    },
    {
      "category": "USER_NEEDS",
      "content": "식당은 남은 재료의 폐기 비용을 줄이고 재고를 수동 등록하는 번거로움을 덜고 싶음. 소비자는 매장에 직접 가지 않고 저렴한 식자재를 구매하고 싶음."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "주방 냉장고에 설치한 AI 카메라가 남은 식자재를 자동 인식해 경매에 올리고, 낙찰 즉시 자체 냉동 탑차 라이더가 배송함."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 매장 픽업형 마감 할인 앱과 달리 무인 재고 등록과 30분 냉동 직배송을 제공함."
    },
    {
      "category": "CORE_FEATURES",
      "content": "실시간 경매, AI 냉장고 재고 인식, 자체 냉동 탑차 라이더의 30분 문 앞 배송"
    },
    {
      "category": "MVP_SCOPE",
      "content": "실시간 경매, AI 냉장고 재고 인식, 30분 냉동 직배송을 포함하고 리뷰 게시판은 제외함. 초기 자본 300만 원과 대학생 개발자 3명으로 6주 안에 수도권 전역에 정식 오픈할 계획."
    },
    {
      "category": "FEASIBILITY",
      "content": "초기 자본 300만 원, 대학생 개발자 3명, 개발·출시 기간 6주. AI 냉장고 재고 인식과 자체 냉동 탑차 라이더 배송을 계획함."
    }
  ],
  "missing_categories": [
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [
    {
      "type": "RISK",
      "categories": [
        "SOLUTION_STRATEGY",
        "MVP_SCOPE"
      ],
      "description": "'전국 어디든 30분 안에 문 앞까지 배송'과 '수도권 전역'을 대상으로 하는 계획은 배송 범위와 시간 목표가 넓고 촘촘해, 자체 냉동 탑차 라이더로 실제 달성하기 어려울 수 있습니다.",
      "question": "초기에는 배송 가능 지역을 좁혀 30분 배송을 우선할까요, 아니면 배송 시간을 늘려 수도권 전역을 대상으로 할까요?"
    },
    {
      "type": "RISK",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "'초기 자본 300만 원'으로 'AI 냉장고 재고 인식'과 '자체 냉동 탑차 라이더' 배송을 포함한 MVP를 6주 안에 정식 오픈하려는 계획은 구현·운영 범위에 비해 자원과 기간이 부족할 가능성이 큽니다.",
      "question": "초기 MVP에서 AI 재고 인식과 자체 배송 중 어느 기능을 먼저 검증하고, 나머지는 이후 단계로 미룰 수 있을까요?"
    }
  ],
  "next_stage": "RISKS_AND_CONSIDERATIONS",
  "next_question": "초기 운영에서 가장 우려되는 위험은 배송 시간·배송 비용·식자재 신선도 중 무엇이며, 이를 어떻게 대응하고 싶으신가요?"
}
```

## item_024 — `eval_a_05_well_structured_clean` (Repeat 1)

### Turn 1 · Planner
```json
{
  "project_title": "코드노트",
  "message": "정보처리기사 실기 서술형 답안의 키워드 누락을 확인하고 오답을 간격을 두어 복습하는 웹 서비스로 이해했어요. 타깃과 문제, 해결 방식 및 MVP·구현 조건이 구체적이며, 사용자 니즈와 차별성부터 빈 부분을 함께 채워 나갈게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "정보처리기사 실기 시험을 준비하는 비전공 대학생과 취준생을 위한 서술형 오답 노트 웹 서비스 '코드노트'. 무료 웹 호스팅으로 운영하며 월 3만 원 이내의 LLM API 비용을 사용함."
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "비전공 수험생은 기출 서술형 문제를 풀 때 채점 기준 핵심 키워드를 놓쳐 감점되는 경우가 많음. 기존 자격증 앱은 객관식 채점만 지원하고 PDF 기출문제집은 내 답안의 키워드 누락을 자동으로 대조하기 어려움."
    },
    {
      "category": "TARGET_USER",
      "content": "정보처리기사 실기 시험을 준비하는 비전공 대학생과 취준생."
    },
    {
      "category": "USER_NEEDS",
      "content": "모범 답안과 내 답안의 핵심 개념 차이를 즉시 확인하고 취약 개념만 주기적으로 복습하길 원함."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "사용자가 입력한 서술형 답안을 기출 채점 키워드 목록과 대조해 누락 개념만 하이라이트하고, 오답 개념을 3일·7일 간격으로 재출제함."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 객관식 자격증 앱 및 기출 PDF 대비 서술형 키워드 비교와 간격 반복 복습이 차별점임."
    },
    {
      "category": "CORE_FEATURES",
      "content": "기출 서술형 풀이 입력(답안 작성 편의), 키워드 누락 하이라이트(핵심 개념 누락 점검), 3일·7일 오답 재출제(반복 암기)."
    },
    {
      "category": "MVP_SCOPE",
      "content": "웹 기반 기출 50문항 풀이와 키워드 비교·오답 재출제만 포함하고, 커뮤니티 게시판과 모바일 앱은 제외함."
    },
    {
      "category": "FEASIBILITY",
      "content": "개발자 2명이 5주 안에 출시함. React와 FastAPI 기반 웹으로 구현하고, 기출 문항 검수에 주 4시간을 투입함."
    }
  ],
  "missing_categories": [
    "RISKS_AND_CONSIDERATIONS"
  ],
  "next_stage": "RISKS_AND_CONSIDERATIONS",
  "next_question": "서비스 운영 중 발생할 수 있는 위험 요소는 무엇이고, 이를 줄이기 위해 어떤 대응을 고려하고 있나요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "확정된 내용 사이에서 뚜렷한 모순이나 실행상 큰 어긋남은 보이지 않습니다. 위험 요소와 대응 방안은 아직 확정된 내용이 없어 구체적인 위험 검토는 제한적입니다.",
  "issues": []
}
```

## item_026 — `eval_a_05_well_structured_clean` (Repeat 2)

### Turn 1 · Single
```json
{
  "project_title": "코드노트",
  "message": "서비스의 대상, 해결하려는 문제, 핵심 기능과 MVP 범위가 구체적으로 정리되어 있습니다. 키워드 비교의 정확도와 기출 콘텐츠 검수·사용 권한은 추가로 확인할 필요가 있습니다.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "정보처리기사 실기 시험을 준비하는 비전공 대학생과 취준생을 위한 서술형 오답 노트 웹 서비스입니다."
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "비전공 수험생은 기출 서술형 답안에서 채점 기준의 핵심 키워드를 놓쳐 감점되는 경우가 있습니다. 기존 자격증 앱은 객관식 채점에 치중하고, PDF 기출문제집은 답안의 키워드 누락을 자동으로 대조하기 어렵습니다."
    },
    {
      "category": "TARGET_USER",
      "content": "정보처리기사 실기 시험을 준비하는 비전공 대학생과 취준생입니다."
    },
    {
      "category": "USER_NEEDS",
      "content": "모범 답안과 자신의 답안 사이의 핵심 개념 차이를 즉시 확인하고, 취약한 개념만 주기적으로 복습하고자 합니다."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "사용자가 입력한 서술형 답안을 기출 채점 키워드 목록과 대조해 누락된 개념을 하이라이트하고, 오답 개념을 3일·7일 간격으로 다시 출제합니다."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "객관식 채점 중심의 자격증 앱이나 키워드 누락을 자동 대조하기 어려운 PDF 기출문제집과 달리, 서술형 키워드 비교와 간격 반복 복습을 제공합니다."
    },
    {
      "category": "CORE_FEATURES",
      "content": "기출 서술형 답안 입력, 채점 키워드 기준 누락 개념 하이라이트, 오답 개념의 3일·7일 간격 재출제를 제공합니다."
    },
    {
      "category": "MVP_SCOPE",
      "content": "웹 기반 기출 50문항 풀이, 키워드 비교, 오답 재출제를 포함합니다. 커뮤니티 게시판과 모바일 앱은 MVP에서 제외합니다."
    },
    {
      "category": "FEASIBILITY",
      "content": "개발자 2명이 React와 FastAPI 기반 웹 서비스를 5주 안에 출시할 계획입니다. 무료 웹 호스팅과 월 3만 원 이내의 LLM API 비용으로 운영하며, 기출 문항 검수에는 주 4시간을 투입합니다."
    }
  ],
  "missing_categories": [
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [
    {
      "type": "UNCLEAR",
      "categories": [
        "SOLUTION_STRATEGY",
        "CORE_FEATURES"
      ],
      "description": "답안과 채점 키워드의 대조 방식이 구체적이지 않습니다. 유사 표현이나 동의어를 어떻게 처리할지, 키워드 비교에 LLM을 사용하는지 여부도 제시되지 않아 누락 판정의 정확도를 판단하기 어렵습니다.",
      "question": "표현이 다른 답안도 정답 개념으로 인정하도록 어떤 기준과 검수 절차를 적용할 계획인가요?"
    },
    {
      "type": "RISK",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "MVP에 사용할 기출 문항과 모범 답안의 사용 권한 및 출처 관리 방안이 제시되지 않았습니다. 또한 주 4시간의 검수로 50문항의 키워드 품질을 유지할 수 있을지 확인이 필요합니다.",
      "question": "기출 문항과 답안의 사용 권한을 어떻게 확보하고, 50문항의 키워드 검수 품질을 어떤 기준으로 보장할 계획인가요?"
    }
  ],
  "next_stage": "RISKS_AND_CONSIDERATIONS",
  "next_question": "기출 콘텐츠의 사용 권한, 키워드 판정 오류, 문항 검수 부담과 관련해 예상하는 위험과 대응 방안은 무엇인가요?"
}
```

## item_027 — `eval_a_02_policy_contradiction` (Repeat 2)

### Turn 1 · Single
```json
{
  "project_title": "사내 익명 HR 상담 도구",
  "message": "서비스 방향과 MVP 계획은 제시되어 있지만, 익명성·개인별 인사 평가·외부 LLM 사용 간에 중요한 충돌이 있습니다. 특히 현재 방침대로라면 익명 제보자를 식별하거나 제보 태도를 개인 평가에 반영하기 어렵고, 상담 텍스트를 외부 API로 전송하는 것은 사내 보안 규정과 맞지 않습니다.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "중견기업 직원을 대상으로 사내 고충을 제보받는 웹 기반 HR 상담 도구다."
    },
    {
      "category": "TARGET_USER",
      "content": "주요 대상은 중견기업 직원이며, HR 담당자가 제보를 확인하고 대응한다."
    },
    {
      "category": "USER_NEEDS",
      "content": "직원 보호를 위해 발신자 계정이나 IP 등 개인 식별 메타데이터를 저장하지 않는 완전 익명 제보를 제공하려 한다."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "익명 제보를 접수하고, LLM으로 상담 내용을 요약해 주간 리포트를 자동 생성하는 웹 도구를 계획하고 있다."
    },
    {
      "category": "CORE_FEATURES",
      "content": "MVP 기능은 익명 제보 접수, LLM 요약 리포트 생성, 인사 평가 연계다. 반복 제보자에 대한 HR 담당자의 1:1 대면 코칭 면담 자동 예약도 계획되어 있다."
    },
    {
      "category": "MVP_SCOPE",
      "content": "익명 제보 접수, LLM 요약 리포트, 인사 평가 연계를 MVP에 포함하고 급여·근태 시스템 연동은 제외한다."
    },
    {
      "category": "FEASIBILITY",
      "content": "사내 IT팀 2명이 4주간 개발해 1개 부서에서 파일럿 웹으로 배포할 예정이다."
    },
    {
      "category": "RISKS_AND_CONSIDERATIONS",
      "content": "사내 보안 규정상 상담 텍스트는 외부망으로 전송할 수 없지만, 계획된 처리 방식은 모든 상담 글을 외부 상용 클라우드 LLM API로 실시간 전송하는 것이다."
    }
  ],
  "missing_categories": [
    "PROBLEM_DEFINITION",
    "DIFFERENTIATION"
  ],
  "issues": [
    {
      "type": "CONTRADICTION",
      "categories": [
        "USER_NEEDS",
        "CORE_FEATURES",
        "MVP_SCOPE"
      ],
      "description": "완전 익명 모드에서 발신자 계정이나 IP 등 식별 정보를 저장하지 않으면서, 같은 팀의 반복 제보자를 특정해 개인별 면담을 자동 예약하고 인사 평가에 반영하려 한다. 제보자를 식별할 방법이 명시되지 않아 두 요구를 동시에 충족하기 어렵다.",
      "question": "익명성을 유지하는 것과 반복 제보자에게 개인별 조치를 하는 것 중 어느 쪽을 우선할까요?"
    },
    {
      "type": "CONTRADICTION",
      "categories": [
        "SOLUTION_STRATEGY",
        "FEASIBILITY",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "상담 텍스트를 어떤 경우에도 외부망으로 전송할 수 없다는 보안 규정과, 모든 상담 글을 외부 상용 클라우드 LLM API로 전송한다는 처리 계획이 정면으로 충돌한다.",
      "question": "외부 전송 금지 규정을 준수할 수 있도록 온프레미스 LLM이나 외부 전송 없는 처리 방식으로 변경할 계획인가요?"
    },
    {
      "type": "RISK",
      "categories": [
        "CORE_FEATURES",
        "MVP_SCOPE",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "완전 익명 제보를 개인별 분기 인사 평가의 가산·감점 요소로 사용하면 직원이 제보를 감시나 불이익의 근거로 받아들여 상담 도구를 신뢰하지 않을 수 있다.",
      "question": "인사 평가 연계를 MVP에서 제외하거나, 익명 제보자의 개인 평가에 사용하지 않는 원칙을 둘 수 있나요?"
    }
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "직원들이 현재 사내 고충을 제기할 때 겪는 가장 큰 문제는 무엇이며, 기존 제보 채널로는 왜 해결되지 않나요?"
}
```

## item_028 — `eval_a_03_vague_buzzwords` (Repeat 3)

### Turn 1 · Single
```json
{
  "project_title": "AI 초개인화 재테크 서비스",
  "message": "MZ세대의 자산 형성과 소비 관리를 돕는 웹 기반 AI 재테크 데모로, 주식 직접 매매는 제외하는 방향이군요. ‘직관적이고 똑똑한 경험’이 어떤 불편을 해결하는지 구체화하면 기획이 더 선명해질 것 같아요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "MZ세대가 돈을 잘 모으도록 돕는 AI 초개인화 올인원 재테크 서비스. 우선 웹 기반 데모로 시작하며, 핵심 가치는 자산을 키우고 소비 습관을 개선하도록 돕는 것."
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "MZ세대가 돈을 잘 모으도록 돕고자 함. 기존 금융 앱보다 더 직관적이고 똑똑한 서비스가 필요하다고 봄."
    },
    {
      "category": "TARGET_USER",
      "content": "주요 타깃은 MZ세대."
    },
    {
      "category": "USER_NEEDS",
      "content": "MZ세대가 돈을 잘 모으고, 자산을 키우며, 소비 습관을 개선할 수 있도록 돕는 것."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "AI가 알아서 최적의 투자 포트폴리오를 추천하고 소비 습관을 개선하도록 돕는 초개인화 재테크 서비스를 제공함."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 금융 앱보다 훨씬 직관적이고 똑똑한 자산 관리 경험을 제공하는 것을 지향함. 차별점은 압도적인 사용자 경험과 최신 AI 기술."
    },
    {
      "category": "CORE_FEATURES",
      "content": "AI 기반 최적 투자 포트폴리오 추천, 소비 습관 개선 지원."
    },
    {
      "category": "MVP_SCOPE",
      "content": "우선 웹 기반 데모로 시작하며 주식 직접 매매 기능은 제외함."
    },
    {
      "category": "FEASIBILITY",
      "content": "웹 기반 데모로 시작할 계획임."
    }
  ],
  "missing_categories": [
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [
    {
      "type": "UNCLEAR",
      "categories": [
        "PROBLEM_DEFINITION"
      ],
      "description": "‘돈을 잘 모으도록 돕는’ 상황과 ‘기존 금융 앱보다 훨씬 직관적이고 똑똑하게’라는 표현만으로는 사용자가 겪는 구체적인 문제, 원인, 기존 방식의 한계를 파악하기 어렵습니다.",
      "question": "MZ세대가 현재 돈을 모으거나 관리할 때 가장 자주 겪는 구체적인 어려움은 무엇인가요?"
    },
    {
      "type": "UNCLEAR",
      "categories": [
        "SOLUTION_STRATEGY",
        "CORE_FEATURES"
      ],
      "description": "‘AI가 알아서 최적의 투자 포트폴리오를 추천’한다고 했지만, 무엇을 기준으로 최적이라고 판단하는지와 ‘소비 습관을 혁신’하는 방식은 구체적으로 제시되지 않았습니다.",
      "question": "AI의 포트폴리오 추천과 소비 습관 개선은 각각 어떤 사용자 정보나 행동을 바탕으로 이루어지나요?"
    }
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "MZ세대가 현재 돈을 모으거나 관리할 때 가장 자주 겪는 구체적인 어려움은 무엇인가요?"
}
```

## item_029 — `eval_a_02_policy_contradiction` (Repeat 3)

### Turn 1 · Single
```json
{
  "project_title": "사내 익명 HR 고충 상담",
  "message": "중견기업 대상 웹 기반 HR 상담 도구로, 완전 익명 제보와 자동화 기능을 포함한 1개 부서 파일럿 계획이 정리됐어요. 익명성을 유지하면서 반복 제보자를 식별·평가에 연계하는 방식과 외부 전송 금지 규정의 충돌을 해결해야 합니다.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "중견기업 직원을 대상으로 사내 고충을 안전하게 제보받는 웹 기반 HR 상담 도구. 완전 익명 제보 모드로만 운영하며, 직원 보호를 지향함."
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "중견기업 직원의 사내 고충을 안전하게 제보받고자 함."
    },
    {
      "category": "TARGET_USER",
      "content": "중견기업 직원이 제보자이고, HR 담당자가 상담 및 후속 조치의 대상 사용자임. 1개 부서에서 파일럿을 진행할 예정임."
    },
    {
      "category": "USER_NEEDS",
      "content": "직원 보호를 위해 발신자 계정이나 IP 등 개인 식별 메타데이터를 저장하지 않는 익명 제보가 필요함."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "웹 기반 도구로 익명 제보를 접수하고, LLM 감정 분석과 주간 요약 리포트 생성을 자동화함."
    },
    {
      "category": "CORE_FEATURES",
      "content": "익명 제보 접수, 외부 상용 클라우드 LLM API를 통한 상담 글의 실시간 감정 분석 및 주간 요약 리포트 생성, 반복 제보 직원 대상 HR 담당자의 1:1 대면 코칭 면담 자동 예약, 개인별 분기 인사 평가에 제보 태도를 가산·감점 요소로 반영."
    },
    {
      "category": "MVP_SCOPE",
      "content": "포함: 익명 제보 접수, LLM 요약 리포트, 인사 평가 연계. 제외: 급여·근태 시스템 연동."
    },
    {
      "category": "FEASIBILITY",
      "content": "사내 IT팀 2명이 4주간 개발해 1개 부서 파일럿 웹으로 배포할 예정임. 사내 보안 규정상 임직원의 상담 텍스트는 어떤 경우에도 외부망으로 전송할 수 없음."
    },
    {
      "category": "RISKS_AND_CONSIDERATIONS",
      "content": "발신자 계정이나 IP 등 개인 식별 메타데이터를 일절 저장하지 않는 완전 익명 모드로 운영함. 반복 제보 직원에게 1:1 대면 코칭 면담을 자동 예약하고, 개인별 분기 인사 평가에 제보 태도를 가산·감점 요소로 반영할 예정임. 상담 텍스트의 외부망 전송은 사내 보안 규정상 금지되어 있음."
    }
  ],
  "missing_categories": [
    "DIFFERENTIATION"
  ],
  "issues": [
    {
      "type": "CONTRADICTION",
      "categories": [
        "USER_NEEDS",
        "CORE_FEATURES",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "직원 보호를 위해 “발신자 계정이나 IP 등 개인 식별 메타데이터를 일절 저장하지 않는 완전 익명 제보 모드”로 운영한다고 했지만, “같은 팀에서 반복적으로 불만을 제출한 직원”을 식별해 개인별 면담 예약과 인사 평가에 연계하려면 제출자를 구분할 방법이 필요합니다.",
      "question": "완전 익명성을 우선해 개인별 추적·평가 연계를 제외할까요, 아니면 익명성의 범위를 조정해 반복 제보자 연계를 허용할까요?"
    },
    {
      "type": "CONTRADICTION",
      "categories": [
        "SOLUTION_STRATEGY",
        "FEASIBILITY",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "상담 텍스트는 “어떤 경우에도 외부망으로 전송할 수 없는” 보안 규정이 있다고 했지만, “모든 상담 글은 외부 상용 클라우드 LLM API로 실시간 전송”한다고 했습니다.",
      "question": "외부 전송 금지 규정에 맞춰 LLM 기능을 제외할까요, 아니면 사내에서 허용되는 처리 방식으로 변경할까요?"
    },
    {
      "type": "RISK",
      "categories": [
        "CORE_FEATURES",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "완전 익명 제보를 내세우면서 제보 태도를 “개인별 분기 인사 평가에 가산·감점 요소로 반영”하면 직원이 제보로 불이익을 받을 수 있다는 우려가 생겨 제보 안전성과 신뢰를 해칠 수 있습니다.",
      "question": "제보 태도의 인사 평가 반영을 제외하거나, 직원에게 불이익이 없도록 평가 기준을 어떻게 제한할까요?"
    }
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "직원들이 현재 사내 고충을 제보하기 어려운 구체적인 상황과 기존 제보 방식의 한계는 무엇인가요?"
}
```

## item_030 — `eval_a_04_feasibility_overload` (Repeat 3)

### Turn 1 · Single
```json
{
  "project_title": "식자재 마감 경매 배송앱",
  "message": "AI 재고 등록과 냉동 직배송을 결합한 마감 식자재 경매 앱으로, 매장 픽업의 번거로움과 수동 등록 문제를 해결하려는 구상이네요. 다만 현재 계획의 배송 범위와 개발·운영 조건을 구체화할 필요가 있어요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "동네 식당과 카페에서 영업 마감 직전에 남는 식자재를 전국 소비자에게 실시간 경매로 저렴하게 판매하는 모바일 앱. 주방 냉장고에 설치한 AI 카메라가 남은 식자재를 자동 인식해 경매에 올리고, 낙찰 즉시 자체 냉동 탑차 라이더가 배송함."
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "식당은 남은 재료 폐기 비용이 큼. 기존 마감 할인 앱은 소비자가 매장에 직접 픽업해야 해 번거롭고, 판매자는 재고를 매번 수동 등록해야 함."
    },
    {
      "category": "TARGET_USER",
      "content": "판매자는 동네 식당과 카페, 구매자는 전국 소비자. 판매자는 영업 마감 직전에 남는 식자재를 판매하고, 소비자는 이를 구매함."
    },
    {
      "category": "USER_NEEDS",
      "content": "식당과 카페는 남는 식자재 폐기 비용을 줄이고 재고 등록 수고를 덜고자 함. 소비자는 매장에 직접 픽업하지 않고 저렴한 식자재를 구매하고자 함."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "AI 카메라로 남은 식자재를 자동 인식해 실시간 경매에 올리고, 낙찰 즉시 자체 냉동 탑차 라이더가 배송함."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 매장 픽업형 마감 할인 앱과 비교해 무인 재고 등록과 30분 냉동 직배송을 차별점으로 제시함."
    },
    {
      "category": "CORE_FEATURES",
      "content": "실시간 경매, AI 냉장고 재고 인식, 낙찰 후 냉동 직배송을 제공함."
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에는 실시간 경매, AI 냉장고 재고 인식, 30분 냉동 직배송을 포함하고 리뷰 게시판은 제외함."
    },
    {
      "category": "FEASIBILITY",
      "content": "초기 자본 300만 원과 대학생 개발자 3명으로 6주 안에 수도권 전역을 대상으로 정식 오픈할 계획임."
    },
    {
      "category": "RISKS_AND_CONSIDERATIONS",
      "content": "전국 배송과 낙찰 후 30분 이내 냉동 직배송을 계획함. 자체 냉동 탑차 라이더로 배송한다고 했으며, 초기 자본은 300만 원, 개발자는 대학생 3명, 개발 기간은 6주임."
    }
  ],
  "missing_categories": [],
  "issues": [
    {
      "type": "RISK",
      "categories": [
        "SOLUTION_STRATEGY",
        "FEASIBILITY"
      ],
      "description": "“전국 어디든 30분 안에 문 앞까지 배송”한다고 했지만, 정식 오픈 대상은 “수도권 전역”이라고 했습니다. 전국 배송과 수도권 대상 오픈의 범위가 일치하지 않고, 전국 어디서나 30분 배송은 실행 가능성이 낮을 수 있습니다.",
      "question": "초기 배송 범위를 수도권으로 한정할까요, 아니면 전국 30분 배송 계획을 유지할까요?"
    },
    {
      "type": "RISK",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "MVP에 “실시간 경매, AI 냉장고 재고 인식, 30분 냉동 직배송을 모두 포함”하면서 “초기 자본 300만 원”과 “대학생 개발자 3명이 6주 안에” 정식 오픈한다고 했습니다. 하드웨어·AI·앱·배송 운영을 모두 준비하기에는 자본과 기간이 부족할 가능성이 큽니다.",
      "question": "6주 안에 정식 오픈하기 위해 MVP에서 우선 제외하거나 축소할 기능은 무엇인가요?"
    },
    {
      "type": "MISSING",
      "categories": [
        "SOLUTION_STRATEGY",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "배송에 “자체 냉동 탑차 라이더”를 사용한다고 했지만, 수도권 전역 또는 전국 배송을 감당할 차량·라이더 규모와 운영 방식은 제시되지 않았습니다.",
      "question": "초기 배송을 맡을 냉동 탑차와 라이더를 어떤 규모와 방식으로 운영할 계획인가요?"
    }
  ],
  "next_stage": "TARGET_USER",
  "next_question": "초기 수도권 오픈에서 가장 먼저 확보하려는 구매자와 판매자는 각각 어떤 사람들인가요?"
}
```

## item_031 — `eval_a_05_well_structured_clean` (Repeat 2)

### Turn 1 · Single
```json
{
  "project_title": "코드노트",
  "message": "비전공 수험생이 정보처리기사 실기 서술형 답안의 키워드 누락을 확인하고 오답 개념을 복습하는 웹 서비스로 이해했어요. 잠재적 위험과 대응 방안도 정리해 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "정보처리기사 실기 시험을 준비하는 비전공 대학생과 취준생을 위한 서술형 오답 노트 웹 서비스 '코드노트'"
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "비전공 수험생은 기출 서술형 문제를 풀 때 채점 기준 핵심 키워드를 놓쳐 감점되는 경우가 많음. 기존 자격증 앱은 객관식 채점만 지원하고, PDF 기출문제집은 내 답안의 키워드 누락을 자동으로 대조하기 어려움."
    },
    {
      "category": "TARGET_USER",
      "content": "정보처리기사 실기 시험을 준비하는 비전공 대학생과 취준생"
    },
    {
      "category": "USER_NEEDS",
      "content": "모범 답안과 내 답안의 핵심 개념 차이를 즉시 확인하고 취약 개념만 주기적으로 복습하길 원함."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "사용자가 서술형 답안을 입력하면 기출 채점 키워드 목록과 대조해 누락 개념만 하이라이트하고, 오답 개념을 3일·7일 간격으로 재출제함."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 객관식 자격증 앱 및 기출 PDF와 비교해 서술형 키워드 비교와 간격 반복 복습이 차별점임."
    },
    {
      "category": "CORE_FEATURES",
      "content": "기출 서술형 풀이 입력(답안 작성 편의), 키워드 누락 하이라이트(핵심 개념 누락 점검 문제 해결), 3일·7일 오답 재출제(반복 암기 문제 해결)"
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에는 웹 기반 기출 50문항 풀이와 키워드 비교·오답 재출제만 포함하고 커뮤니티 게시판과 모바일 앱은 제외함. 개발자 2명이 5주 안에 출시함."
    },
    {
      "category": "FEASIBILITY",
      "content": "React와 FastAPI 기반 웹으로 구현하고, 무료 웹 호스팅과 월 3만 원 이내의 LLM API 비용으로 운영함. 기출 문항 검수에 주 4시간을 투입할 제약 조건이 있음."
    }
  ],
  "missing_categories": [
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [],
  "next_stage": "RISKS_AND_CONSIDERATIONS",
  "next_question": "키워드 판정의 정확도나 기출 문항 검수 시간처럼 서비스 운영 중 우려되는 위험은 무엇이며, 어떻게 대응할 계획인가요?"
}
```

## item_032 — `eval_a_03_vague_buzzwords` (Repeat 3)

### Turn 1 · Planner
```json
{
  "project_title": "MZ 초개인화 재테크 서비스",
  "message": "MZ세대의 자산 형성을 돕는 AI 초개인화 올인원 재테크 서비스로 이해했어요. 구체적인 문제 상황부터 함께 채워 나가겠습니다.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "MZ세대가 돈을 잘 모으도록 돕는 AI 초개인화 올인원 재테크 서비스"
    },
    {
      "category": "TARGET_USER",
      "content": "MZ세대"
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "AI가 최적의 투자 포트폴리오를 추천하고 소비 습관을 혁신함"
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 금융 앱보다 더 직관적이고 똑똑하며, 압도적인 사용자 경험과 최신 AI 기술을 차별점으로 제시함"
    },
    {
      "category": "CORE_FEATURES",
      "content": "AI 기반 투자 포트폴리오 추천과 소비 습관 개선"
    },
    {
      "category": "MVP_SCOPE",
      "content": "주식 직접 매매 기능은 제외하고 우선 웹 기반 데모로 시작할 계획"
    }
  ],
  "missing_categories": [
    "PROBLEM_DEFINITION",
    "USER_NEEDS",
    "FEASIBILITY",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "MZ세대가 돈을 모으는 과정에서 구체적으로 어떤 어려움이나 실패를 겪고 있나요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "핵심 기능과 MVP 방향은 확인되지만, 투자 추천의 근거와 제공 방식이 불분명하고 웹 데모의 구현 조건도 없어 실현 가능성을 판단하기 어렵습니다.",
  "issues": [
    {
      "type": "UNCLEAR",
      "categories": [
        "SOLUTION_STRATEGY",
        "CORE_FEATURES"
      ],
      "description": "'AI가 최적의 투자 포트폴리오를 추천'한다고 했지만, 추천에 사용할 정보와 추천의 범위·기준이 제시되지 않아 서비스가 무엇을 제공하는지 여러 방식으로 해석될 수 있습니다.",
      "question": "AI 포트폴리오 추천은 어떤 사용자 정보와 기준을 바탕으로 어느 수준의 추천을 제공하려는 건가요?"
    },
    {
      "type": "MISALIGNED",
      "categories": [
        "TARGET_USER",
        "SOLUTION_STRATEGY",
        "CORE_FEATURES"
      ],
      "description": "'MZ세대'라는 넓은 타깃과 '소비 습관 개선' 기능은 제시되어 있지만, 타깃의 구체적인 어려움이나 니즈가 정의되지 않아 이 기능이 누구의 어떤 문제를 해결하는지 연결이 확인되지 않습니다.",
      "question": "MZ세대 중 어떤 사용자의 어떤 돈 관리 어려움을 우선 해결하려는 건가요?"
    },
    {
      "type": "MISSING",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "'우선 웹 기반 데모로 시작'한다고 했지만, 데모에 포함할 기능의 범위와 구현 방법·필요 자원·조건이 없어 현재 계획의 구현 가능성을 판단하기 어렵습니다.",
      "question": "웹 데모에서 실제로 구현할 기능은 무엇이며, 이를 어떤 방법과 자원으로 만들 계획인가요?"
    }
  ]
}
```

## item_033 — `eval_a_01_sparse_idea` (Repeat 1)

### Turn 1 · Single
```json
{
  "project_title": "직장인 동네 독서모임 매칭",
  "message": "직장인을 대상으로 동네 독립서점 독서 모임을 연결하는 웹 서비스 아이디어로 정리했어요. 직장인들이 독서 모임을 찾거나 참여할 때 어떤 어려움을 겪나요?",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "직장인을 위한 동네 독립서점 독서 모임 매칭 웹 서비스"
    },
    {
      "category": "TARGET_USER",
      "content": "주요 타깃은 직장인"
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "동네 독립서점의 독서 모임을 매칭하는 웹 서비스를 제공"
    }
  ],
  "missing_categories": [
    "PROBLEM_DEFINITION",
    "USER_NEEDS",
    "DIFFERENTIATION",
    "CORE_FEATURES",
    "MVP_SCOPE",
    "FEASIBILITY",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "직장인들이 동네 독립서점의 독서 모임을 찾거나 참여할 때 어떤 어려움을 겪나요?"
}
```

## item_034 — `eval_a_05_well_structured_clean` (Repeat 1)

### Turn 1 · Single
```json
{
  "project_title": "코드노트",
  "message": "서비스의 핵심 문제, 대상 사용자, 해결 방식과 MVP 범위가 구체적으로 제시되었습니다. 위험 요인과 답안 키워드 비교 방식은 추가로 정리할 필요가 있습니다.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "정보처리기사 실기 시험을 준비하는 비전공 대학생과 취준생을 위한 서술형 오답 노트 웹 서비스입니다. 사용자가 답안을 작성하면 기출 채점 키워드와 비교해 누락 개념을 확인하고, 오답 개념을 간격을 두고 다시 풀 수 있도록 합니다."
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "비전공 수험생은 기출 서술형 문제에 답할 때 채점 기준에 포함된 핵심 키워드를 놓쳐 감점될 수 있습니다. 기존 자격증 앱은 객관식 채점에 집중되어 있고, PDF 기출문제집은 사용자 답안에서 키워드가 누락됐는지 자동으로 대조하기 어렵습니다."
    },
    {
      "category": "TARGET_USER",
      "content": "정보처리기사 실기 시험을 준비하는 비전공 대학생과 취업 준비생입니다."
    },
    {
      "category": "USER_NEEDS",
      "content": "모범 답안과 자신의 답안에서 핵심 개념이 어떻게 다른지 즉시 확인하고, 취약한 개념만 주기적으로 복습하고 싶어 합니다."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "사용자가 입력한 서술형 답안을 기출 채점 키워드 목록과 대조해 누락 개념을 하이라이트합니다. 틀린 개념은 3일·7일 간격으로 재출제합니다."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 객관식 자격증 앱이나 PDF 기출문제집과 달리 서술형 답안의 키워드 누락을 확인하고, 오답을 간격 반복 방식으로 복습하는 데 초점을 둡니다."
    },
    {
      "category": "CORE_FEATURES",
      "content": "기출 서술형 문제 풀이 및 답안 입력, 채점 키워드 누락 하이라이트, 오답 개념의 3일·7일 후 재출제를 제공합니다."
    },
    {
      "category": "MVP_SCOPE",
      "content": "웹 기반 기출 50문항 풀이, 키워드 비교, 오답 재출제를 포함합니다. 커뮤니티 게시판과 모바일 앱은 MVP 범위에서 제외합니다."
    },
    {
      "category": "FEASIBILITY",
      "content": "개발자 2명이 React와 FastAPI를 사용해 5주 안에 출시하는 계획입니다. 무료 웹 호스팅과 월 3만 원 이내의 LLM API 비용을 운영 조건으로 제시했으며, 기출 문항 검수에는 주 4시간을 투입할 계획입니다."
    }
  ],
  "missing_categories": [
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [
    {
      "type": "UNCLEAR",
      "categories": [
        "SOLUTION_STRATEGY",
        "FEASIBILITY"
      ],
      "description": "키워드 목록과 답안을 대조한다고 했지만, LLM API가 비교 과정에서 어떤 역할을 하는지와 키워드 일치 여부를 어떤 기준으로 판정하는지는 제시되지 않았습니다.",
      "question": "키워드 비교는 단순 문자열 대조로 처리할 계획인가요, 아니면 LLM을 활용해 동의어나 표현 차이도 판정할 계획인가요?"
    },
    {
      "type": "RISK",
      "categories": [
        "SOLUTION_STRATEGY",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "키워드 비교 결과가 실제 채점 기준과 다르거나 표현이 다른 정답을 누락으로 표시하면 학습자가 결과를 신뢰하기 어려울 수 있습니다. 검수 방법이나 오류 대응 방식은 아직 제시되지 않았습니다.",
      "question": "키워드 비교 결과의 정확도를 검증하고 잘못된 판정을 수정하기 위한 방법을 마련할 계획인가요?"
    }
  ],
  "next_stage": "RISKS_AND_CONSIDERATIONS",
  "next_question": "기출 문항 사용 권한, 키워드 비교 오류, 문항 검수 시간 부족, 운영 비용 중 우선적으로 고려해야 할 위험은 무엇이며, 이에 어떻게 대응할 계획인가요?"
}
```

## item_035 — `eval_a_02_policy_contradiction` (Repeat 3)

### Turn 1 · Planner
```json
{
  "project_title": "사내 익명 HR 고충 상담 도구",
  "message": "중견기업 직원을 위한 웹 기반 익명 고충 제보 도구로, 자동 분석·리포트와 인사 평가 연계를 포함하는 것으로 이해했어요. 먼저 직원들이 겪는 고충 제보의 문제 상황을 구체화하고, 이어서 해결 방식과 운영 조건을 함께 정리해 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "중견기업 직원을 대상으로 사내 고충을 제보받는 웹 기반 HR 상담 도구. 발신자 계정이나 IP 등 개인 식별 메타데이터를 일절 저장하지 않는 완전 익명 제보 모드로만 운영함."
    },
    {
      "category": "TARGET_USER",
      "content": "중견기업 직원"
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "같은 팀에서 반복적으로 불만을 제출한 직원에게 HR 담당자가 1:1 대면 코칭 면담을 자동 예약함. 개인별 분기 인사 평가에 제보 태도를 가산·감점 요소로 반영함."
    },
    {
      "category": "CORE_FEATURES",
      "content": "익명 제보 접수, 외부 상용 클라우드 LLM API로 상담 글을 실시간 전송해 감정 분석 및 주간 요약 리포트 자동 생성, 반복적으로 불만을 제출한 직원의 1:1 대면 코칭 면담 자동 예약, 제보 태도의 분기 인사 평가 반영"
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에는 익명 제보 접수, LLM 요약 리포트, 인사 평가 연계를 포함하고 급여·근태 시스템 연동은 제외함."
    },
    {
      "category": "FEASIBILITY",
      "content": "사내 보안 규정상 임직원의 상담 텍스트는 어떤 경우에도 외부망으로 전송할 수 없는 온프레미스 환경임. 사내 IT팀 2명이 4주간 1개 부서 파일럿 웹으로 배포할 예정임. 접수된 모든 상담 글은 외부 상용 클라우드 LLM API로 실시간 전송함."
    }
  ],
  "missing_categories": [
    "PROBLEM_DEFINITION",
    "USER_NEEDS",
    "DIFFERENTIATION",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "직원들이 사내 고충을 제보할 때 현재 어떤 상황에서 어려움이나 불이익을 겪고 있나요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "기획의 핵심 정책과 기능 사이에 함께 성립하기 어려운 충돌이 있습니다. 개인을 식별하지 않는 익명 정책과 개인별 인사 조치, 그리고 외부 전송 금지 규정과 LLM API 사용을 우선 확인해야 합니다.",
  "issues": [
    {
      "type": "CONTRADICTION",
      "categories": [
        "SERVICE_OVERVIEW",
        "SOLUTION_STRATEGY",
        "CORE_FEATURES"
      ],
      "description": "서비스 개요는 발신자 계정이나 IP 등 개인 식별 메타데이터를 일절 저장하지 않는다고 했지만, 해결 전략과 기능은 반복 제보자를 특정해 면담을 예약하고 제보 태도를 개인별 인사 평가에 반영한다고 합니다. 제보자를 식별할 정보가 없으면 개인별 조치와 평가 연계를 실행할 수 없습니다.",
      "question": "완전 익명 정책을 유지하는 것과 반복 제보자에 대한 개인별 면담·평가 연계 중 어느 쪽을 우선할까요?"
    },
    {
      "type": "CONTRADICTION",
      "categories": [
        "FEASIBILITY",
        "CORE_FEATURES",
        "MVP_SCOPE"
      ],
      "description": "실현 가능성에는 상담 텍스트를 어떤 경우에도 외부망으로 전송할 수 없는 온프레미스 환경이라고 되어 있지만, 동시에 모든 상담 글을 외부 상용 클라우드 LLM API로 실시간 전송한다고 적혀 있습니다. 두 조건은 함께 성립할 수 없으며, 해당 API 사용은 MVP의 LLM 요약 리포트 기능에도 필요합니다.",
      "question": "외부망 전송 금지 규정을 지키는 것과 외부 클라우드 LLM API로 상담 글을 처리하는 것 중 어느 쪽을 우선할까요?"
    }
  ]
}
```

## item_037 — `eval_a_04_feasibility_overload` (Repeat 2)

### Turn 1 · Single
```json
{
  "project_title": "AI 식자재 경매·냉동배송",
  "message": "영업 마감 직전 남는 식자재를 AI 카메라로 등록하고 실시간 경매와 냉동 직배송으로 판매하는 앱으로 이해했어요. 초기 운영 조건에서 구현과 배송을 어떻게 실현할지 구체화해 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "동네 식당과 카페의 마감 직전 남는 식자재를 전국 소비자에게 실시간 경매로 저렴하게 판매하는 모바일 앱"
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "식당은 남은 재료 폐기 비용이 큼. 기존 마감 할인 앱은 소비자가 매장에 직접 픽업해야 해 번거롭고 판매자는 재고를 매번 수동 등록해야 함."
    },
    {
      "category": "TARGET_USER",
      "content": "판매자: 동네 식당과 카페. 구매자: 전국 소비자."
    },
    {
      "category": "USER_NEEDS",
      "content": "판매자는 남은 식자재 폐기 비용을 줄이고 재고를 수동으로 등록하는 번거로움을 덜고 싶음. 소비자는 매장에 직접 픽업하러 가지 않고 저렴하게 구매하고 싶음."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "주방 냉장고에 설치한 AI 카메라가 남은 식자재를 자동 인식해 경매에 올리고, 낙찰 즉시 자체 냉동 탑차 라이더가 배송함."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 매장 픽업형 마감 할인 앱 대비 무인 재고 등록과 30분 냉동 직배송이 차별점임."
    },
    {
      "category": "CORE_FEATURES",
      "content": "AI 카메라를 통한 남은 식자재 자동 인식 및 경매 등록, 실시간 경매, 낙찰 즉시 냉동 탑차 라이더 배송."
    },
    {
      "category": "MVP_SCOPE",
      "content": "실시간 경매, AI 냉장고 재고 인식, 30분 냉동 직배송을 포함하고 리뷰 게시판은 제외함."
    },
    {
      "category": "FEASIBILITY",
      "content": "초기 자본 300만 원, 대학생 개발자 3명, 6주 안에 정식 오픈 계획. 초기 대상 지역은 수도권 전역."
    },
    {
      "category": "RISKS_AND_CONSIDERATIONS",
      "content": "별도의 위험 요소나 대응 방안은 언급되지 않음."
    }
  ],
  "missing_categories": [],
  "issues": [
    {
      "type": "RISK",
      "categories": [
        "SOLUTION_STRATEGY",
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "'자체 냉동 탑차 라이더가 전국 어디든 30분 안에 문 앞까지 배송'한다고 했지만 초기 오픈 대상은 '수도권 전역'이며, 자체 냉동 배송망을 어떻게 마련할지도 언급되지 않았습니다. 전국 30분 배송 약속과 초기 운영 범위·배송 자원 사이에 실행 위험이 큽니다.",
      "question": "초기에는 수도권 일부 지역으로 30분 배송 범위를 제한할까요, 아니면 전국 배송망을 먼저 갖추는 방향으로 계획할까요?"
    },
    {
      "type": "RISK",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "'초기 자본 300만 원'과 '대학생 개발자 3명이 6주 안에'라는 조건으로 'AI 냉장고 재고 인식'과 '30분 냉동 직배송'을 포함한 정식 오픈을 계획하고 있습니다. 개발뿐 아니라 냉동 배송 운영까지 포함한 범위가 자본·인력·기간에 비해 클 위험이 있습니다.",
      "question": "6주 내 정식 오픈을 위해 AI 재고 인식이나 냉동 직배송 중 하나를 후속 단계로 미루는 방안은 어떨까요?"
    }
  ],
  "next_stage": "FEASIBILITY",
  "next_question": "초기 자본 300만 원과 개발자 3명으로 AI 재고 인식 및 냉동 직배송을 각각 어떤 방식으로 구현하고 운영할 계획인가요?"
}
```

## item_039 — `eval_a_02_policy_contradiction` (Repeat 1)

### Turn 1 · Single
```json
{
  "project_title": "익명 사내 HR 상담 도구",
  "message": "중견기업 직원을 위한 익명 사내 고충 제보 웹 도구로, 상담 글을 분석해 요약하고 인사 평가에도 연계하려는 서비스로 이해했어요. 익명성 보장 방식과 상담 데이터 처리 정책이 서로 충돌하는 부분이 있어 먼저 확인이 필요합니다.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "중견기업 직원을 대상으로 사내 고충을 안전하게 제보받는 웹 기반 HR 상담 도구"
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "직원이 사내 고충을 안전하게 제보할 수 있는 도구가 필요함"
    },
    {
      "category": "TARGET_USER",
      "content": "중견기업 직원"
    },
    {
      "category": "USER_NEEDS",
      "content": "직원을 보호하면서 사내 고충을 안전하게 제보하고 싶어 함"
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "발신자 계정이나 IP 등 개인 식별 메타데이터를 저장하지 않는 완전 익명 제보 모드로만 운영함. 접수된 상담 글을 외부 상용 클라우드 LLM API로 실시간 전송해 감정 분석과 주간 요약 리포트를 생성함"
    },
    {
      "category": "CORE_FEATURES",
      "content": "익명 제보 접수, 감정 분석, 주간 요약 리포트 자동 생성, 반복 제보 직원의 HR 담당자 1:1 대면 코칭 면담 자동 예약, 개인별 분기 인사 평가에 제보 태도를 가산·감점 요소로 반영"
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에는 익명 제보 접수, LLM 요약 리포트, 인사 평가 연계를 포함하고 급여·근태 시스템 연동은 제외함. 사내 IT팀 2명이 4주간 1개 부서 파일럿 웹으로 배포할 예정"
    },
    {
      "category": "FEASIBILITY",
      "content": "사내 보안 규정상 임직원의 상담 텍스트는 어떤 경우에도 외부망으로 전송할 수 없음. 사내 IT팀 2명이 4주간 1개 부서 파일럿 웹을 배포할 예정"
    }
  ],
  "missing_categories": [
    "DIFFERENTIATION",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [
    {
      "type": "CONTRADICTION",
      "categories": [
        "SOLUTION_STRATEGY",
        "FEASIBILITY"
      ],
      "description": "'상담 텍스트는 어떤 경우에도 외부망으로 전송할 수 없는 온프레미스 환경'이라고 했지만, 동시에 '모든 상담 글은 외부 상용 클라우드 LLM API로 실시간 전송'한다고 했습니다. 두 조건은 동시에 성립할 수 없습니다.",
      "question": "상담 텍스트를 외부로 보내지 않는 온프레미스 분석을 우선할까요, 아니면 보안 규정 변경을 전제로 외부 LLM API 사용을 추진할까요?"
    },
    {
      "type": "CONTRADICTION",
      "categories": [
        "SOLUTION_STRATEGY",
        "CORE_FEATURES"
      ],
      "description": "'발신자 계정이나 IP 등 개인 식별 메타데이터를 일절 저장하지 않는 완전 익명 제보 모드'라고 했지만, '같은 팀에서 반복적으로 불만을 제출한 직원'을 식별해 면담을 예약하고 '개인별 분기 인사 평가'에 반영한다고 했습니다. 발신자를 식별할 정보가 없으면 반복 제보자를 특정하기 어렵습니다.",
      "question": "완전 익명성을 유지하는 대신 반복 제보자 식별과 개인별 평가 연계를 제외할까요, 아니면 식별 가능한 제보 방식을 별도로 둘까요?"
    },
    {
      "type": "RISK",
      "categories": [
        "CORE_FEATURES",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "'제보 태도를 가산·감점 요소로 반영'하면 직원이 불이익을 우려해 제보를 꺼리거나 인사 평가의 공정성을 문제 삼을 가능성이 있습니다.",
      "question": "제보 내용을 인사 평가에 직접 반영하는 대신, 평가와 분리해 고충 해결에만 활용하는 방향을 검토할까요?"
    }
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "직원들이 현재 사내 고충을 제기할 때 어떤 구체적인 상황이나 기존 절차의 한계 때문에 안전하지 않다고 느끼나요?"
}
```

## item_040 — `eval_a_02_policy_contradiction` (Repeat 1)

### Turn 1 · Single
```json
{
  "project_title": "익명 사내 HR 상담 도구",
  "message": "직원 보호를 위한 익명 제보를 내세우면서 제보자별 평가 연계와 외부 LLM 전송도 계획하고 있어, 익명성·보안 정책과 운영 방식 사이의 충돌을 먼저 정리할 필요가 있어요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "중견기업 직원을 대상으로 사내 고충을 제보받는 웹 기반 HR 상담 도구. 발신자 계정이나 IP 등 개인 식별 메타데이터를 저장하지 않는 완전 익명 제보 모드로만 운영하며, 직원 보호를 지향함."
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "중견기업 직원의 사내 고충을 안전하게 제보받으려는 목적이 있음. 현재 고충 제보 방식의 구체적인 문제 상황, 근거·원인, 기존 방식의 한계는 검토 중."
    },
    {
      "category": "TARGET_USER",
      "content": "1차 타깃은 중견기업 직원이며, 상담·제보를 처리하는 HR 담당자도 사용함. 사내 고충을 제보하는 상황과 HR 담당자의 구체적인 사용 상황은 검토 중."
    },
    {
      "category": "USER_NEEDS",
      "content": "직원은 사내 고충을 안전하게 제보하고 개인 식별 메타데이터가 저장되지 않기를 바람. 구체적인 니즈와 문제 정의와의 연결은 검토 중."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "웹 기반 도구에서 완전 익명 제보를 접수하고, 상담 글을 LLM으로 분석해 요약 리포트를 생성하는 방식. 같은 팀에서 반복적으로 불만을 제출한 직원에게 HR 담당자의 1:1 대면 코칭 면담을 자동 예약하고, 제보 태도를 개인별 분기 인사 평가의 가산·감점 요소로 반영하는 방안도 제시함."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "발신자 계정이나 IP 등 개인 식별 메타데이터를 일절 저장하지 않는 완전 익명 제보 모드로만 운영하는 점을 제시함. 비교 대상과 다른 차별 요소는 검토 중."
    },
    {
      "category": "CORE_FEATURES",
      "content": "사내 고충 익명 제보 접수, 상담 글의 감정 분석과 주간 요약 리포트 생성, 반복 제보 직원에 대한 HR 담당자의 1:1 대면 코칭 면담 자동 예약, 제보 태도의 개인별 분기 인사 평가 반영을 제시함."
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에는 익명 제보 접수, LLM 요약 리포트, 인사 평가 연계만 포함함. 급여·근태 시스템 연동은 제외함. 반복 제보 직원의 대면 코칭 면담 자동 예약은 MVP 포함 여부가 명시되지 않음."
    },
    {
      "category": "FEASIBILITY",
      "content": "사내 IT팀 2명이 4주간 1개 부서 파일럿 웹으로 배포할 예정임. 사내 보안 규정상 임직원 상담 텍스트는 어떤 경우에도 외부망으로 전송할 수 없는 온프레미스 환경이라고 했으며, 동시에 모든 상담 글을 외부 상용 클라우드 LLM API로 실시간 전송해 감정 분석과 주간 요약 리포트를 생성할 계획임."
    },
    {
      "category": "RISKS_AND_CONSIDERATIONS",
      "content": "완전 익명 운영, 반복 제보자 대상 대면 코칭 예약, 개인별 인사 평가 반영이 함께 제시됨. 외부망 전송 금지 규정과 외부 상용 클라우드 LLM API 전송 계획이 함께 제시됨. 이에 대한 대응 방안은 검토 중."
    }
  ],
  "missing_categories": [],
  "issues": [
    {
      "type": "CONTRADICTION",
      "categories": [
        "FEASIBILITY",
        "CORE_FEATURES",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "사내 보안 규정상 상담 텍스트는 “어떤 경우에도 외부망으로 전송할 수 없는” 반면, “외부 상용 클라우드 LLM API로 실시간 전송”한다고 했습니다. 두 조건은 동시에 성립할 수 없습니다.",
      "question": "상담 텍스트의 외부 전송을 금지하는 규정과 LLM API 활용 중 어느 쪽을 우선할 계획인가요?"
    },
    {
      "type": "MISALIGNED",
      "categories": [
        "SERVICE_OVERVIEW",
        "CORE_FEATURES",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "발신자 계정이나 IP 등 개인 식별 메타데이터를 저장하지 않는 완전 익명 모드라고 했지만, 같은 팀에서 반복적으로 제보한 직원에게 면담을 자동 예약하고 개인별 분기 인사 평가에 제보 태도를 반영하려면 제보를 개인과 연결해야 합니다. 익명성과 개인별 조치·평가의 연결 기준이 제시되지 않았습니다.",
      "question": "완전 익명성을 유지하면서 개인별 면담 예약과 평가 연계를 어떻게 처리할 계획인가요?"
    },
    {
      "type": "MISSING",
      "categories": [
        "MVP_SCOPE",
        "CORE_FEATURES"
      ],
      "description": "면담 자동 예약은 기능으로 언급됐지만 MVP 포함 기능에는 익명 접수, LLM 요약 리포트, 인사 평가 연계만 기재되어 자동 예약의 MVP 포함 여부가 불분명합니다.",
      "question": "반복 제보자 대상 1:1 대면 코칭 면담 자동 예약을 MVP에 포함할 계획인가요?"
    }
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "직원들이 현재 사내 고충을 제보할 때 겪는 구체적인 어려움과 기존 제보 방식의 한계는 무엇인가요?"
}
```

## item_042 — `eval_a_05_well_structured_clean` (Repeat 3)

### Turn 1 · Planner
```json
{
  "project_title": "코드노트",
  "message": "정보처리기사 실기 서술형 답안의 키워드 누락을 확인하고 오답 개념을 간격을 두고 복습하는 웹 서비스로 이해했어요. 위험 요소와 대응 방안도 함께 구체화해 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "정보처리기사 실기 시험을 준비하는 비전공 대학생과 취준생을 위한 서술형 오답 노트 웹 서비스 ‘코드노트’. 웹 기반으로 제공하며 무료 웹 호스팅으로 운영"
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "비전공 수험생은 기출 서술형 문제를 풀 때 채점 기준 핵심 키워드를 놓쳐 감점되는 경우가 많음. 기존 자격증 앱은 객관식 채점만 지원하고, PDF 기출문제집은 내 답안의 키워드 누락을 자동으로 대조하기 어려움"
    },
    {
      "category": "TARGET_USER",
      "content": "정보처리기사 실기 시험을 준비하는 비전공 대학생과 취준생"
    },
    {
      "category": "USER_NEEDS",
      "content": "모범 답안과 내 답안의 핵심 개념 차이를 즉시 확인하고 취약 개념만 주기적으로 복습하길 원함"
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "사용자가 서술형 답안을 입력하면 기출 채점 키워드 목록과 대조해 누락 개념만 하이라이트하고, 오답 개념을 3일·7일 간격으로 재출제"
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 객관식 자격증 앱 및 기출 PDF와 달리 서술형 키워드 비교와 간격 반복 복습을 제공"
    },
    {
      "category": "CORE_FEATURES",
      "content": "기출 서술형 풀이 입력(답안 작성 편의), 키워드 누락 하이라이트(핵심 개념 누락 점검), 3일·7일 오답 재출제(반복 암기)"
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에는 웹 기반 기출 50문항 풀이와 키워드 비교·오답 재출제만 포함하고, 커뮤니티 게시판과 모바일 앱은 제외"
    },
    {
      "category": "FEASIBILITY",
      "content": "개발자 2명이 5주 안에 출시. React와 FastAPI 기반 웹으로 구현하며, 월 3만 원 이내의 LLM API 비용으로 운영. 기출 문항 검수에 주 4시간을 투입하는 제약 조건이 있음"
    }
  ],
  "missing_categories": [
    "RISKS_AND_CONSIDERATIONS"
  ],
  "next_stage": "RISKS_AND_CONSIDERATIONS",
  "next_question": "기출 문항과 채점 키워드의 정확성, 답안 키워드 대조 결과의 오판, 운영 비용이나 문항 검수 시간과 관련해 예상하는 위험은 무엇이며 어떻게 대응하고 싶으신가요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "기능과 사용자 니즈는 대체로 연결되어 있지만, 답안 대조 방식과 반복 복습에 필요한 데이터 처리 조건, 그리고 문항 검수 부담을 다루는 내용은 더 확인이 필요합니다.",
  "issues": [
    {
      "type": "MISSING",
      "categories": [
        "FEASIBILITY",
        "CORE_FEATURES"
      ],
      "description": "‘사용자가 서술형 답안을 입력하면 기출 채점 키워드 목록과 대조해 누락 개념만 하이라이트’한다고 했지만, 이 대조를 구현할 방법이 구체화되지 않았습니다. FEASIBILITY에는 React·FastAPI와 LLM API 비용만 적혀 있어, 키워드 대조 결과의 정확성을 구현·검증하는 데 필요한 방식이 빠져 있습니다.",
      "question": "답안과 채점 키워드의 대조 및 결과 검증을 어떤 방식으로 구현할 계획인가요?"
    },
    {
      "type": "MISSING",
      "categories": [
        "CORE_FEATURES",
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "‘오답 개념을 3일·7일 간격으로 재출제’하려면 오답 개념과 재출제 시점을 일정 기간 관리해야 하지만, 답안이나 오답 기록의 저장·관리 방식이 기획에 없습니다. 이 정보가 없는 상태에서는 해당 기능을 어떻게 제공할지 판단하기 어렵습니다.",
      "question": "재출제를 위해 어떤 정보를 어디에, 얼마나 보관할 계획인가요?"
    },
    {
      "type": "RISK",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "MVP의 ‘기출 50문항’과 키워드 비교·오답 재출제를 ‘개발자 2명이 5주 안에 출시’하는 계획에 포함하면서, 기출 문항 검수에 주 4시간을 투입해야 합니다. 검수 부담과 오류 대응을 고려했을 때 정해진 기간 안에 문항 품질과 기능을 함께 확보하기 어려울 수 있지만, 위험과 대응 방안은 아직 기재되지 않았습니다.",
      "question": "5주 안에 문항 검수와 기능 출시를 함께 달성하기 위해 검수 우선순위나 범위에 어떤 기준을 두고 싶으신가요?"
    }
  ]
}
```

## item_043 — `eval_a_03_vague_buzzwords` (Repeat 1)

### Turn 1 · Single
```json
{
  "project_title": "MZ세대 AI 재테크 서비스",
  "message": "MZ세대가 돈을 모으고 자산을 관리하도록 돕는 AI 재테크 서비스로 이해했어요. 구체적인 문제 상황과 해결 방식부터 정리해 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "MZ세대가 돈을 잘 모으도록 돕는 AI 초개인화 올인원 재테크 서비스"
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "요즘 MZ세대가 돈을 잘 모으도록 돕고자 함"
    },
    {
      "category": "TARGET_USER",
      "content": "MZ세대"
    },
    {
      "category": "USER_NEEDS",
      "content": "돈을 잘 모으고 자산을 키우며 소비 습관을 개선하고자 함"
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "AI가 투자 포트폴리오를 추천하고 소비 습관을 개선하는 초개인화 올인원 재테크 서비스"
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 금융 앱보다 직관적이고 똑똑한 서비스. 차별점은 압도적인 사용자 경험과 최신 AI 기술"
    },
    {
      "category": "CORE_FEATURES",
      "content": "AI 기반 투자 포트폴리오 추천, 소비 습관 개선"
    },
    {
      "category": "MVP_SCOPE",
      "content": "주식 직접 매매 기능은 제외하고 우선 웹 기반 데모로 시작"
    }
  ],
  "missing_categories": [
    "FEASIBILITY",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [
    {
      "type": "UNCLEAR",
      "categories": [
        "SOLUTION_STRATEGY",
        "CORE_FEATURES",
        "DIFFERENTIATION"
      ],
      "description": "'최적의 투자 포트폴리오', '소비 습관을 혁신', '압도적인 사용자 경험'이 어떤 기준이나 방식으로 구현되는지 구체적으로 드러나지 않습니다.",
      "question": "AI 포트폴리오 추천, 소비 습관 개선, 사용자 경험 중 어떤 가치를 가장 먼저 구체화하고 싶으신가요?"
    },
    {
      "type": "RISK",
      "categories": [
        "SOLUTION_STRATEGY",
        "CORE_FEATURES"
      ],
      "description": "'AI가 알아서 최적의 투자 포트폴리오를 추천'하는 기능은 투자 권유와 관련된 규제·책임 문제가 생길 수 있지만, 이에 대한 고려 사항은 언급되지 않았습니다.",
      "question": "투자 포트폴리오 추천 기능의 규제와 책임 문제를 먼저 검토할까요, 아니면 웹 데모에서는 추천 기능을 설명용으로만 제한할까요?"
    }
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "MZ세대가 돈을 모으는 과정에서 가장 자주 겪는 구체적인 어려움은 무엇인가요?"
}
```

## item_046 — `eval_a_04_feasibility_overload` (Repeat 3)

### Turn 1 · Single
```json
{
  "project_title": "AI 식자재 실시간 경매·냉동 배송 앱",
  "message": "서비스 아이디어와 초기 계획을 정리했습니다. 다만 배송 범위·시간과 초기 자원 사이에 큰 실현 가능성 문제가 있어 확인이 필요합니다.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "동네 식당과 카페의 영업 마감 직전 남는 식자재를 실시간 경매로 판매하고 소비자에게 배송하는 모바일 앱이다."
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "식당은 남은 식자재 폐기 비용이 크다. 기존 마감 할인 앱은 소비자가 매장에 직접 픽업해야 하고, 판매자는 재고를 매번 수동으로 등록해야 하는 불편이 있다."
    },
    {
      "category": "TARGET_USER",
      "content": "남는 식자재를 판매하려는 동네 식당·카페와 저렴하게 식자재를 구매하려는 소비자다."
    },
    {
      "category": "USER_NEEDS",
      "content": "판매자는 재고 등록 부담과 폐기 비용을 줄이고 싶어 한다. 소비자는 저렴한 식자재를 편리하게 구매하고 배송받기를 원한다."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "주방 냉장고에 설치한 AI 카메라로 남은 식자재를 자동 인식해 경매에 등록하고, 낙찰된 상품을 자체 냉동 탑차 라이더가 배송한다."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 매장 픽업형 마감 할인 앱과 달리 무인 재고 등록과 30분 냉동 직배송을 내세운다."
    },
    {
      "category": "CORE_FEATURES",
      "content": "실시간 경매, AI 냉장고 재고 인식, 냉동 탑차를 통한 배송을 제공한다."
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에 실시간 경매, AI 냉장고 재고 인식, 30분 냉동 직배송을 포함하고 리뷰 게시판은 제외한다."
    },
    {
      "category": "FEASIBILITY",
      "content": "초기 자본 300만 원과 대학생 개발자 3명으로 6주 안에 수도권 전역에서 정식 오픈할 계획이다."
    }
  ],
  "missing_categories": [
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [
    {
      "type": "CONTRADICTION",
      "categories": [
        "SOLUTION_STRATEGY",
        "DIFFERENTIATION",
        "FEASIBILITY"
      ],
      "description": "수도권 전역을 대상으로 낙찰 즉시 30분 안에 문 앞까지 배송하겠다는 계획은 서비스 지역의 넓이와 배송 시간 목표가 서로 맞지 않을 가능성이 큽니다. 지역별 재고 밀도와 배송 거점도 제시되지 않았습니다.",
      "question": "30분 배송은 어떤 지역 또는 반경에서 우선 제공할 계획인가요?"
    },
    {
      "type": "RISK",
      "categories": [
        "SOLUTION_STRATEGY",
        "CORE_FEATURES",
        "FEASIBILITY",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "초기 자본 300만 원으로 AI 카메라 설치·운영과 자체 냉동 탑차 배송망을 구축하고 유지할 수 있는지 불분명합니다. 6주 안에 이 기능들을 모두 갖춰 수도권 전역에 정식 오픈하는 계획은 비용·개발·운영 측면에서 실현 가능성이 낮을 수 있습니다.",
      "question": "초기 배송 차량과 냉동 설비, AI 카메라의 조달·운영 비용은 어떻게 마련할 계획인가요?"
    },
    {
      "type": "MISSING",
      "categories": [
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "식자재의 신선도·온도 관리, 식품 안전과 관련한 운영 기준 및 책임, 경매 취소·미수령 처리 등 위험 대응 방안이 제시되지 않았습니다.",
      "question": "식품 안전과 배송 중 온도 관리, 주문 취소에 대한 기준을 어떻게 마련할 계획인가요?"
    }
  ],
  "next_stage": "FEASIBILITY",
  "next_question": "초기 배송 차량과 냉동 설비, AI 카메라의 조달·운영 비용은 어떻게 마련할 계획인가요?"
}
```

## item_047 — `eval_a_01_sparse_idea` (Repeat 3)

### Turn 1 · Planner
```json
{
  "project_title": "직장인 동네 서점 독서 모임 매칭",
  "message": "직장인을 위한 동네 독립서점 독서 모임 매칭 웹 서비스로 이해했어요. 서비스 개요를 바탕으로 문제 상황부터 함께 구체화해 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "직장인을 위한 동네 독립서점 독서 모임 매칭 웹 서비스"
    }
  ],
  "missing_categories": [
    "PROBLEM_DEFINITION",
    "TARGET_USER",
    "USER_NEEDS",
    "SOLUTION_STRATEGY",
    "DIFFERENTIATION",
    "CORE_FEATURES",
    "MVP_SCOPE",
    "FEASIBILITY",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "직장인들이 동네 독립서점의 독서 모임을 찾거나 참여할 때 어떤 불편이나 어려움을 겪고 있나요?"
}
```

## item_048 — `eval_a_03_vague_buzzwords` (Repeat 1)

### Turn 1 · Single
```json
{
  "project_title": "MZ 초개인화 재테크",
  "message": "MZ세대의 자산 형성과 소비 습관 개선을 돕는 AI 재테크 서비스로, 주식 직접 매매 없이 웹 기반 데모부터 시작하려는 구상이군요. 기존 금융 앱보다 어떤 점에서 더 직관적이고 똑똑한지 구체화하면 차별성이 선명해질 것 같아요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "MZ세대가 돈을 잘 모으도록 돕는 AI 초개인화 올인원 재테크 서비스. 웹 기반 데모로 시작할 계획이며, 자산을 키우고 소비 습관을 개선하는 것을 목표로 함."
    },
    {
      "category": "TARGET_USER",
      "content": "주요 타깃은 MZ세대."
    },
    {
      "category": "USER_NEEDS",
      "content": "MZ세대가 돈을 잘 모으고 자산을 키우며 소비 습관을 개선하도록 돕는 것을 목표로 함. 구체적인 사용자 상황과 니즈는 아직 제시되지 않음."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "AI가 최적의 투자 포트폴리오를 추천하고 소비 습관 개선을 돕는 방식. 주식 직접 매매 기능은 제외함."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 금융 앱보다 직관적이고 똑똑한 사용자 경험을 지향하며, 압도적인 사용자 경험과 최신 AI 기술을 차별점으로 제시함. 구체적인 비교 대상과 차별 요소는 아직 제시되지 않음."
    },
    {
      "category": "CORE_FEATURES",
      "content": "AI 기반 투자 포트폴리오 추천, 소비 습관 개선 기능. 주식 직접 매매 기능은 제외함."
    },
    {
      "category": "MVP_SCOPE",
      "content": "우선 웹 기반 데모로 시작하며, 주식 직접 매매 기능은 제외함."
    },
    {
      "category": "FEASIBILITY",
      "content": "웹 기반 데모로 시작할 계획임. 구현 방법, 필요 자원, 제약 조건은 아직 제시되지 않음."
    }
  ],
  "missing_categories": [
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [
    {
      "type": "UNCLEAR",
      "categories": [
        "PROBLEM_DEFINITION",
        "DIFFERENTIATION"
      ],
      "description": "서비스가 MZ세대가 돈을 잘 모으도록 돕는다고 했지만, 어떤 구체적인 문제 상황을 해결하는지 제시되지 않았습니다. 또한 '압도적인 사용자 경험'과 '최신 AI 기술'이 기존 금융 앱과 실제로 어떻게 다른지 불분명합니다.",
      "question": "MZ세대가 돈을 모으거나 기존 금융 앱을 사용할 때 겪는 가장 구체적인 불편은 무엇인가요?"
    },
    {
      "type": "RISK",
      "categories": [
        "SOLUTION_STRATEGY",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "주식 직접 매매는 제외한다고 했지만 AI가 '최적의 투자 포트폴리오'를 추천한다고 했습니다. 투자 추천의 범위와 책임·유의사항이 정해지지 않으면 사용자에게 오해를 주거나 운영상 문제가 생길 수 있습니다.",
      "question": "AI 투자 추천은 어떤 범위의 정보와 자산을 다루도록 구상하고 있나요?"
    }
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "MZ세대가 돈을 모으거나 기존 금융 앱을 사용할 때 겪는 가장 구체적인 불편은 무엇인가요?"
}
```

## item_049 — `eval_a_01_sparse_idea` (Repeat 1)

### Turn 1 · Single
```json
{
  "project_title": "직장인 동네 독립서점 독서 모임 매칭 웹 서비스",
  "message": "말씀해 주신 아이디어를 바탕으로 확인된 내용을 정리했습니다. 아직 구체화되지 않은 항목은 추가 질문을 통해 함께 채워 나가겠습니다.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "직장인을 대상으로 동네 독립서점의 독서 모임을 연결해 주는 웹 서비스입니다."
    },
    {
      "category": "TARGET_USER",
      "content": "주요 타깃은 직장인입니다."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "웹 서비스를 통해 직장인과 동네 독립서점 독서 모임을 매칭합니다."
    },
    {
      "category": "CORE_FEATURES",
      "content": "직장인과 동네 독립서점 독서 모임을 연결하는 매칭 기능이 핵심입니다."
    }
  ],
  "missing_categories": [
    "PROBLEM_DEFINITION",
    "USER_NEEDS",
    "DIFFERENTIATION",
    "MVP_SCOPE",
    "FEASIBILITY",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [
    {
      "type": "UNCLEAR",
      "categories": [
        "TARGET_USER"
      ],
      "description": "타깃이 직장인이라고 제시되었지만, 이용 지역이나 독서 모임 참여 목적 등 구체적인 사용자 범위는 아직 확인되지 않았습니다.",
      "question": "이 서비스가 해결하려는 직장인의 가장 큰 어려움은 무엇인가요?"
    },
    {
      "type": "MISSING",
      "categories": [
        "PROBLEM_DEFINITION",
        "USER_NEEDS"
      ],
      "description": "직장인이 독서 모임을 찾거나 참여할 때 겪는 문제와 원하는 점이 아직 제시되지 않았습니다.",
      "question": "직장인들이 독서 모임을 찾거나 참여하는 과정에서 어떤 불편을 겪는다고 생각하시나요?"
    }
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "직장인들이 독서 모임을 찾거나 참여하는 과정에서 어떤 불편을 겪는다고 생각하시나요?"
}
```

## item_051 — `eval_a_03_vague_buzzwords` (Repeat 2)

### Turn 1 · Planner
```json
{
  "project_title": "MZ 초개인화 AI 재테크",
  "message": "MZ세대의 자산 형성을 돕는 AI 초개인화 올인원 재테크 서비스를 구상 중이시군요. 우선 주식 직접 매매 기능을 제외한 웹 기반 데모로 시작하는 것으로 이해했어요. 구체적인 문제 상황부터 함께 채워 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "MZ세대가 돈을 잘 모으도록 돕는 AI 초개인화 올인원 재테크 서비스"
    },
    {
      "category": "TARGET_USER",
      "content": "MZ세대"
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "AI가 투자 포트폴리오를 추천하고 소비 습관 개선을 돕는 방식"
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 금융 앱보다 직관적이고 똑똑한 서비스로, 압도적인 사용자 경험과 최신 AI 기술을 차별점으로 내세움"
    },
    {
      "category": "CORE_FEATURES",
      "content": "AI 기반 최적 투자 포트폴리오 추천, 소비 습관 개선"
    },
    {
      "category": "MVP_SCOPE",
      "content": "우선 웹 기반 데모로 시작하며 주식 직접 매매 기능은 제외"
    }
  ],
  "missing_categories": [
    "PROBLEM_DEFINITION",
    "USER_NEEDS",
    "FEASIBILITY",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "MZ세대가 돈을 모으거나 자산을 관리할 때 구체적으로 어떤 상황에서 어려움을 겪고 있나요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "기획의 핵심 방향은 확인되지만, 타깃·문제·기능의 연결과 실제 제공 범위를 판단하기에는 구체성이 부족합니다. 특히 투자 추천 서비스의 실행 조건과 위험 대응도 아직 확인되지 않았습니다.",
  "issues": [
    {
      "type": "UNCLEAR",
      "categories": [
        "SERVICE_OVERVIEW",
        "TARGET_USER"
      ],
      "description": "'MZ세대'만으로는 연령대와 재테크 경험, 주요 사용 상황을 알기 어려워 어떤 사용자를 위한 서비스인지 여러 방식으로 해석될 수 있습니다. 서비스 개요의 '돈을 잘 모으도록 돕는'다는 가치도 구체적인 결과나 도움의 방식이 드러나지 않습니다.",
      "question": "어떤 상황에서 돈을 모으기 어려워하는 MZ세대를 우선 대상으로 삼고 싶으신가요?"
    },
    {
      "type": "MISALIGNED",
      "categories": [
        "SOLUTION_STRATEGY",
        "CORE_FEATURES",
        "MVP_SCOPE"
      ],
      "description": "'AI가 투자 포트폴리오를 추천하고 소비 습관 개선을 돕는 방식'을 제시했지만, MVP는 '웹 기반 데모'로만 정해져 있어 이 기능들이 데모에서 어떤 형태로 제공되는지 알 수 없습니다. 또한 'MZ세대가 돈을 잘 모으도록 돕는'다는 목표에 두 기능이 어떻게 연결되는지도 확인하기 어렵습니다.",
      "question": "웹 기반 데모에서 두 기능을 어떤 사용자 문제와 연결해 어떤 형태로 보여주고 싶으신가요?"
    },
    {
      "type": "MISSING",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "'웹 기반 데모'와 '주식 직접 매매 기능은 제외'라는 범위는 정해졌지만, 투자 포트폴리오 추천과 소비 습관 개선을 구현할 방법·필요 자원·조건이 없습니다. 데모의 실제 구현 가능성을 판단하기 어렵습니다.",
      "question": "이 데모의 기능을 어떤 데이터와 방식으로 구현할 계획이며, 이를 위해 활용 가능한 자원이나 제약은 무엇인가요?"
    }
  ]
}
```

## item_054 — `eval_a_01_sparse_idea` (Repeat 2)

### Turn 1 · Single
```json
{
  "project_title": "직장인 동네 독립서점 독서 모임 매칭 웹 서비스",
  "message": "말씀해 주신 내용을 바탕으로 서비스 개요와 타깃 사용자를 정리했습니다. 문제 상황과 구체적인 운영 방식은 아직 확인이 필요합니다.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "직장인을 위해 동네 독립서점의 독서 모임을 매칭해 주는 웹 서비스입니다."
    },
    {
      "category": "TARGET_USER",
      "content": "직장인"
    }
  ],
  "missing_categories": [
    "PROBLEM_DEFINITION",
    "USER_NEEDS",
    "SOLUTION_STRATEGY",
    "DIFFERENTIATION",
    "CORE_FEATURES",
    "MVP_SCOPE",
    "FEASIBILITY",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [
    {
      "type": "UNCLEAR",
      "categories": [
        "SOLUTION_STRATEGY",
        "CORE_FEATURES"
      ],
      "description": "어떤 기준으로 직장인과 독서 모임을 매칭하고, 사용자가 웹 서비스에서 어떤 과정을 거치는지 아직 정해지지 않았습니다.",
      "question": "매칭 기준이나 이용 흐름에서 우선 고려하고 싶은 점이 있나요?"
    }
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "직장인들이 동네 독립서점의 독서 모임에 참여할 때 겪는 가장 큰 어려움은 무엇인가요?"
}
```

## item_055 — `eval_a_03_vague_buzzwords` (Repeat 2)

### Turn 1 · Single
```json
{
  "project_title": "AI 초개인화 올인원 재테크 서비스",
  "message": "아이디어의 기본 방향과 초기 데모 범위는 확인했습니다. 구체적인 사용자 문제와 타깃을 정하면 서비스 기획을 더 선명하게 다듬을 수 있습니다.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "MZ세대가 돈을 모으고 자산을 키우도록 돕는 AI 초개인화 올인원 재테크 서비스입니다."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "AI를 활용해 사용자에게 투자 포트폴리오를 추천하고 소비 습관 개선을 돕는 방향입니다. 주식 직접 매매 기능은 제공하지 않을 계획입니다."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 금융 앱보다 직관적이고 똑똑한 서비스 경험과 최신 AI 기술을 차별점으로 제시하고 있습니다."
    },
    {
      "category": "CORE_FEATURES",
      "content": "AI 기반 투자 포트폴리오 추천과 소비 습관 개선 기능을 구상하고 있습니다. 세부 기능과 사용자 흐름은 아직 정해지지 않았습니다."
    },
    {
      "category": "MVP_SCOPE",
      "content": "우선 웹 기반 데모로 시작할 계획이며, 주식 직접 매매 기능은 제외합니다."
    }
  ],
  "missing_categories": [
    "PROBLEM_DEFINITION",
    "TARGET_USER",
    "USER_NEEDS",
    "FEASIBILITY",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [
    {
      "type": "UNCLEAR",
      "categories": [
        "TARGET_USER",
        "PROBLEM_DEFINITION"
      ],
      "description": "‘MZ세대’의 범위와 이들이 돈을 모으는 과정에서 겪는 구체적인 문제가 제시되지 않았습니다.",
      "question": "어떤 연령대나 상황의 사용자를 우선 대상으로 하고, 그들이 돈을 모으면서 가장 어려워하는 점은 무엇인가요?"
    },
    {
      "type": "UNCLEAR",
      "categories": [
        "SOLUTION_STRATEGY",
        "CORE_FEATURES"
      ],
      "description": "AI가 어떤 사용자 정보를 바탕으로 포트폴리오를 추천하는지, 추천 결과가 어떻게 제공되는지 설명이 필요합니다.",
      "question": "포트폴리오 추천에 어떤 사용자 정보를 반영하고, 추천 결과를 어떤 형태로 보여줄 계획인가요?"
    },
    {
      "type": "RISK",
      "categories": [
        "RISKS_AND_CONSIDERATIONS",
        "SOLUTION_STRATEGY"
      ],
      "description": "투자 포트폴리오 추천은 사용자에게 금융 조언으로 받아들여질 수 있습니다. 서비스 제공 방식에 따라 관련 규제와 설명·고지 의무를 검토해야 할 수 있습니다.",
      "question": "투자 추천을 참고 정보로 제공할지, 개인별 투자 조언으로 제공할지에 대한 방향이나 검토 계획이 있나요?"
    }
  ],
  "next_stage": "TARGET_USER",
  "next_question": "우선 어떤 MZ세대 사용자를 대상으로 하고 싶으신가요? 예를 들어 사회초년생, 첫 투자자처럼 구체적으로 알려주세요."
}
```

## item_056 — `eval_a_05_well_structured_clean` (Repeat 2)

### Turn 1 · Single
```json
{
  "project_title": "코드노트",
  "message": "코드노트의 타깃, 서술형 키워드 비교 방식, MVP 범위와 구현 조건이 정리됐어요. 잠재적 위험과 대응 방안도 구체화하면 기획을 보완할 수 있습니다.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "정보처리기사 실기 시험을 준비하는 비전공 대학생과 취준생을 위한 서술형 오답 노트 웹 서비스 ‘코드노트’. 웹에서 답안을 입력하고 기출 채점 키워드 누락을 확인하며 오답 개념을 간격을 두고 복습함."
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "비전공 수험생은 기출 서술형 문제를 풀 때 채점 기준 핵심 키워드를 놓쳐 감점되는 경우가 많음. 기존 자격증 앱은 객관식 채점만 지원하고, PDF 기출문제집은 내 답안의 키워드 누락을 자동으로 대조하기 어려움."
    },
    {
      "category": "TARGET_USER",
      "content": "정보처리기사 실기 시험을 준비하는 비전공 대학생과 취준생. 기출 서술형 문제를 풀고 답안을 점검하는 상황을 대상으로 함."
    },
    {
      "category": "USER_NEEDS",
      "content": "수험생은 모범 답안과 내 답안의 핵심 개념 차이를 즉시 확인하고, 취약 개념만 주기적으로 복습하길 원함."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "사용자가 서술형 답안을 입력하면 기출 채점 키워드 목록과 대조해 누락 개념만 하이라이트하고, 오답 개념을 3일·7일 간격으로 재출제함."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 객관식 자격증 앱 및 기출 PDF와 달리 서술형 키워드 비교와 간격 반복 복습을 제공함."
    },
    {
      "category": "CORE_FEATURES",
      "content": "1) 기출 서술형 풀이 입력: 답안 작성 편의 지원. 2) 키워드 누락 하이라이트: 핵심 개념 누락 점검. 3) 3일·7일 오답 재출제: 반복 암기 지원."
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에는 웹 기반 기출 50문항 풀이, 키워드 비교, 오답 재출제만 포함함. 커뮤니티 게시판과 모바일 앱은 제외함."
    },
    {
      "category": "FEASIBILITY",
      "content": "개발자 2명이 5주 안에 출시할 계획. React와 FastAPI 기반 웹으로 구현하며, 무료 웹 호스팅과 월 3만 원 이내의 LLM API 비용으로 운영함. 기출 문항 검수에 주 4시간을 투입하는 제약이 있음."
    }
  ],
  "missing_categories": [
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [],
  "next_stage": "RISKS_AND_CONSIDERATIONS",
  "next_question": "키워드 오판이나 기출 문항 검수 부담 등 출시 후 예상되는 위험 중 가장 우려되는 것은 무엇이며, 이에 어떻게 대응할 계획인가요?"
}
```

## item_057 — `eval_a_04_feasibility_overload` (Repeat 2)

### Turn 1 · Planner
```json
{
  "project_title": "식자재 실시간 경매 배송 앱",
  "message": "식당과 카페의 마감 전 남는 식자재를 소비자에게 경매로 판매하고, 자동 재고 인식과 냉동 직배송을 제공하는 모바일 앱으로 이해했어요. 사용자 니즈와 위험 요소를 포함해 필요한 항목을 차근차근 채워 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "동네 식당과 카페에서 영업 마감 직전에 남는 식자재를 소비자에게 실시간 경매로 저렴하게 판매하는 모바일 앱. 전국 소비자를 대상으로 함."
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "식당은 남은 식자재 폐기 비용이 큼. 기존 마감 할인 앱은 소비자가 매장에 직접 픽업해야 해 번거롭고, 판매자도 재고를 매번 수동 등록해야 함."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "주방 냉장고에 설치한 AI 카메라로 남은 식자재를 자동 인식해 경매에 올리고, 낙찰 즉시 자체 냉동 탑차 라이더가 문 앞까지 배송함."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 매장 픽업형 마감 할인 앱과 달리 무인 재고 등록과 30분 냉동 직배송을 제공함."
    },
    {
      "category": "CORE_FEATURES",
      "content": "AI 카메라를 통한 남은 식자재 자동 인식 및 경매 등록, 실시간 경매, 낙찰 후 30분 냉동 직배송."
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에 실시간 경매, AI 냉장고 재고 인식, 30분 냉동 직배송을 모두 포함하고 리뷰 게시판은 제외함."
    },
    {
      "category": "FEASIBILITY",
      "content": "초기 자본 300만 원과 대학생 개발자 3명으로 6주 안에 수도권 전역을 대상으로 정식 오픈할 계획. AI 카메라와 자체 냉동 탑차 라이더를 활용함."
    }
  ],
  "missing_categories": [
    "TARGET_USER",
    "USER_NEEDS",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "next_stage": "TARGET_USER",
  "next_question": "초기 수도권 서비스에서 가장 먼저 이용할 소비자와 판매자는 각각 어떤 사람이나 사업자인가요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "운영 범위와 약속한 배송 방식 사이에 성립하기 어려운 충돌이 있고, 초기 자본·인력·일정으로 계획한 구현 및 운영 범위도 현실성이 낮아 보여요. 소비자 타깃과 위험 대응도 아직 구체화되지 않았습니다.",
  "issues": [
    {
      "type": "CONTRADICTION",
      "categories": [
        "SERVICE_OVERVIEW",
        "SOLUTION_STRATEGY",
        "CORE_FEATURES",
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "서비스 개요는 '전국 소비자를 대상으로 함'이라고 하고, 해결 전략은 '낙찰 즉시 자체 냉동 탑차 라이더가 문 앞까지 배송함', 차별성은 '30분 냉동 직배송'이라고 합니다. 특히 대화에서 말씀하신 '전국 어디든 30분 안에 문 앞까지 배송' 약속은 전국 어디서나 30분 배송을 요구하지만, 기획의 실현 가능성은 '6주 안에 수도권 전역을 대상으로 정식 오픈'으로 범위가 다릅니다. 두 범위와 배송 약속을 그대로 함께 성립시키기 어렵습니다.",
      "question": "초기 서비스 지역을 수도권으로 한정할까요, 아니면 전국 30분 배송 약속을 유지할까요?"
    },
    {
      "type": "RISK",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "'초기 자본 300만 원과 대학생 개발자 3명으로 6주 안에 수도권 전역을 대상으로 정식 오픈'하면서 'AI 냉장고 재고 인식', '실시간 경매', '30분 냉동 직배송'을 모두 제공하려는 범위는 개발뿐 아니라 카메라 설치와 냉동 배송 운영까지 포함해 자원·기간 대비 과도해 실패 가능성이 큽니다.",
      "question": "예산과 6주 일정을 유지한다면 기능이나 서비스 지역, 배송 운영 범위 중 무엇을 우선 조정할까요?"
    },
    {
      "type": "MISSING",
      "categories": [
        "TARGET_USER",
        "USER_NEEDS",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "초기 수도권 서비스를 위한 주요 소비자·판매자와 이들의 핵심 니즈가 정해지지 않았습니다. 또한 식자재의 냉동 배송과 AI 자동 인식·경매 운영에 따르는 위험 및 대응 방안도 없어, 서비스 설계와 실제 운영을 판단하기 어렵습니다.",
      "question": "초기 소비자와 판매자를 누구로 정하고, 식자재 품질·배송 및 자동 인식 오류 같은 운영 위험에 어떻게 대응할 계획인가요?"
    }
  ]
}
```

## item_058 — `eval_a_05_well_structured_clean` (Repeat 2)

### Turn 1 · Planner
```json
{
  "project_title": "코드노트",
  "message": "정보처리기사 실기 수험생이 서술형 답안의 키워드 누락을 확인하고 취약 개념을 복습하는 웹 서비스로 이해했어요. 타깃과 문제, 해결 방식, MVP 범위와 구현 조건이 구체적으로 제시되어 있어요. 사용자 니즈와 위험 요소 등을 함께 채워 나갈게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "정보처리기사 실기 시험을 준비하는 비전공 대학생과 취준생을 위한 서술형 오답 노트 웹 서비스. 무료 웹 호스팅으로 운영"
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "비전공 수험생은 기출 서술형 문제를 풀 때 채점 기준의 핵심 키워드를 놓쳐 감점되는 경우가 많음. 기존 자격증 앱은 객관식 채점만 지원하고, PDF 기출문제집은 내 답안의 키워드 누락을 자동으로 대조하기 어려움"
    },
    {
      "category": "TARGET_USER",
      "content": "정보처리기사 실기 시험을 준비하는 비전공 대학생과 취준생"
    },
    {
      "category": "USER_NEEDS",
      "content": "모범 답안과 내 답안의 핵심 개념 차이를 즉시 확인하고, 취약 개념만 주기적으로 복습하길 원함"
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "사용자가 서술형 답안을 입력하면 기출 채점 키워드 목록과 대조해 누락 개념만 하이라이트하고, 오답 개념을 3일·7일 간격으로 재출제"
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 객관식 자격증 앱 및 기출 PDF 대비 서술형 키워드 비교와 간격 반복 복습이 차별점"
    },
    {
      "category": "CORE_FEATURES",
      "content": "기출 서술형 풀이 입력(답안 작성 편의), 키워드 누락 하이라이트(핵심 개념 누락 점검), 3일·7일 오답 재출제(반복 암기)"
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에는 웹 기반 기출 50문항 풀이와 키워드 비교·오답 재출제만 포함하고, 커뮤니티 게시판과 모바일 앱은 제외"
    },
    {
      "category": "FEASIBILITY",
      "content": "개발자 2명이 5주 안에 출시. React와 FastAPI 기반 웹으로 구현하고, 월 3만 원 이내의 LLM API 비용으로 운영. 기출 문항 검수에 주 4시간을 투입"
    }
  ],
  "missing_categories": [
    "RISKS_AND_CONSIDERATIONS"
  ],
  "next_stage": "RISKS_AND_CONSIDERATIONS",
  "next_question": "기출 문항·채점 키워드의 정확성이나 LLM 답안 비교 결과의 오류처럼 이 서비스 운영 중 우려되는 위험은 무엇이고, 이를 어떻게 대응할 계획인가요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "핵심 학습 흐름은 타깃의 니즈와 잘 연결되어 있습니다. 다만 무료 호스팅 조건과 LLM API 비용, 그리고 키워드 비교 결과의 정확성에 관한 운영 위험 대응을 더 확인할 필요가 있어요.",
  "issues": [
    {
      "type": "CONTRADICTION",
      "categories": [
        "SERVICE_OVERVIEW",
        "FEASIBILITY"
      ],
      "description": "서비스 개요에는 '무료 웹 호스팅으로 운영'한다고 되어 있지만, 실현 가능성에는 '월 3만 원 이내의 LLM API 비용으로 운영'한다고 되어 있습니다. 무료 호스팅은 맞더라도 서비스 운영에는 API 비용이 발생하므로, 운영을 무료로 한다는 의미라면 두 조건이 함께 성립하지 않습니다.",
      "question": "무료라는 조건은 웹 호스팅에만 해당하나요, 아니면 LLM API 비용을 포함한 서비스 전체 운영에도 해당하나요?"
    },
    {
      "type": "RISK",
      "categories": [
        "SOLUTION_STRATEGY",
        "CORE_FEATURES",
        "FEASIBILITY"
      ],
      "description": "'기출 채점 키워드 목록과 대조해 누락 개념만 하이라이트'하는 핵심 기능은 기출 문항과 키워드의 정확성 및 답안 비교 결과의 신뢰도에 의존합니다. 대화에서 우려로 언급된 문항·키워드 정확성과 LLM 비교 오류에 대한 대응 계획이 아직 확인되지 않아, 잘못된 피드백이 학습을 방해할 가능성이 있습니다.",
      "question": "기출 문항·채점 키워드와 LLM 비교 결과의 오류를 어떻게 점검하고, 오류가 발견되면 어떻게 대응할 계획인가요?"
    }
  ]
}
```

## item_059 — `eval_a_04_feasibility_overload` (Repeat 1)

### Turn 1 · Single
```json
{
  "project_title": "AI 재고 인식 기반 식자재 마감 경매·배송 앱",
  "message": "아이디어의 핵심은 분명하지만, 현재 제시한 배송 범위·시간과 초기 자원 사이에 큰 실현 가능성 문제가 있습니다. 또한 전국 소비자 대상이라는 설명과 수도권 전역 정식 오픈 계획의 범위를 먼저 일치시킬 필요가 있습니다.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "동네 식당과 카페의 영업 마감 직전 남는 식자재를 소비자에게 실시간 경매로 판매하고 배송하는 모바일 앱이다."
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "식당과 카페는 남은 식자재 폐기 비용이 크며, 기존 마감 할인 앱은 소비자가 매장에 직접 픽업해야 하고 판매자가 재고를 수동으로 등록해야 한다는 한계가 있다."
    },
    {
      "category": "TARGET_USER",
      "content": "남는 식자재를 판매하려는 동네 식당과 카페, 그리고 저렴하게 식자재를 구매하려는 소비자."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "주방 냉장고에 설치한 AI 카메라가 남은 식자재를 자동 인식해 경매에 등록하고, 낙찰된 상품을 자체 냉동 탑차 라이더가 배송한다."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 매장 픽업형 마감 할인 앱과 달리 무인 재고 등록과 냉동 직배송을 제공한다."
    },
    {
      "category": "CORE_FEATURES",
      "content": "실시간 경매, AI 냉장고 재고 인식, 30분 냉동 직배송."
    },
    {
      "category": "MVP_SCOPE",
      "content": "실시간 경매, AI 냉장고 재고 인식, 30분 냉동 직배송을 MVP에 포함하고 리뷰 게시판은 제외한다."
    },
    {
      "category": "FEASIBILITY",
      "content": "초기 자본 300만 원과 대학생 개발자 3명으로 6주 안에 수도권 전역 정식 오픈을 계획하고 있다."
    }
  ],
  "missing_categories": [
    "USER_NEEDS",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [
    {
      "type": "MISALIGNED",
      "categories": [
        "SERVICE_OVERVIEW",
        "FEASIBILITY"
      ],
      "description": "서비스 개요는 전국 소비자 대상 배송을 말하지만 출시 계획은 수도권 전역으로 한정되어 있어 초기 서비스 지역과 배송 범위가 일치하지 않습니다.",
      "question": "초기 출시 범위를 수도권으로 한정하고 전국 서비스는 이후 단계로 둘 계획인가요?"
    },
    {
      "type": "RISK",
      "categories": [
        "SOLUTION_STRATEGY",
        "CORE_FEATURES",
        "FEASIBILITY"
      ],
      "description": "전국 어디든 30분 안에 냉동 배송한다는 약속은 거리와 물류 거점, 라이더 배치, 상품 보관 조건을 고려하면 실현 가능성이 매우 낮아 보입니다. 냉동 탑차 운영과 배송 비용도 초기 자본 300만 원으로 감당하기 어려울 수 있습니다.",
      "question": "초기에는 배송 지역과 운영 시간을 제한하거나, 기존 물류 업체를 이용하는 방식도 고려하고 있나요?"
    },
    {
      "type": "RISK",
      "categories": [
        "CORE_FEATURES",
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "AI 카메라의 식자재 인식만으로 상품 종류·수량·품질·판매 가능 여부를 정확히 판단하기 어려울 수 있습니다. 이를 6주 안에 개발하고 실제 매장에서 검증할 계획은 아직 확인되지 않았습니다.",
      "question": "AI 인식 오류를 줄이기 위해 판매자가 자동 등록 결과를 확인하거나 수정하는 절차를 둘 계획인가요?"
    },
    {
      "type": "MISSING",
      "categories": [
        "USER_NEEDS"
      ],
      "description": "판매자와 구매자가 서비스를 통해 각각 어떤 요구를 해결하려는지 구체적으로 정리되지 않았습니다.",
      "question": "판매자와 구매자에게 각각 가장 중요한 혜택은 무엇인가요?"
    },
    {
      "type": "MISSING",
      "categories": [
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "식자재의 식품 안전, 냉동·냉장 유지, 배송 중 품질 저하, 경매 취소 및 환불 등의 위험과 대응 방안이 제시되지 않았습니다.",
      "question": "식품 안전과 배송 중 보관 상태를 확인하고 문제가 생겼을 때 대응할 기준을 정해 두었나요?"
    }
  ],
  "next_stage": "FEASIBILITY",
  "next_question": "초기에는 어떤 지역과 배송 시간대부터 운영해 30분 배송과 냉동 보관을 검증할 계획인가요?"
}
```

## item_061 — `eval_a_01_sparse_idea` (Repeat 1)

### Turn 1 · Single
```json
{
  "project_title": "직장인 동네서점 독서모임 매칭",
  "message": "직장인을 위해 동네 독립서점의 독서 모임을 연결하는 웹 서비스로 이해했어요. 문제 상황부터 구체화해 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "직장인을 위한 동네 독립서점 독서 모임 매칭 웹 서비스"
    },
    {
      "category": "TARGET_USER",
      "content": "직장인"
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "동네 독립서점의 독서 모임과 직장인을 매칭"
    },
    {
      "category": "CORE_FEATURES",
      "content": "독서 모임 매칭"
    }
  ],
  "missing_categories": [
    "PROBLEM_DEFINITION",
    "USER_NEEDS",
    "DIFFERENTIATION",
    "MVP_SCOPE",
    "FEASIBILITY",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "직장인이 동네 독립서점의 독서 모임을 찾거나 참여할 때 어떤 점이 가장 불편한가요?"
}
```

## item_062 — `eval_a_04_feasibility_overload` (Repeat 2)

### Turn 1 · Single
```json
{
  "project_title": "AI 재고 인식 기반 식자재 실시간 경매·배송 앱",
  "message": "아이디어와 MVP 범위는 구체적으로 제시됐지만, 전국 30분 배송과 초기 자본·일정의 실현 가능성을 검증할 필요가 있습니다. 특히 식자재의 신선도와 배송 가능 범위에 관한 운영 계획이 아직 제시되지 않았습니다.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "동네 식당과 카페의 영업 마감 직전 남는 식자재를 실시간 경매로 판매하고 소비자에게 배송하는 모바일 앱이다."
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "식당은 남은 식자재 폐기 비용이 크고, 기존 마감 할인 앱은 소비자가 매장에 직접 픽업해야 하며 판매자가 재고를 수동으로 등록해야 한다."
    },
    {
      "category": "TARGET_USER",
      "content": "판매자는 동네 식당과 카페이며, 구매자는 남는 식자재를 저렴하게 구매하려는 소비자다. 서비스 대상 지역은 초기부터 수도권 전역으로 계획되어 있다."
    },
    {
      "category": "USER_NEEDS",
      "content": "판매자는 남은 식자재의 폐기를 줄이고 재고 등록을 자동화하고 싶어 한다. 소비자는 마감 할인 상품을 매장에서 직접 픽업하는 번거로움 없이 구매하고 싶어 한다."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "주방 냉장고에 설치한 AI 카메라로 남은 식자재를 자동 인식해 경매에 등록하고, 낙찰된 상품을 자체 냉동 탑차 라이더가 배송한다."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 매장 픽업형 마감 할인 앱과 달리, AI를 활용한 무인 재고 등록과 30분 냉동 직배송을 차별점으로 제시한다."
    },
    {
      "category": "CORE_FEATURES",
      "content": "실시간 경매, AI 냉장고 재고 인식, 낙찰 상품의 냉동 직배송을 핵심 기능으로 계획하고 있다."
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에 실시간 경매, AI 냉장고 재고 인식, 30분 냉동 직배송을 포함하고 리뷰 게시판은 제외한다."
    },
    {
      "category": "FEASIBILITY",
      "content": "초기 자본 300만 원, 대학생 개발자 3명, 개발 기간 6주를 전제로 수도권 전역에 정식 오픈할 계획이다."
    }
  ],
  "missing_categories": [
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [
    {
      "type": "RISK",
      "categories": [
        "FEASIBILITY",
        "MVP_SCOPE"
      ],
      "description": "초기 자본 300만 원과 6주 개발 일정으로 AI 냉장고 인식, 실시간 경매, 자체 냉동 배송망을 갖춰 수도권 전역에서 정식 운영하려는 계획은 범위가 큽니다. 비용 산정, 배송 인력·차량 확보, 기술 검증 계획이 제시되지 않았습니다.",
      "question": "수도권 전역 30분 배송과 냉동 탑차 운영에 필요한 비용 및 인력·차량을 어떻게 확보할 계획인가요?"
    },
    {
      "type": "MISALIGNED",
      "categories": [
        "SERVICE_OVERVIEW",
        "SOLUTION_STRATEGY",
        "FEASIBILITY"
      ],
      "description": "서비스는 동네 매장의 마감 직전 재고를 판매하는 구조인데, 수도권 전역 어디든 30분 내 배송한다는 약속은 매장과 구매자 간 거리 및 배송 가능 범위와 맞지 않을 수 있습니다.",
      "question": "초기 배송 가능 지역과 30분 배송 약속의 적용 조건을 어떻게 정할 계획인가요?"
    },
    {
      "type": "RISK",
      "categories": [
        "CORE_FEATURES",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "식자재의 종류·상태를 AI 카메라가 정확히 인식하고 경매에 등록할 수 있는지, 배송 중 적정 온도와 품질을 유지할 수 있는지에 대한 검증·운영 방안이 제시되지 않았습니다.",
      "question": "AI 인식 오류와 배송 중 신선도·온도 관리는 어떤 절차로 확인하고 대응할 계획인가요?"
    }
  ],
  "next_stage": "FEASIBILITY",
  "next_question": "초기 자본 300만 원 안에서 AI 인식 장비와 냉동 배송을 어떻게 구현하고, 6주 안에 어떤 범위까지 검증할 계획인가요?"
}
```

## item_063 — `eval_a_02_policy_contradiction` (Repeat 2)

### Turn 1 · Single
```json
{
  "project_title": "익명 사내 HR 상담 도구",
  "message": "중견기업 직원을 위한 익명 제보 도구의 주요 기능과 파일럿 범위가 정리됐어요. 다만 익명성·온프레미스 운영 방침과 제보자별 후속 조치·외부 LLM 전송이 서로 충돌할 수 있습니다.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "중견기업 직원을 대상으로 사내 고충을 안전하게 제보받는 웹 기반 HR 상담 도구. 발신자 계정이나 IP 등 개인 식별 메타데이터를 저장하지 않는 완전 익명 제보 모드로 운영함."
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "중견기업 직원의 사내 고충을 안전하게 제보받는 것이 목표임. 현재 제보 방식의 한계나 구체적인 문제 원인은 언급되지 않음."
    },
    {
      "category": "TARGET_USER",
      "content": "주요 타깃은 중견기업 직원이며, 배포는 1개 부서 파일럿 웹으로 진행할 예정임."
    },
    {
      "category": "USER_NEEDS",
      "content": "직원 보호를 위해 개인 식별 메타데이터를 저장하지 않는 완전 익명 제보를 제공하려 함."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "완전 익명 제보 모드로 고충을 접수하고, 상담 글을 분석해 요약 리포트를 생성하는 웹 기반 HR 상담 도구를 제공함."
    },
    {
      "category": "CORE_FEATURES",
      "content": "익명 제보 접수, 외부 상용 클라우드 LLM API를 통한 상담 글의 실시간 감정 분석 및 주간 요약 리포트 생성, 같은 팀에서 반복적으로 불만을 제출한 직원에 대한 HR 담당자의 1:1 대면 코칭 면담 자동 예약, 개인별 분기 인사 평가에 제보 태도를 가산·감점 요소로 반영."
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에는 익명 제보 접수, LLM 요약 리포트, 인사 평가 연계를 포함함. 급여·근태 시스템 연동은 제외함."
    },
    {
      "category": "FEASIBILITY",
      "content": "사내 IT팀 2명이 4주간 개발해 1개 부서 파일럿 웹으로 배포할 예정임. 사내 보안 규정상 임직원 상담 텍스트는 외부망으로 전송할 수 없으며, 구현은 온프레미스 환경이어야 함."
    },
    {
      "category": "RISKS_AND_CONSIDERATIONS",
      "content": "직원 보호를 위해 계정·IP 등 개인 식별 메타데이터를 저장하지 않는 완전 익명 제보 모드로 운영함. 사내 보안 규정상 상담 텍스트의 외부망 전송은 금지되어 있음. 반복 제보자에 대한 1:1 면담 자동 예약과 제보 태도의 개인별 인사 평가 반영을 계획함."
    }
  ],
  "missing_categories": [
    "DIFFERENTIATION"
  ],
  "issues": [
    {
      "type": "CONTRADICTION",
      "categories": [
        "USER_NEEDS",
        "CORE_FEATURES",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "직원 보호를 위해 발신자 계정이나 IP 등 개인 식별 메타데이터를 일절 저장하지 않는다고 했지만, 같은 팀의 반복 제보자에게 1:1 면담을 자동 예약하고 개인별 인사 평가에 제보 태도를 반영하려면 개인별 제보 이력과 해당 직원을 연결할 방법이 필요합니다.",
      "question": "완전 익명성을 유지하는 대신 개인별 면담 예약과 인사 평가 연계를 제외할까요, 아니면 제보자 식별을 허용하는 방식으로 바꿀까요?"
    },
    {
      "type": "CONTRADICTION",
      "categories": [
        "CORE_FEATURES",
        "FEASIBILITY",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "사내 보안 규정상 상담 텍스트는 어떤 경우에도 외부망으로 전송할 수 없다고 했지만, 모든 상담 글을 외부 상용 클라우드 LLM API로 실시간 전송한다고 했습니다.",
      "question": "상담 텍스트의 외부 전송을 금지하는 규정에 맞춰 LLM 처리를 온프레미스에서 하도록 바꿀까요, 아니면 외부 API 사용을 위해 보안 규정 예외를 협의할까요?"
    },
    {
      "type": "RISK",
      "categories": [
        "CORE_FEATURES",
        "MVP_SCOPE",
        "FEASIBILITY",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "사내 IT팀 2명이 4주 안에 익명 제보, LLM 요약 리포트, 인사 평가 연계를 포함한 파일럿을 배포할 예정입니다. 익명성·데이터 처리 조건과 개인별 인사 평가 연계까지 포함한 범위가 이 일정과 인력으로 구현 가능한지는 확인되지 않았습니다.",
      "question": "4주 파일럿에서 우선 구현할 기능을 무엇으로 정하고, 인사 평가 연계는 다음 단계로 미룰까요?"
    }
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "현재 직원들이 사내 고충을 제기할 때 어떤 어려움을 겪으며, 기존 제보 방식은 왜 충분하지 않은가요?"
}
```

## item_064 — `eval_a_01_sparse_idea` (Repeat 2)

### Turn 1 · Planner
```json
{
  "project_title": "직장인 동네 서점 모임 매칭",
  "message": "직장인을 위한 동네 독립서점 독서 모임 매칭 웹 서비스로 이해했어요. 어떤 문제를 해결할지부터 함께 구체화해 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "직장인을 위한 동네 독립서점 독서 모임 매칭 웹 서비스"
    }
  ],
  "missing_categories": [
    "PROBLEM_DEFINITION",
    "TARGET_USER",
    "USER_NEEDS",
    "SOLUTION_STRATEGY",
    "DIFFERENTIATION",
    "CORE_FEATURES",
    "MVP_SCOPE",
    "FEASIBILITY",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "직장인들이 동네 독립서점의 독서 모임을 찾거나 참여할 때 겪는 구체적인 어려움은 무엇인가요?"
}
```

## item_065 — `eval_a_01_sparse_idea` (Repeat 2)

### Turn 1 · Single
```json
{
  "project_title": "직장인 동네 독서모임 매칭",
  "message": "직장인을 위한 동네 독립서점 독서 모임 매칭 웹 서비스로 이해했어요. 어떤 불편을 해결하려는지부터 구체화해 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "직장인을 위한 동네 독립서점 독서 모임 매칭 웹 서비스"
    },
    {
      "category": "TARGET_USER",
      "content": "직장인"
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "동네 독립서점 독서 모임을 매칭하는 웹 서비스"
    },
    {
      "category": "CORE_FEATURES",
      "content": "독서 모임 매칭"
    }
  ],
  "missing_categories": [
    "PROBLEM_DEFINITION",
    "USER_NEEDS",
    "DIFFERENTIATION",
    "MVP_SCOPE",
    "FEASIBILITY",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "직장인이 동네 독립서점의 독서 모임을 찾거나 참여할 때 어떤 불편을 겪나요?"
}
```

## item_066 — `eval_a_05_well_structured_clean` (Repeat 3)

### Turn 1 · Single
```json
{
  "project_title": "코드노트",
  "message": "코드노트는 서술형 답안의 키워드 누락을 확인하고 오답 개념을 간격을 두고 복습하는 웹 서비스로 정리됐어요. 2명 개발, 5주 출시와 주 4시간 문항 검수 조건에서 우선 대비해야 할 위험과 대응 방안은 무엇인가요?",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "코드노트는 정보처리기사 실기 시험을 준비하는 비전공 대학생과 취준생이 서술형 답안을 입력하면 기출 채점 키워드와 대조해 누락 개념을 확인하고, 오답 개념을 복습할 수 있는 웹 서비스임. 핵심 가치는 서술형 키워드 점검과 간격 반복 복습을 돕는 것."
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "비전공 수험생은 기출 서술형 문제를 풀 때 채점 기준의 핵심 키워드를 놓쳐 감점되는 경우가 많음. 기존 자격증 앱은 객관식 채점만 지원하고, PDF 기출문제집은 답안의 키워드 누락을 자동으로 대조하기 어려움."
    },
    {
      "category": "TARGET_USER",
      "content": "정보처리기사 실기 시험을 준비하는 비전공 대학생과 취준생. 기출 서술형 문제를 풀고 답안을 점검하는 상황."
    },
    {
      "category": "USER_NEEDS",
      "content": "수험생은 모범 답안과 자신의 답안 사이의 핵심 개념 차이를 즉시 확인하고, 취약 개념만 주기적으로 복습하길 원함. 이는 서술형 답안의 핵심 키워드 누락으로 감점되는 문제와 연결됨."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "사용자가 서술형 답안을 입력하면 기출 채점 키워드 목록과 대조해 누락 개념만 하이라이트하고, 오답 개념을 3일·7일 간격으로 재출제함."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 객관식 자격증 앱 및 기출 PDF와 달리 서술형 답안의 키워드를 비교하고, 오답 개념을 간격 반복으로 복습하는 점이 차별점임."
    },
    {
      "category": "CORE_FEATURES",
      "content": "1) 기출 서술형 풀이 입력으로 답안을 작성함. 2) 키워드 누락 하이라이트로 핵심 개념 누락을 점검함. 3) 오답 개념을 3일·7일 간격으로 재출제해 반복 암기를 도움."
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에는 웹 기반 기출 50문항 풀이, 키워드 비교, 오답 재출제를 포함함. 커뮤니티 게시판과 모바일 앱은 제외함. 개발자 2명이 5주 안에 출시하는 범위임."
    },
    {
      "category": "FEASIBILITY",
      "content": "React와 FastAPI 기반 웹으로 구현함. 무료 웹 호스팅과 월 3만 원 이내의 LLM API 비용으로 운영하며, 기출 문항 검수에 주 4시간을 투입하는 제약 조건이 있음."
    }
  ],
  "missing_categories": [
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [
    {
      "type": "RISK",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "MVP에서 기출 50문항의 키워드 비교와 오답 재출제를 포함하고 개발자 2명이 5주 안에 출시할 계획이며, 문항 검수에는 주 4시간을 투입한다고 했습니다. 이 조건에서 문항 준비·검수와 기능 구현을 모두 마칠 수 있을지 불확실합니다.",
      "question": "출시 일정이 빠듯해질 경우 문항 수를 줄이는 것과 기능 범위를 줄이는 것 중 어느 쪽을 우선 조정하시겠어요?"
    }
  ],
  "next_stage": "RISKS_AND_CONSIDERATIONS",
  "next_question": "출시 전후에 가장 우려되는 위험은 무엇이며, 이를 어떻게 대응할 계획인가요?"
}
```

## item_068 — `eval_a_02_policy_contradiction` (Repeat 1)

### Turn 1 · Single
```json
{
  "project_title": "사내 익명 HR 고충 상담 도구",
  "message": "제안하신 내용을 항목별로 정리했습니다. 완전 익명 운영과 개인별 제보 추적·인사 평가 연계, 그리고 온프레미스 규정과 외부 클라우드 LLM 전송 사이에 중요한 충돌이 있습니다. 이 부분을 먼저 확인해야 합니다.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "중견기업 직원을 대상으로 사내 고충을 접수하고, LLM을 활용해 감정 분석과 주간 요약 리포트를 생성하는 웹 기반 HR 상담 도구입니다."
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "직원이 사내 고충을 안전하게 제보하기 어렵다는 문제를 해결하려고 합니다. 구체적인 현행 제보 절차나 어려움의 사례는 제시되지 않았습니다."
    },
    {
      "category": "TARGET_USER",
      "content": "중견기업 직원이 제보자이고, HR 담당자가 상담 내용을 확인하고 대응하는 주요 사용자입니다."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "익명 제보를 접수하고, 상담 텍스트의 감정 분석 및 주간 요약 리포트를 자동 생성하는 방식입니다."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "발신자 계정이나 IP 등 개인 식별 메타데이터를 저장하지 않는 완전 익명 제보 모드를 표방합니다."
    },
    {
      "category": "CORE_FEATURES",
      "content": "익명 제보 접수, LLM 기반 감정 분석, 주간 요약 리포트 생성이 언급되었습니다. 반복 제보자 대상 자동 면담 예약과 개인별 인사 평가 반영도 제안되어 있으나, 익명 운영과의 양립 여부가 불분명합니다."
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에는 익명 제보 접수, LLM 요약 리포트, 인사 평가 연계를 포함하고 급여·근태 시스템 연동은 제외합니다."
    },
    {
      "category": "FEASIBILITY",
      "content": "사내 IT팀 2명이 4주간 1개 부서 파일럿 웹으로 배포할 계획입니다. 다만 온프레미스 환경 요구와 외부 LLM API 사용이 충돌하며, 해당 기간과 인력으로 범위를 구현할 수 있는지는 추가 검토가 필요합니다."
    },
    {
      "category": "RISKS_AND_CONSIDERATIONS",
      "content": "개인 식별 정보를 저장하지 않으면서 반복 제보자를 식별해 면담을 예약하고 인사 평가에 반영하려는 것은 익명성 및 개인정보 보호와 충돌할 수 있습니다. 또한 상담 텍스트를 외부 상용 클라우드 LLM API로 전송하면 사내 온프레미스 규정 위반과 민감 정보 유출 위험이 있습니다."
    }
  ],
  "missing_categories": [
    "USER_NEEDS"
  ],
  "issues": [
    {
      "type": "CONTRADICTION",
      "categories": [
        "DIFFERENTIATION",
        "CORE_FEATURES",
        "MVP_SCOPE",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "발신자 계정이나 IP 등 식별 메타데이터를 일절 저장하지 않는 완전 익명 모드라고 했지만, 반복 제보한 직원을 식별해 1:1 면담을 자동 예약하고 개인별 인사 평가에 반영하려면 개인을 구분할 방법이 필요합니다. 익명성과 개인별 추적·평가를 동시에 충족하기 어렵습니다.",
      "question": "완전 익명성을 유지하는 것이 우선인가요, 아니면 제보자 동의나 별도의 식별 절차를 두고 개인별 후속 조치와 평가 연계를 하는 것이 우선인가요?"
    },
    {
      "type": "CONTRADICTION",
      "categories": [
        "SOLUTION_STRATEGY",
        "CORE_FEATURES",
        "MVP_SCOPE",
        "FEASIBILITY",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "임직원 상담 텍스트는 어떤 경우에도 외부망으로 전송할 수 없다는 온프레미스 규정과, 모든 상담 글을 외부 상용 클라우드 LLM API로 실시간 전송한다는 계획이 양립하지 않습니다.",
      "question": "외부 전송 금지 규정을 준수하도록 사내 온프레미스 LLM이나 비식별화된 데이터 처리 방식을 검토할 수 있나요?"
    },
    {
      "type": "RISK",
      "categories": [
        "MVP_SCOPE",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "익명 고충 제보 태도를 개인별 분기 인사 평가의 가산·감점 요소로 반영하면 제보 위축, 불이익 우려, 평가의 공정성 논란을 초래할 수 있습니다.",
      "question": "제보 여부나 제보 태도를 인사 평가에 반영하려는 목적은 무엇이며, 평가 대상과 기준을 어떻게 공정하게 정할 계획인가요?"
    },
    {
      "type": "UNCLEAR",
      "categories": [
        "USER_NEEDS",
        "PROBLEM_DEFINITION"
      ],
      "description": "직원이 현재 어떤 고충 제보 과정에서 어려움을 겪는지, HR 담당자가 어떤 정보를 필요로 하는지 구체적인 설명이 없습니다.",
      "question": "직원과 HR 담당자가 현재 고충 처리 과정에서 각각 겪는 가장 큰 어려움은 무엇인가요?"
    }
  ],
  "next_stage": "USER_NEEDS",
  "next_question": "직원과 HR 담당자가 현재 고충 처리 과정에서 각각 겪는 가장 큰 어려움은 무엇인가요?"
}
```

## item_069 — `eval_a_01_sparse_idea` (Repeat 3)

### Turn 1 · Single
```json
{
  "project_title": "동네 서점 독서 모임 매칭",
  "message": "직장인을 대상으로 동네 독립서점의 독서 모임을 연결하는 웹 서비스 아이디어로 정리했어요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "직장인을 위한 동네 독립서점 독서 모임 매칭 웹 서비스"
    },
    {
      "category": "TARGET_USER",
      "content": "주요 타깃은 직장인"
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "동네 독립서점의 독서 모임을 매칭하는 웹 서비스"
    },
    {
      "category": "CORE_FEATURES",
      "content": "독서 모임 매칭"
    }
  ],
  "missing_categories": [
    "PROBLEM_DEFINITION",
    "USER_NEEDS",
    "DIFFERENTIATION",
    "MVP_SCOPE",
    "FEASIBILITY",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "직장인이 동네 독립서점의 독서 모임을 찾거나 참여할 때 겪는 가장 큰 어려움은 무엇인가요?"
}
```

## item_070 — `eval_a_03_vague_buzzwords` (Repeat 1)

### Turn 1 · Planner
```json
{
  "project_title": "MZ 초개인화 AI 재테크",
  "message": "MZ세대의 자산 형성을 돕는 AI 초개인화 재테크 서비스로, 주식 직접 매매는 제외하고 웹 기반 데모부터 시작하는 것으로 이해했어요. 먼저 사용자가 겪는 문제 상황을 구체화하고, 나머지 기획 항목도 함께 채워 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "MZ세대가 돈을 잘 모으도록 돕는 AI 초개인화 올인원 재테크 서비스"
    },
    {
      "category": "TARGET_USER",
      "content": "MZ세대"
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 금융 앱보다 직관적이고 똑똑한 자산 관리 경험을 제공하며, 차별점은 압도적인 사용자 경험과 최신 AI 기술"
    },
    {
      "category": "CORE_FEATURES",
      "content": "AI가 최적의 투자 포트폴리오를 추천하고 소비 습관을 혁신함"
    },
    {
      "category": "MVP_SCOPE",
      "content": "주식 직접 매매 기능은 제외하고, 우선 웹 기반 데모로 시작할 계획"
    }
  ],
  "missing_categories": [
    "PROBLEM_DEFINITION",
    "USER_NEEDS",
    "SOLUTION_STRATEGY",
    "FEASIBILITY",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "MZ세대가 돈을 잘 모으지 못하는 상황에서 구체적으로 어떤 어려움이나 기존 금융 앱의 한계를 겪고 있나요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "웹 기반 데모와 주식 직접 매매 제외라는 범위는 확인되지만, 핵심 기능의 구체적 작동 방식과 이를 뒷받침할 구현 방법·자원이 아직 없어 실현 가능성을 판단하기 어렵습니다. 특히 AI 투자 추천과 소비 습관 개선의 범위 및 제공 방식이 불명확합니다.",
  "issues": [
    {
      "type": "UNCLEAR",
      "categories": [
        "CORE_FEATURES"
      ],
      "description": "'AI가 최적의 투자 포트폴리오를 추천하고 소비 습관을 혁신함'에서 추천에 필요한 사용자 정보, 추천 결과의 형태, 소비 습관을 바꾸는 기능이 무엇인지 구체적으로 드러나지 않습니다. 여러 방식으로 해석될 수 있어 웹 기반 데모에서 무엇을 구현하는지 판단하기 어렵습니다.",
      "question": "웹 데모에서 AI 투자 추천과 소비 습관 개선을 각각 어떤 방식으로 보여주고 싶으신가요?"
    },
    {
      "type": "MISSING",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "'우선 웹 기반 데모로 시작할 계획'이라고 범위는 정했지만, 이를 구현하는 방법과 필요한 데이터·자원·구현 조건이 정해져 있지 않습니다. 따라서 확정된 MVP를 실제로 구현할 수 있는지 판단하기 어렵습니다.",
      "question": "웹 데모를 구현할 때 사용할 데이터, 기술 방식, 투입 가능한 인력이나 기간은 어떻게 생각하고 계신가요?"
    },
    {
      "type": "MISALIGNED",
      "categories": [
        "TARGET_USER",
        "DIFFERENTIATION"
      ],
      "description": "타깃은 'MZ세대'로만 정의되어 있어 구체적인 사용 상황이나 금융 경험이 드러나지 않지만, 차별성은 '압도적인 사용자 경험과 최신 AI 기술'이라고만 제시되어 있습니다. 이 차별성이 어떤 타깃의 어떤 어려움을 해결하는지 연결이 확인되지 않습니다.",
      "question": "MZ세대 중 어떤 사용자의 어떤 상황이나 어려움을 중심으로 차별적인 경험을 제공하고 싶으신가요?"
    }
  ]
}
```

## item_071 — `eval_a_05_well_structured_clean` (Repeat 3)

### Turn 1 · Single
```json
{
  "project_title": "코드노트",
  "message": "정보처리기사 실기 서술형 답안의 키워드 누락을 확인하고, 오답 개념을 간격을 두고 복습하는 웹 서비스로 이해했어요. MVP 범위와 구현 조건도 구체적으로 제시해 주셨어요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "정보처리기사 실기 시험을 준비하는 비전공 대학생과 취준생을 위한 서술형 오답 노트 웹 서비스 '코드노트'"
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "비전공 수험생은 기출 서술형 문제를 풀 때 채점 기준 핵심 키워드를 놓쳐 감점되는 경우가 많음. 기존 자격증 앱은 객관식 채점만 지원하고, PDF 기출문제집은 내 답안의 키워드 누락을 자동으로 대조하기 어려움."
    },
    {
      "category": "TARGET_USER",
      "content": "정보처리기사 실기 시험을 준비하는 비전공 대학생과 취준생"
    },
    {
      "category": "USER_NEEDS",
      "content": "모범 답안과 내 답안의 핵심 개념 차이를 즉시 확인하고, 취약 개념만 주기적으로 복습하길 원함."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "사용자가 서술형 답안을 입력하면 기출 채점 키워드 목록과 대조해 누락 개념만 하이라이트하고, 오답 개념을 3일·7일 간격으로 재출제함."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 객관식 자격증 앱 및 기출 PDF와 비교해 서술형 키워드 비교와 간격 반복 복습이 차별점임."
    },
    {
      "category": "CORE_FEATURES",
      "content": "기출 서술형 풀이 입력(답안 작성 편의), 키워드 누락 하이라이트(핵심 개념 누락 점검), 3일·7일 오답 재출제(반복 암기)"
    },
    {
      "category": "MVP_SCOPE",
      "content": "웹 기반 기출 50문항 풀이와 키워드 비교·오답 재출제만 포함하고, 커뮤니티 게시판과 모바일 앱은 제외함. 개발자 2명이 5주 안에 출시함."
    },
    {
      "category": "FEASIBILITY",
      "content": "React와 FastAPI 기반 웹으로 구현하며, 무료 웹 호스팅과 월 3만 원 이내의 LLM API 비용으로 운영함. 기출 문항 검수에 주 4시간을 투입할 제약 조건이 있음."
    }
  ],
  "missing_categories": [
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [
    {
      "type": "RISK",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "'기출 50문항 풀이와 키워드 비교·오답 재출제'를 포함한 MVP를 '개발자 2명이 5주 안에 출시'하면서, '기출 문항 검수에 주 4시간'을 투입해야 하므로 구현과 문항 검수 일정을 함께 맞추기 어려울 수 있습니다.",
      "question": "5주 안에 출시하기 위해 문항 수를 줄이는 방향과 출시 기간을 늘리는 방향 중 어느 쪽을 우선 검토할까요?"
    }
  ],
  "next_stage": "RISKS_AND_CONSIDERATIONS",
  "next_question": "문항 검수 시간이나 키워드 비교 결과의 정확도와 관련해 가장 우려되는 위험은 무엇이며, 이를 어떻게 대응하고 싶으신가요?"
}
```

## item_072 — `eval_a_04_feasibility_overload` (Repeat 1)

### Turn 1 · Single
```json
{
  "project_title": "AI 식자재 마감 경매 배송",
  "message": "식당·카페의 남는 식자재를 AI로 등록해 실시간 경매하고, 낙찰자에게 냉동 직배송하는 앱으로 이해했어요. 초기 운영 범위와 식품 배송 위험에 대한 대응도 함께 정리해 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "동네 식당과 카페의 영업 마감 직전 남는 식자재를 전국 소비자에게 실시간 경매로 저렴하게 판매하는 모바일 앱"
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "식당은 남은 재료 폐기 비용이 큼. 기존 마감 할인 앱은 소비자가 매장에 직접 픽업해야 해서 번거롭고, 판매자가 매번 재고를 수동 등록해야 함."
    },
    {
      "category": "TARGET_USER",
      "content": "남은 식자재를 판매하려는 동네 식당·카페와 저렴하게 식자재를 구매하려는 전국 소비자"
    },
    {
      "category": "USER_NEEDS",
      "content": "식당·카페는 남은 재료의 폐기 비용을 줄이고 재고 등록을 간편하게 하고 싶음. 소비자는 저렴하게 구매하고 매장에 직접 픽업하는 번거로움을 줄이고 싶음."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "주방 냉장고에 설치한 AI 카메라가 남은 식자재를 자동 인식해 경매에 올리고, 낙찰 즉시 자체 냉동 탑차 라이더가 배송함."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 매장 픽업형 마감 할인 앱 대비 무인 재고 등록과 30분 냉동 직배송이 차별점임."
    },
    {
      "category": "CORE_FEATURES",
      "content": "AI 카메라 기반 남은 식자재 자동 인식 및 경매 등록, 실시간 경매, 낙찰 즉시 냉동 탑차 배송"
    },
    {
      "category": "MVP_SCOPE",
      "content": "실시간 경매, AI 냉장고 재고 인식, 30분 냉동 직배송을 포함하고 리뷰 게시판은 제외함. 대학생 개발자 3명이 6주 안에 수도권 전역을 대상으로 정식 오픈할 계획임."
    },
    {
      "category": "FEASIBILITY",
      "content": "초기 자본 300만 원, 대학생 개발자 3명, 개발 기간 6주. AI 카메라를 주방 냉장고에 설치하고 자체 냉동 탑차 라이더가 배송하는 방식."
    }
  ],
  "missing_categories": [
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [
    {
      "type": "RISK",
      "categories": [
        "SOLUTION_STRATEGY",
        "MVP_SCOPE"
      ],
      "description": "'전국 소비자에게' 판매하면서 '수도권 전역'을 대상으로 정식 오픈한다고 했고, 낙찰 즉시 '전국 어디든 30분 안에' 배송한다고 했습니다. 전국 배송 약속과 수도권 오픈 범위가 맞지 않으며, 전국 어디든 30분 배송은 배송 가능 범위와 운영 방식에 큰 부담이 될 수 있습니다.",
      "question": "초기에는 수도권으로 배송 범위를 제한할까요, 아니면 전국 배송을 우선하되 30분 보장은 일부 지역에만 적용할까요?"
    },
    {
      "type": "RISK",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "'초기 자본 300만 원'과 '대학생 개발자 3명이 6주 안에' 실시간 경매, AI 냉장고 재고 인식, 자체 냉동 탑차 배송을 모두 포함한 정식 오픈을 계획하고 있습니다. 앱 개발뿐 아니라 카메라 설치와 냉동 배송 운영까지 함께 준비해야 해 자본과 일정에 비해 범위가 클 수 있습니다.",
      "question": "초기에는 AI 재고 인식이나 자체 냉동 배송 중 하나를 수동·제휴 방식으로 시작해 MVP 범위를 줄이는 건 어떨까요?"
    }
  ],
  "next_stage": "RISKS_AND_CONSIDERATIONS",
  "next_question": "식자재의 신선도·온도 유지나 배송 지연 같은 위험에 대비해 어떤 대응 방안을 마련할 계획인가요?"
}
```

## item_073 — `eval_a_05_well_structured_clean` (Repeat 1)

### Turn 1 · Single
```json
{
  "project_title": "코드노트",
  "message": "비전공 수험생이 정보처리기사 실기 서술형 답안의 키워드 누락을 확인하고, 오답 개념을 간격을 두고 복습하는 웹 서비스로 이해했어요. 검수 운영에서 발생할 수 있는 위험과 대응 방안을 정해 볼까요?",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "정보처리기사 실기 시험을 준비하는 비전공 대학생과 취준생을 위한 서술형 오답 노트 웹 서비스 '코드노트'"
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "비전공 수험생은 기출 서술형 문제를 풀 때 채점 기준 핵심 키워드를 놓쳐 감점되는 경우가 많음. 기존 자격증 앱은 객관식 채점만 지원하고, PDF 기출문제집은 내 답안의 키워드 누락을 자동으로 대조하기 어려움."
    },
    {
      "category": "TARGET_USER",
      "content": "정보처리기사 실기 시험을 준비하는 비전공 대학생과 취준생"
    },
    {
      "category": "USER_NEEDS",
      "content": "모범 답안과 내 답안의 핵심 개념 차이를 즉시 확인하고 취약 개념만 주기적으로 복습하길 원함."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "사용자가 서술형 답안을 입력하면 기출 채점 키워드 목록과 대조해 누락 개념만 하이라이트하고, 오답 개념을 3일·7일 간격으로 재출제함."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 객관식 자격증 앱 및 기출 PDF 대비 서술형 키워드 비교와 간격 반복 복습이 차별점임."
    },
    {
      "category": "CORE_FEATURES",
      "content": "기출 서술형 풀이 입력(답안 작성 편의), 키워드 누락 하이라이트(핵심 개념 누락 점검), 3일·7일 오답 재출제(반복 암기)"
    },
    {
      "category": "MVP_SCOPE",
      "content": "웹 기반 기출 50문항 풀이와 키워드 비교·오답 재출제만 포함하고, 커뮤니티 게시판과 모바일 앱은 제외함. 개발자 2명이 5주 안에 출시함."
    },
    {
      "category": "FEASIBILITY",
      "content": "React와 FastAPI 기반 웹으로 구현하고, 무료 웹 호스팅과 월 3만 원 이내의 LLM API 비용으로 운영함. 기출 문항 검수에 주 4시간을 투입할 제약 조건이 있음."
    },
    {
      "category": "RISKS_AND_CONSIDERATIONS",
      "content": "기출 문항 검수에 주 4시간을 투입할 제약 조건이 있음."
    }
  ],
  "missing_categories": [],
  "issues": [
    {
      "type": "RISK",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "'개발자 2명이 5주 안에' 웹 기반 기출 50문항 풀이, 키워드 비교, 오답 재출제를 구현하고 '기출 문항 검수에 주 4시간'을 투입해야 하므로, 개발과 콘텐츠 검수를 함께 진행하는 일정에 부담이 생길 수 있습니다.",
      "question": "5주 일정 안에 검수 부담을 줄이기 위해 우선 공개할 문항 수를 줄이는 쪽과 출시 기간을 늘리는 쪽 중 어느 방향을 고려하시나요?"
    }
  ],
  "next_stage": "RISKS_AND_CONSIDERATIONS",
  "next_question": "기출 문항 검수에 주 4시간만 투입할 수 있는 상황에서, 검수 지연이나 키워드 오류가 생기면 어떤 방식으로 대응할 계획인가요?"
}
```

## item_074 — `eval_a_01_sparse_idea` (Repeat 2)

### Turn 1 · Single
```json
{
  "project_title": "직장인 동네 책모임 매칭",
  "message": "직장인을 동네 독립서점의 독서 모임과 연결하는 웹 서비스로 이해했어요. 서비스가 해결하려는 구체적인 불편이나 문제는 무엇인가요?",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "직장인을 위한 동네 독립서점 독서 모임 매칭 웹 서비스"
    }
  ],
  "missing_categories": [
    "PROBLEM_DEFINITION",
    "TARGET_USER",
    "USER_NEEDS",
    "SOLUTION_STRATEGY",
    "DIFFERENTIATION",
    "CORE_FEATURES",
    "MVP_SCOPE",
    "FEASIBILITY",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "직장인들이 동네 독립서점의 독서 모임을 찾거나 참여할 때 어떤 불편을 겪고 있나요?"
}
```

## item_075 — `eval_a_02_policy_contradiction` (Repeat 2)

### Turn 1 · Single
```json
{
  "project_title": "사내 익명 HR 상담 도구",
  "message": "중견기업 직원을 위한 익명 고충 제보·HR 상담 웹 도구로, 자동 요약과 인사 평가 연계까지 포함하려는 계획으로 이해했어요. 익명성, 개인별 후속 조치, 외부 LLM 전송 간의 충돌을 먼저 정리할 필요가 있어요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "중견기업 직원을 대상으로 사내 고충을 안전하게 제보받는 웹 기반 HR 상담 도구"
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "사내 고충을 제보받는 것을 다루지만, 구체적인 문제 상황이나 기존 방식의 한계는 언급되지 않음"
    },
    {
      "category": "TARGET_USER",
      "content": "중견기업 직원"
    },
    {
      "category": "USER_NEEDS",
      "content": "직원 보호를 위해 발신자 계정이나 IP 등 개인 식별 메타데이터를 저장하지 않는 완전 익명 제보를 원함"
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "완전 익명 제보 모드로만 운영. 상담 글을 외부 상용 클라우드 LLM API로 실시간 전송해 감정 분석과 주간 요약 리포트를 자동 생성"
    },
    {
      "category": "CORE_FEATURES",
      "content": "익명 제보 접수, LLM 감정 분석 및 주간 요약 리포트 생성, 같은 팀에서 반복적으로 불만을 제출한 직원의 HR 담당자 1:1 대면 코칭 면담 자동 예약, 개인별 분기 인사 평가에 제보 태도 반영"
    },
    {
      "category": "MVP_SCOPE",
      "content": "익명 제보 접수, LLM 요약 리포트, 인사 평가 연계 포함. 급여·근태 시스템 연동 제외. 사내 IT팀 2명이 4주간 1개 부서 파일럿 웹으로 배포 예정"
    },
    {
      "category": "FEASIBILITY",
      "content": "사내 IT팀 2명이 4주간 1개 부서 파일럿 웹으로 배포할 예정"
    },
    {
      "category": "RISKS_AND_CONSIDERATIONS",
      "content": "사내 보안 규정상 임직원의 상담 텍스트는 어떤 경우에도 외부망으로 전송할 수 없음"
    }
  ],
  "missing_categories": [
    "DIFFERENTIATION"
  ],
  "issues": [
    {
      "type": "CONTRADICTION",
      "categories": [
        "SOLUTION_STRATEGY",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "'상담 텍스트는 어떤 경우에도 외부망으로 전송할 수 없는 온프레미스 환경'이라고 했지만, 동시에 '모든 상담 글은 외부 상용 클라우드 LLM API로 실시간 전송'한다고 했습니다. 두 조건은 동시에 성립할 수 없습니다.",
      "question": "사내 규정에 맞춰 온프레미스에서 분석하도록 바꾸는 방향과, 외부 LLM API 사용을 위해 보안 규정을 변경하는 방향 중 어느 쪽을 선택하시겠어요?"
    },
    {
      "type": "CONTRADICTION",
      "categories": [
        "USER_NEEDS",
        "CORE_FEATURES"
      ],
      "description": "'개인 식별 메타데이터를 일절 저장하지 않는 완전 익명 제보 모드'만 운영한다고 했지만, '같은 팀에서 반복적으로 불만을 제출한 직원'을 특정해 개인별 면담을 예약하고 평가에 반영하려면 제보와 개인 또는 반복 횟수를 연결할 수 있어야 합니다.",
      "question": "완전 익명성을 유지하는 방향과 반복 제보자를 식별해 개인별 조치를 하는 방향 중 어느 쪽을 우선하시겠어요?"
    },
    {
      "type": "RISK",
      "categories": [
        "USER_NEEDS",
        "CORE_FEATURES"
      ],
      "description": "'직원 보호를 위해' 익명 제보를 받으면서 '개인별 분기 인사 평가에 제보 태도를 가산·감점 요소로 반영'하면 직원이 제보로 인해 평가상 불이익을 우려할 수 있습니다.",
      "question": "익명 제보를 인사 평가에 반영하는 대신, 평가와 분리해 상담·조치에만 활용하는 방향을 검토하시겠어요?"
    }
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "직원들이 현재 사내 고충을 제기할 때 겪는 구체적인 어려움이나 기존 신고 방식의 한계는 무엇인가요?"
}
```

## item_076 — `eval_a_03_vague_buzzwords` (Repeat 2)

### Turn 1 · Single
```json
{
  "project_title": "MZ 초개인화 재테크",
  "message": "MZ세대의 자산 형성을 돕는 AI 기반 올인원 재테크 서비스로, 우선 주식 직접 매매 기능 없이 웹 기반 데모로 시작하려는 것으로 이해했어요. 구체적인 문제 상황과 근거를 먼저 정리해 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "MZ세대가 돈을 잘 모으도록 돕는 AI 초개인화 올인원 재테크 서비스"
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "MZ세대가 돈을 잘 모으도록 돕고자 함"
    },
    {
      "category": "TARGET_USER",
      "content": "MZ세대"
    },
    {
      "category": "USER_NEEDS",
      "content": "돈을 잘 모으고 자산을 키우고 싶어 함"
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "AI가 투자 포트폴리오를 추천하고 소비 습관을 개선하도록 돕는 방식"
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 금융 앱보다 직관적이고 똑똑한 서비스, 차별점은 압도적인 사용자 경험과 최신 AI 기술"
    },
    {
      "category": "CORE_FEATURES",
      "content": "AI 기반 투자 포트폴리오 추천, 소비 습관 개선"
    },
    {
      "category": "MVP_SCOPE",
      "content": "주식 직접 매매 기능은 제외하고 우선 웹 기반 데모로 시작할 계획"
    }
  ],
  "missing_categories": [
    "FEASIBILITY",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [
    {
      "type": "RISK",
      "categories": [
        "SOLUTION_STRATEGY",
        "CORE_FEATURES",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "'AI가 알아서 최적의 투자 포트폴리오를 추천'하는 기능은 투자 판단에 영향을 줄 수 있지만, 투자 추천의 범위나 사용자에게 제공할 때의 법적·운영상 고려 사항은 제시되지 않았습니다.",
      "question": "투자 포트폴리오 추천은 구체적인 투자 권유가 아닌 참고 정보로 제공하는 방향을 고려하시나요?"
    }
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "MZ세대가 돈을 모을 때 가장 자주 겪는 구체적인 어려움은 무엇인가요?"
}
```

## item_077 — `eval_a_01_sparse_idea` (Repeat 1)

### Turn 1 · Planner
```json
{
  "project_title": "직장인 동네 독립서점 독서 모임 매칭",
  "message": "직장인이 동네 독립서점의 독서 모임을 찾고 연결되는 웹 서비스로 이해했어요. 어떤 문제를 해결하려는지부터 함께 구체화해 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "직장인을 위한 동네 독립서점 독서 모임 매칭 웹 서비스"
    }
  ],
  "missing_categories": [
    "PROBLEM_DEFINITION",
    "TARGET_USER",
    "USER_NEEDS",
    "SOLUTION_STRATEGY",
    "DIFFERENTIATION",
    "CORE_FEATURES",
    "MVP_SCOPE",
    "FEASIBILITY",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "직장인들이 동네 독립서점의 독서 모임을 찾거나 참여할 때 겪는 구체적인 어려움은 무엇인가요?"
}
```

## item_078 — `eval_a_04_feasibility_overload` (Repeat 1)

### Turn 1 · Single
```json
{
  "project_title": "식자재 마감 경매 배송 앱",
  "message": "마감 식자재의 자동 등록과 배송을 결합한 구상이 구체적입니다. 다만 전국 30분 배송과 현재 자원·일정의 양립 가능성을 먼저 점검할 필요가 있어요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "동네 식당과 카페에서 영업 마감 직전에 남는 식자재를 전국 소비자에게 실시간 경매로 저렴하게 판매하는 모바일 앱. AI 카메라로 재고를 자동 인식하고 자체 냉동 탑차 라이더가 배송함."
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "식당은 남은 식자재의 폐기 비용이 큼. 기존 마감 할인 앱은 소비자가 매장에 직접 픽업해야 해 번거롭고, 판매자가 재고를 매번 수동 등록해야 하는 한계가 있음."
    },
    {
      "category": "TARGET_USER",
      "content": "판매자는 동네 식당과 카페, 구매자는 전국 소비자임."
    },
    {
      "category": "USER_NEEDS",
      "content": "식당은 남은 식자재의 폐기 비용을 줄이고 재고 등록의 번거로움을 덜고자 함. 소비자는 저렴한 식자재를 매장에 직접 가지 않고 받아보려는 니즈가 언급됨."
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "주방 냉장고에 설치한 AI 카메라가 남은 식자재를 자동 인식해 실시간 경매에 올리고, 낙찰 즉시 자체 냉동 탑차 라이더가 배송함."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 매장 픽업형 마감 할인 앱과 비교해 무인 재고 등록과 30분 냉동 직배송을 차별점으로 제시함."
    },
    {
      "category": "CORE_FEATURES",
      "content": "실시간 경매, AI 카메라를 통한 냉장고 재고 자동 인식, 자체 냉동 탑차 라이더 배송."
    },
    {
      "category": "MVP_SCOPE",
      "content": "포함 기능: 실시간 경매, AI 냉장고 재고 인식, 30분 냉동 직배송. 제외 기능: 리뷰 게시판."
    },
    {
      "category": "FEASIBILITY",
      "content": "초기 자본 300만 원과 대학생 개발자 3명으로 6주 안에 수도권 전역을 대상으로 정식 오픈할 계획임. AI 카메라와 자체 냉동 탑차 라이더를 활용할 예정임."
    }
  ],
  "missing_categories": [
    "RISKS_AND_CONSIDERATIONS"
  ],
  "issues": [
    {
      "type": "RISK",
      "categories": [
        "SOLUTION_STRATEGY",
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "수도권 전역을 대상으로 하면서 낙찰 즉시 전국 어디든 30분 안에 배송한다고 했지만, 초기 자본 300만 원과 대학생 개발자 3명만으로 자체 냉동 탑차 배송망을 마련하고 운영할 계획은 제시되지 않았습니다. 목표 배송 범위·시간과 언급된 자원이 양립하기 어려울 가능성이 큽니다.",
      "question": "초기에는 배송 지역이나 30분 배송 약속을 어떤 범위로 제한할 계획인가요?"
    },
    {
      "type": "RISK",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "실시간 경매, AI 냉장고 재고 인식, 30분 냉동 직배송을 모두 포함한 정식 오픈을 6주 안에 하려 하지만, 300만 원과 개발자 3명으로 이를 구현·운영하는 데 필요한 구체적인 구현 방법이나 준비 계획은 언급되지 않았습니다.",
      "question": "6주 안에 세 기능을 모두 정식 오픈하기 위해 이미 확보한 기술이나 운영 자원이 있나요?"
    }
  ],
  "next_stage": "RISKS_AND_CONSIDERATIONS",
  "next_question": "AI가 식자재를 잘못 인식하거나 냉동 배송이 지연되는 상황에 어떻게 대응할 계획인가요?"
}
```
