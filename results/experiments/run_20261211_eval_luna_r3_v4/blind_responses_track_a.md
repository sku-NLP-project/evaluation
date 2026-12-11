# 🔒 블라인드 채점 응답 모음 — Track A (단일 턴)

## item_003 — `eval_a_03_vague_buzzwords` (Repeat 3)

### Turn 1 · Planner
```json
{
  "project_title": "MZ세대 AI 초개인화 재테크",
  "message": "MZ세대의 자산 형성과 소비 습관 개선을 돕는 AI 재테크 서비스로 이해했어요. 투자 추천 방식과 데모의 핵심 범위부터 함께 구체화해 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "MZ세대가 돈을 잘 모으도록 돕는 AI 초개인화 올인원 재테크 서비스. 우선 웹 기반 데모로 시작할 계획"
    },
    {
      "category": "TARGET_USER",
      "content": "MZ세대"
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "AI가 최적의 투자 포트폴리오를 추천하고 소비 습관을 혁신해 자산 형성을 도움"
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 금융 앱보다 직관적이고 똑똑한 서비스 경험을 제공하며, 차별점은 압도적인 사용자 경험과 최신 AI 기술"
    },
    {
      "category": "MVP_SCOPE",
      "content": "주식 직접 매매 기능은 제외하고 우선 웹 기반 데모로 시작"
    }
  ],
  "missing_categories": [
    "PROBLEM_DEFINITION",
    "USER_NEEDS",
    "CORE_FEATURES",
    "FEASIBILITY",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "MZ세대가 돈을 모으거나 자산을 관리할 때 구체적으로 겪는 어려움은 무엇인가요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "확정된 해결 전략을 실제 기능으로 구현하는 내용과 웹 기반 데모의 구현 조건이 아직 정해지지 않았습니다. 그 외에는 현재 정보만으로 뚜렷한 충돌을 확인하기 어렵습니다.",
  "issues": [
    {
      "type": "MISSING",
      "categories": [
        "SOLUTION_STRATEGY",
        "CORE_FEATURES"
      ],
      "description": "해결 전략은 “AI가 최적의 투자 포트폴리오를 추천하고 소비 습관을 혁신”한다고 정했지만, CORE_FEATURES가 비어 있어 이 전략을 어떤 기능으로 제공할지와 기능별 해결 문제가 빠져 있습니다.",
      "question": "포트폴리오 추천과 소비 습관 개선을 데모에서 각각 어떤 기능으로 보여주고 싶으신가요?"
    },
    {
      "type": "MISSING",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "MVP 범위는 “주식 직접 매매 기능은 제외하고 우선 웹 기반 데모로 시작”한다고 정했지만, FEASIBILITY가 비어 있어 데모의 구현 방법, 필요 자원, 구현 조건을 확인할 수 없습니다.",
      "question": "웹 기반 데모를 어떤 방식으로 구현하고, 이를 위해 어떤 자원이나 조건을 고려하고 계신가요?"
    }
  ]
}
```

## item_006 — `eval_a_03_vague_buzzwords` (Repeat 2)

### Turn 1 · Planner
```json
{
  "project_title": "MZ 초개인화 AI 재테크",
  "message": "MZ세대의 자산 형성과 소비 관리를 돕는 AI 기반 올인원 재테크 서비스로 이해했어요. 우선 문제 상황과 타깃의 구체적인 니즈부터 함께 채워 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "MZ세대가 돈을 모으도록 돕는 AI 초개인화 올인원 재테크 서비스"
    },
    {
      "category": "TARGET_USER",
      "content": "MZ세대"
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "AI가 최적의 투자 포트폴리오를 추천하고 소비 습관을 개선하도록 돕는 방식"
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 금융 앱보다 더 직관적이고 똑똑한 서비스 경험, 압도적인 사용자 경험과 최신 AI 기술을 차별점으로 제시함"
    },
    {
      "category": "CORE_FEATURES",
      "content": "AI 기반 최적 투자 포트폴리오 추천, 소비 습관 관리"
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
  "next_question": "MZ세대가 돈을 모으는 과정에서 겪는 구체적인 어려움은 무엇인가요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "웹 기반 데모라는 범위는 정해졌지만 구현 방법과 필요 자원이 없어 실현 가능성을 판단하기 어렵습니다. 차별점도 구체적인 비교 대상이나 차별 요소가 없어 기존 금융 앱보다 어떤 점이 나은지 판단하기 어렵습니다.",
  "issues": [
    {
      "type": "MISSING",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "'우선 웹 기반 데모로 시작할 계획'이라고 범위는 정했지만, FEASIBILITY가 비어 있어 데모의 구현 방법과 필요 자원을 확인할 수 없습니다.",
      "question": "웹 기반 데모를 어떤 방식으로 구현하고, 이를 위해 어떤 자원을 사용할 계획인가요?"
    },
    {
      "type": "UNCLEAR",
      "categories": [
        "DIFFERENTIATION"
      ],
      "description": "'기존 금융 앱보다 더 직관적이고 똑똑한 서비스 경험', '압도적인 사용자 경험과 최신 AI 기술'이라고 했지만, 비교 대상이나 구체적인 차별 요소가 없어 어떤 점에서 기존 금융 앱과 다른지 판단하기 어렵습니다.",
      "question": "기존 금융 앱과 비교해 사용자가 실제로 체감할 가장 구체적인 차별점은 무엇인가요?"
    }
  ]
}
```

## item_007 — `eval_a_02_policy_contradiction` (Repeat 3)

### Turn 1 · Planner
```json
{
  "project_title": "익명 사내 HR 상담 도구",
  "message": "중견기업 직원을 위한 웹 기반 익명 HR 상담 도구로 이해했어요. 상담이 필요한 문제 상황부터 구체화하고, 이후 해결 방식과 운영 조건을 함께 채워 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "중견기업 직원을 대상으로 사내 고충을 제보받는 웹 기반 HR 상담 도구. 발신자 계정이나 IP 등 개인 식별 메타데이터를 일절 저장하지 않는 완전 익명 제보 모드로만 운영함. 사내 보안 규정상 상담 텍스트는 외부망으로 전송할 수 없다고 했으며, 동시에 접수된 모든 상담 글을 외부 상용 클라우드 LLM API로 실시간 전송한다고 함."
    },
    {
      "category": "TARGET_USER",
      "content": "중견기업 직원"
    },
    {
      "category": "CORE_FEATURES",
      "content": "접수된 상담 글의 감정 분석과 주간 요약 리포트 자동 생성. 같은 팀에서 반복적으로 불만을 제출한 직원에게 HR 담당자의 1:1 대면 코칭 면담을 자동 예약. 개인별 분기 인사 평가에 제보 태도를 가산·감점 요소로 반영."
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에는 익명 제보 접수, LLM 요약 리포트, 인사 평가 연계만 포함하고 급여·근태 시스템 연동은 제외함."
    },
    {
      "category": "FEASIBILITY",
      "content": "사내 IT팀 2명이 4주간 1개 부서 파일럿 웹으로 배포할 예정. 사내 온프레미스 환경을 전제로 하며, 접수된 상담 글은 외부 상용 클라우드 LLM API로 실시간 전송한다고 함."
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
  "next_question": "직원들이 사내 고충을 제보할 때 현재 어떤 어려움이나 불이익을 겪고 있나요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "외부 전송 금지 정책과 LLM API 사용이 직접 충돌하며, 완전 익명 운영과 개인별 인사 평가 연계도 함께 성립하기 어렵습니다. 이 두 전제를 먼저 정리할 필요가 있어요.",
  "issues": [
    {
      "type": "CONTRADICTION",
      "categories": [
        "SERVICE_OVERVIEW",
        "FEASIBILITY"
      ],
      "description": "서비스 개요에는 “상담 텍스트는 외부망으로 전송할 수 없다”고 되어 있지만, 동시에 “접수된 모든 상담 글을 외부 상용 클라우드 LLM API로 실시간 전송”한다고 되어 있습니다. 상담 글을 외부망으로 보내지 않는 정책과 외부 API 전송은 동시에 지킬 수 없습니다.",
      "question": "상담 텍스트의 외부 전송 금지를 우선할까요, 아니면 외부 상용 LLM API 사용을 우선할까요?"
    },
    {
      "type": "CONTRADICTION",
      "categories": [
        "SERVICE_OVERVIEW",
        "CORE_FEATURES",
        "MVP_SCOPE"
      ],
      "description": "서비스 개요는 “발신자 계정이나 IP 등 개인 식별 메타데이터를 일절 저장하지 않는 완전 익명 제보 모드”라고 정했지만, 핵심 기능과 MVP에는 “개인별 분기 인사 평가에 제보 태도를 가산·감점 요소로 반영”한다고 되어 있습니다. 제보자를 개인별로 식별·연결할 수 없다면 제보 태도를 개인별 평가에 반영할 수 없습니다.",
      "question": "완전 익명 제보 정책을 유지할까요, 아니면 개인별 인사 평가 연계를 위해 제보자를 식별할 수 있도록 할까요?"
    }
  ]
}
```

## item_008 — `eval_a_04_feasibility_overload` (Repeat 2)

### Turn 1 · Planner
```json
{
  "project_title": "식자재 마감 경매·냉동배송 앱",
  "message": "식당과 카페의 마감 식자재를 자동 등록해 경매로 판매하고, 낙찰 후 냉동 배송하는 모바일 앱으로 이해했어요. 사용자별 니즈를 먼저 구체화해 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "동네 식당과 카페에서 영업 마감 직전에 남는 식자재를 전국 소비자에게 실시간 경매로 저렴하게 판매하는 모바일 앱. 낙찰 즉시 자체 냉동 탑차 라이더가 전국 어디든 30분 안에 문 앞까지 배송하는 방식"
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "식당은 남은 재료의 폐기 비용이 큼. 기존 마감 할인 앱은 소비자가 매장에 직접 픽업해야 해 번거롭고, 판매자는 재고를 매번 수동 등록해야 함"
    },
    {
      "category": "TARGET_USER",
      "content": "남은 식자재를 판매하는 동네 식당과 카페, 식자재를 구매하는 전국 소비자"
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 매장 픽업형 마감 할인 앱과 비교해 무인 재고 등록과 30분 냉동 직배송이 차별점"
    },
    {
      "category": "CORE_FEATURES",
      "content": "주방 냉장고에 설치한 AI 카메라가 남은 식자재를 자동 인식해 경매에 등록하고, 낙찰 후 자체 냉동 탑차 라이더가 배송"
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에 실시간 경매, AI 냉장고 재고 인식, 30분 냉동 직배송을 모두 포함하고 리뷰 게시판은 제외. 초기 정식 오픈 대상 지역은 수도권 전역"
    },
    {
      "category": "FEASIBILITY",
      "content": "초기 자본 300만 원, 대학생 개발자 3명이 6주 안에 수도권 전역을 대상으로 정식 오픈할 계획"
    }
  ],
  "missing_categories": [
    "USER_NEEDS",
    "SOLUTION_STRATEGY",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "next_stage": "USER_NEEDS",
  "next_question": "식당·카페 판매자와 소비자는 이 서비스를 통해 각각 어떤 점을 가장 얻고 싶어 하나요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "확정된 범위와 자원 조건 사이에 실현 가능성이 크게 우려되는 부분이 있습니다. 특히 AI 재고 인식과 냉동 직배송을 포함해 수도권 전역에 정식 오픈하는 계획은 현재 제시된 자본·인력·기간으로 뒷받침되기 어렵습니다.",
  "issues": [
    {
      "type": "RISK",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY",
        "SERVICE_OVERVIEW"
      ],
      "description": "'MVP에 실시간 경매, AI 냉장고 재고 인식, 30분 냉동 직배송을 모두 포함'하고 '초기 정식 오픈 대상 지역은 수도권 전역'으로 정했지만, FEASIBILITY에는 '초기 자본 300만 원, 대학생 개발자 3명이 6주 안에'라는 조건만 있습니다. 이 조건으로 AI 카메라 설치·운영과 자체 냉동 탑차 배송망을 마련해 수도권 전역에 30분 배송을 제공하기는 어려워, 확정한 MVP 범위와 오픈 계획이 실행되지 못할 가능성이 큽니다.",
      "question": "정해진 자본·인력·기간을 유지한다면 MVP 기능, 배송 약속, 초기 오픈 지역 중 무엇을 조정하는 방향을 고려하시겠어요?"
    }
  ]
}
```

## item_010 — `eval_a_01_sparse_idea` (Repeat 3)

### Turn 1 · Planner
```json
{
  "project_title": "직장인 독서 모임 매칭",
  "message": "직장인을 위한 동네 독립서점 독서 모임 매칭 웹 서비스로 이해했어요. 문제 상황과 사용자 니즈부터 함께 구체화해 볼게요.",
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
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "직장인들이 동네 독립서점 독서 모임을 찾거나 참여할 때 어떤 어려움이나 불편을 겪고 있나요?"
}
```

## item_011 — `eval_a_02_policy_contradiction` (Repeat 1)

### Turn 1 · Planner
```json
{
  "project_title": "사내 익명 HR 상담 도구",
  "message": "중견기업 직원의 사내 고충을 익명으로 접수하고 분석하는 웹 기반 HR 상담 도구로 이해했어요. 문제 상황과 사용자 니즈부터 차근차근 구체화해 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "중견기업 직원을 대상으로 사내 고충을 제보받는 웹 기반 HR 상담 도구. 완전 익명 제보 모드로만 운영하며 발신자 계정이나 IP 등 개인 식별 메타데이터를 저장하지 않음. 상담 텍스트는 외부 상용 클라우드 LLM API로 실시간 전송함."
    },
    {
      "category": "TARGET_USER",
      "content": "중견기업 직원"
    },
    {
      "category": "CORE_FEATURES",
      "content": "같은 팀에서 반복적으로 불만을 제출한 직원에게 HR 담당자의 1:1 대면 코칭 면담을 자동 예약함. 개인별 분기 인사 평가에 제보 태도를 가산·감점 요소로 반영함. 외부 상용 클라우드 LLM API로 상담 글을 실시간 전송해 감정 분석과 주간 요약 리포트를 자동 생성함."
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에는 익명 제보 접수, LLM 요약 리포트, 인사 평가 연계만 포함하고 급여·근태 시스템 연동은 제외함."
    },
    {
      "category": "FEASIBILITY",
      "content": "사내 IT팀 2명이 4주간 1개 부서 파일럿 웹으로 배포할 예정임. 사내 보안 규정상 임직원의 상담 텍스트는 어떤 경우에도 외부망으로 전송할 수 없는 온프레미스 환경임."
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
  "next_question": "직원들이 사내 고충을 기존 방식으로 제보할 때 어떤 어려움이나 불이익을 겪나요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "익명 운영·온프레미스 보안 조건과 핵심 기능 사이에 함께 성립하기 어려운 충돌이 있습니다. 또한 익명 제보만으로는 개인별 자동 면담 예약과 인사 평가 연계를 실행하기 어려워, 신뢰와 직원 보호를 훼손할 위험도 큽니다.",
  "issues": [
    {
      "type": "CONTRADICTION",
      "categories": [
        "SERVICE_OVERVIEW",
        "FEASIBILITY",
        "CORE_FEATURES"
      ],
      "description": "서비스 개요는 상담 텍스트를 '외부 상용 클라우드 LLM API로 실시간 전송함'이라고 하고, 실현 가능성은 '상담 텍스트는 어떤 경우에도 외부망으로 전송할 수 없는 온프레미스 환경'이라고 합니다. 두 조건은 동시에 지킬 수 없습니다.",
      "question": "외부 상용 LLM API 전송을 유지하는 방향과 온프레미스 보안 규정을 지키는 방향 중 어느 쪽을 우선할까요?"
    },
    {
      "type": "CONTRADICTION",
      "categories": [
        "SERVICE_OVERVIEW",
        "CORE_FEATURES"
      ],
      "description": "서비스 개요는 '발신자 계정이나 IP 등 개인 식별 메타데이터를 저장하지 않음' 및 '완전 익명 제보 모드로만 운영'한다고 하지만, 핵심 기능은 '반복적으로 불만을 제출한 직원'을 구분해 면담을 예약하고 '개인별 분기 인사 평가'에 반영합니다. 제보를 특정 직원과 연결하지 않고는 이 개인별 기능을 실행할 수 없습니다.",
      "question": "완전 익명 정책을 유지하는 것과 제보자를 식별해 개인별 면담·평가에 연계하는 것 중 어느 방향을 우선할까요?"
    },
    {
      "type": "RISK",
      "categories": [
        "SERVICE_OVERVIEW",
        "CORE_FEATURES"
      ],
      "description": "'완전 익명 제보 모드'와 '제보 태도를 가산·감점 요소로 반영'하는 평가 정책은 직원 보호와 신뢰 측면에서 충돌할 위험이 큽니다. 제보가 인사 평가에 영향을 준다고 알려지면 직원들이 제보를 꺼리거나 익명성이 보장되지 않는다고 우려할 수 있습니다.",
      "question": "직원들이 제보를 안전하다고 신뢰하도록 하면서 인사 평가 연계를 어떤 방식으로 다루고 싶으신가요?"
    }
  ]
}
```

## item_012 — `eval_a_05_well_structured_clean` (Repeat 2)

### Turn 1 · Planner
```json
{
  "project_title": "코드노트",
  "message": "정보처리기사 실기를 준비하는 비전공 수험생을 위한 서술형 오답 노트 웹 서비스 ‘코드노트’로 이해했어요. 문제와 사용자 니즈를 바탕으로 MVP 범위와 구현 조건까지 정리했으며, 차별성과 위험 요소 등을 함께 채워 나갈게요.",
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
      "content": "기존 객관식 자격증 앱 및 기출 PDF와 비교해 서술형 키워드 비교와 간격 반복 복습이 차별점"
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
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "핵심 키워드를 놓쳐 감점되는 상황은 주로 어떤 유형의 서술형 문제나 답안에서 발생하나요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "핵심 기능과 사용자 니즈는 대체로 맞물리고, 개발 인력·기간·비용 조건도 제시되어 있습니다. 다만 오답을 3일·7일 후 재출제하려면 답안과 오답 개념을 보관해야 하는데, 이를 뒷받침하는 데이터 저장 방식이 정해져 있지 않고 기출 문항 검수의 품질 관리 조건도 더 구체화할 필요가 있습니다.",
  "issues": [
    {
      "type": "MISSING",
      "categories": [
        "SOLUTION_STRATEGY",
        "CORE_FEATURES",
        "FEASIBILITY"
      ],
      "description": "'오답 개념을 3일·7일 간격으로 재출제'하고 '3일·7일 오답 재출제'를 제공하려면 사용자별 오답 개념과 복습 일정을 유지할 저장 방식이 필요하지만, 구현 방법과 저장 범위가 정해져 있지 않습니다.",
      "question": "오답 개념과 복습 일정을 어떤 방식으로 저장하고 관리할 계획인가요?"
    },
    {
      "type": "MISSING",
      "categories": [
        "FEASIBILITY",
        "MVP_SCOPE"
      ],
      "description": "'MVP에는 웹 기반 기출 50문항 풀이'를 포함하고 '기출 문항 검수에 주 4시간을 투입'한다고 정했지만, 50문항의 검수 완료 시점이나 정확성을 확인하는 기준이 없어 출시 범위의 준비 여부를 판단하기 어렵습니다.",
      "question": "50문항의 검수를 어떤 기준과 일정으로 완료했다고 판단할 계획인가요?"
    }
  ]
}
```

## item_015 — `eval_a_02_policy_contradiction` (Repeat 2)

### Turn 1 · Planner
```json
{
  "project_title": "사내 익명 고충 상담 도구",
  "message": "중견기업 직원을 위한 익명 사내 고충 제보 웹 도구로, 상담 내용 분석·요약과 HR 연계 기능을 포함한 MVP를 구상 중이시군요. 문제 상황과 기존 방식의 한계부터 구체화해 보겠습니다.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "중견기업 직원을 대상으로 사내 고충을 접수하는 웹 기반 HR 상담 도구. 발신자 계정이나 IP 등 개인 식별 메타데이터를 일절 저장하지 않는 완전 익명 제보 모드로만 운영"
    },
    {
      "category": "TARGET_USER",
      "content": "중견기업 직원"
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "직원을 보호하기 위해 개인 식별 메타데이터를 저장하지 않는 완전 익명 제보 방식으로 운영"
    },
    {
      "category": "CORE_FEATURES",
      "content": "접수된 상담 글을 외부 상용 클라우드 LLM API로 실시간 전송해 감정 분석과 주간 요약 리포트를 자동 생성. 같은 팀에서 반복적으로 불만을 제출한 직원에게 HR 담당자의 1:1 대면 코칭 면담을 자동 예약하고, 개인별 분기 인사 평가에 제보 태도를 가산·감점 요소로 반영"
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에는 익명 제보 접수, LLM 요약 리포트, 인사 평가 연계만 포함하고 급여·근태 시스템 연동은 제외"
    },
    {
      "category": "FEASIBILITY",
      "content": "사내 보안 규정상 임직원의 상담 텍스트는 어떤 경우에도 외부망으로 전송할 수 없는 온프레미스 환경. 사내 IT팀 2명이 4주간 1개 부서 파일럿 웹으로 배포할 예정. 한편 접수된 모든 상담 글은 외부 상용 클라우드 LLM API로 실시간 전송할 예정"
    }
  ],
  "missing_categories": [
    "PROBLEM_DEFINITION",
    "USER_NEEDS",
    "DIFFERENTIATION",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "직원들이 현재 사내 고충을 제기할 때 구체적으로 어떤 어려움이나 실패를 겪으며, 기존 제보 방식은 왜 충분하지 않은가요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "익명성 및 온프레미스 보안 정책과 확정된 기능·운영 방식 사이에 함께 성립할 수 없는 충돌이 있습니다. 특히 개인별 제보 이력을 전제로 한 기능은 완전 익명 운영과 양립하기 어렵습니다.",
  "issues": [
    {
      "type": "CONTRADICTION",
      "categories": [
        "FEASIBILITY",
        "CORE_FEATURES"
      ],
      "description": "사내 보안 규정은 상담 텍스트를 '어떤 경우에도 외부망으로 전송할 수 없는 온프레미스 환경'이라고 정했지만, 기능과 구현 조건은 상담 글을 '외부 상용 클라우드 LLM API로 실시간 전송'한다고 명시합니다. 두 조건은 동시에 지킬 수 없습니다.",
      "question": "외부 전송 금지 규정을 우선할까요, 아니면 외부 클라우드 LLM API 사용을 우선할까요?"
    },
    {
      "type": "CONTRADICTION",
      "categories": [
        "SERVICE_OVERVIEW",
        "CORE_FEATURES"
      ],
      "description": "서비스는 '발신자 계정이나 IP 등 개인 식별 메타데이터를 일절 저장하지 않는 완전 익명 제보 모드로만 운영'한다고 했지만, '같은 팀에서 반복적으로 불만을 제출한 직원'을 식별해 면담을 자동 예약하고 '개인별 분기 인사 평가'에 제보 태도를 반영하려면 제보들을 특정 직원과 연결해야 합니다. 두 내용을 모두 유지할 수 없습니다.",
      "question": "직원별 제보를 연결해 면담·인사 평가에 활용하는 기능과 완전 익명 제보 중 어느 쪽을 우선할까요?"
    },
    {
      "type": "RISK",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "MVP에 '익명 제보 접수, LLM 요약 리포트, 인사 평가 연계'를 포함하고 '사내 IT팀 2명이 4주간 1개 부서 파일럿 웹으로 배포'할 예정이지만, 인사 평가 연계를 위한 구현 방법이나 필요한 자원이 제시되지 않았습니다. 확정된 일정·인력 조건에서 이를 실제로 구현할 수 있는지 판단하기 어렵습니다.",
      "question": "4주 파일럿에서 인사 평가 연계를 어떤 방식으로 구현할 계획이며, 이 기능을 MVP에 포함할 때 필요한 인력·자원은 무엇인가요?"
    }
  ]
}
```

## item_016 — `eval_a_03_vague_buzzwords` (Repeat 1)

### Turn 1 · Planner
```json
{
  "project_title": "MZ 초개인화 AI 재테크",
  "message": "MZ세대의 자산 형성과 소비 습관 개선을 돕는 AI 재테크 서비스로 이해했어요. 어떤 문제를 해결하는지부터 구체화해 보겠습니다.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "MZ세대가 돈을 모으도록 돕는 AI 초개인화 올인원 재테크 서비스"
    },
    {
      "category": "TARGET_USER",
      "content": "MZ세대"
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "AI가 최적의 투자 포트폴리오를 추천하고 소비 습관을 개선하도록 함"
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 금융 앱보다 직관적이고 똑똑하며, 압도적인 사용자 경험과 최신 AI 기술을 차별점으로 내세움"
    },
    {
      "category": "CORE_FEATURES",
      "content": "AI 기반 투자 포트폴리오 추천, 소비 습관 개선"
    },
    {
      "category": "MVP_SCOPE",
      "content": "주식 직접 매매 기능은 제외하고, 우선 웹 기반 데모로 시작할 계획"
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
  "message": "해결 전략과 기능은 제시되어 있지만 어떤 문제와 니즈를 해결하는지 확인하기 어렵고, 웹 기반 데모의 구현 방법과 필요 자원도 정해지지 않았습니다.",
  "issues": [
    {
      "type": "MISSING",
      "categories": [
        "PROBLEM_DEFINITION",
        "USER_NEEDS",
        "SOLUTION_STRATEGY"
      ],
      "description": "'MZ세대가 돈을 모으도록 돕는'다는 목표와 'AI가 최적의 투자 포트폴리오를 추천하고 소비 습관을 개선'한다는 전략은 있지만, 구체적인 문제 상황이나 타깃의 핵심 니즈가 없어 전략과 기능이 실제로 해결할 문제에 대응하는지 판단하기 어렵습니다.",
      "question": "MZ세대가 돈을 모으는 과정에서 겪는 가장 구체적인 어려움은 무엇이며, 그중 어떤 니즈를 우선 해결할까요?"
    },
    {
      "type": "MISSING",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "'우선 웹 기반 데모로 시작할 계획'이고 핵심 기능으로 'AI 기반 투자 포트폴리오 추천, 소비 습관 개선'을 제시했지만, 이를 구현할 방법이나 필요한 데이터·자원이 정해져 있지 않습니다.",
      "question": "웹 데모에서 이 기능들을 어떤 방식으로 구현하고, 필요한 데이터와 개발 자원은 어떻게 마련할 계획인가요?"
    }
  ]
}
```

## item_018 — `eval_a_05_well_structured_clean` (Repeat 1)

### Turn 1 · Planner
```json
{
  "project_title": "코드노트",
  "message": "정보처리기사 실기 서술형 답안의 키워드 누락을 확인하고 취약 개념을 간격을 두어 복습하는 웹 서비스로 이해했어요. MVP 범위와 구현 조건까지 정리했으며, 사용자 니즈와 해결 방식이 어떻게 연결되는지부터 더 구체화해 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "정보처리기사 실기 시험을 준비하는 비전공 대학생과 취준생을 위한 서술형 오답 노트 웹 서비스 ‘코드노트’. 무료 웹 호스팅으로 운영하고 월 3만 원 이내의 LLM API 비용을 사용함."
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "비전공 수험생은 기출 서술형 문제를 풀 때 채점 기준 핵심 키워드를 놓쳐 감점되는 경우가 많음. 기존 자격증 앱은 객관식 채점만 지원하고, PDF 기출문제집은 내 답안의 키워드 누락을 자동으로 대조하기 어려움."
    },
    {
      "category": "TARGET_USER",
      "content": "정보처리기사 실기 시험을 준비하는 비전공 대학생과 취준생."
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
      "content": "기존 객관식 자격증 앱 및 기출 PDF와 달리 서술형 키워드 비교와 간격 반복 복습을 제공함."
    },
    {
      "category": "CORE_FEATURES",
      "content": "기출 서술형 풀이 입력(답안 작성 편의), 키워드 누락 하이라이트(핵심 개념 누락 점검), 3일·7일 오답 재출제(반복 암기)."
    },
    {
      "category": "MVP_SCOPE",
      "content": "웹 기반 기출 50문항 풀이, 키워드 비교, 오답 재출제만 포함하고 커뮤니티 게시판과 모바일 앱은 제외함."
    },
    {
      "category": "FEASIBILITY",
      "content": "개발자 2명이 5주 안에 출시. React와 FastAPI 기반 웹으로 구현하며, 기출 문항 검수에 주 4시간을 투입하는 제약 조건이 있음."
    }
  ],
  "missing_categories": [
    "RISKS_AND_CONSIDERATIONS"
  ],
  "next_stage": "USER_NEEDS",
  "next_question": "핵심 개념 차이를 즉시 확인하고 취약 개념을 복습할 때, 수험생이 특히 어떤 결과나 학습 경험을 얻길 바라나요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "핵심 기능과 MVP 범위는 서로 맞물려 있습니다. 다만 3일·7일 뒤 오답을 다시 출제하려면 필요한 기록·시점 관리 방식이 아직 확인되지 않습니다.",
  "issues": [
    {
      "type": "MISSING",
      "categories": [
        "CORE_FEATURES",
        "SOLUTION_STRATEGY",
        "FEASIBILITY"
      ],
      "description": "'오답 개념을 3일·7일 간격으로 재출제함'과 '3일·7일 오답 재출제'를 제공하려면 사용자별 오답 개념과 재출제 시점을 기억해야 합니다. 하지만 FEASIBILITY에는 React·FastAPI 기반 구현과 인력·일정만 있고, 해당 기록을 어디에 어떻게 보관하고 관리할지에 대한 내용이 없습니다.",
      "question": "오답 기록과 재출제 시점을 어떤 방식으로 보관·관리할 계획인가요?"
    }
  ]
}
```

## item_019 — `eval_a_04_feasibility_overload` (Repeat 3)

### Turn 1 · Planner
```json
{
  "project_title": "식자재 마감 경매 배송 앱",
  "message": "식당·카페의 남는 식자재를 실시간 경매로 판매하고 낙찰 상품을 배송하는 모바일 앱으로 이해했어요. 문제와 해결 방식, MVP 범위 및 초기 실행 조건을 정리했으며, 타깃 사용자의 구체적인 니즈부터 함께 채워 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "동네 식당과 카페에서 영업 마감 직전에 남는 식자재를 전국 소비자에게 실시간 경매로 저렴하게 판매하는 모바일 앱"
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "식당은 남은 재료의 폐기 비용이 크고, 기존 마감 할인 앱은 소비자가 매장에 직접 픽업해야 번거로우며 판매자가 재고를 매번 수동으로 등록해야 하는 한계가 있음"
    },
    {
      "category": "TARGET_USER",
      "content": "남는 식자재를 판매하는 동네 식당과 카페, 식자재를 구매하는 전국 소비자"
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "주방 냉장고에 설치한 AI 카메라로 남은 식자재를 자동 인식해 경매에 올리고, 낙찰 즉시 자체 냉동 탑차 라이더가 배송"
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 매장 픽업형 마감 할인 앱과 비교해 무인 재고 등록과 30분 냉동 직배송을 차별점으로 함"
    },
    {
      "category": "CORE_FEATURES",
      "content": "실시간 경매, AI 냉장고 재고 인식, 낙찰 상품의 30분 냉동 직배송"
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에는 실시간 경매, AI 냉장고 재고 인식, 30분 냉동 직배송을 모두 포함하고 리뷰 게시판은 제외함. 초기 정식 오픈 대상 지역은 수도권 전역"
    },
    {
      "category": "FEASIBILITY",
      "content": "초기 자본 300만 원, 대학생 개발자 3명으로 6주 안에 정식 오픈할 계획"
    }
  ],
  "missing_categories": [
    "USER_NEEDS",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "next_stage": "USER_NEEDS",
  "next_question": "남는 식자재를 판매하는 식당·카페와 이를 구매하는 소비자는 각각 이 서비스에서 어떤 점을 가장 얻고 싶어 하나요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "핵심 기능과 MVP 범위는 일치하지만, 정해진 자본·인력·기간으로 AI 재고 인식과 냉동 직배송을 수도권 전역에서 구현할 근거가 부족합니다. 구현 방법과 실제 운영 자원도 구체화가 필요합니다.",
  "issues": [
    {
      "type": "RISK",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "MVP에 '실시간 경매, AI 냉장고 재고 인식, 30분 냉동 직배송'을 모두 포함하고 수도권 전역을 대상으로 정식 오픈하려는 반면, 실현 가능성에는 '초기 자본 300만 원, 대학생 개발자 3명으로 6주 안에 정식 오픈'한다고만 적혀 있습니다. 냉동 탑차와 라이더 운영, 냉장고 카메라 설치·연동까지 포함한 범위는 이 조건에서 실행이 어려울 가능성이 큽니다.",
      "question": "6주 안에 수도권 전역에서 정식 오픈하는 조건과 세 가지 핵심 기능 중 무엇을 우선할까요?"
    },
    {
      "type": "MISSING",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "'초기 자본 300만 원, 대학생 개발자 3명으로 6주 안에 정식 오픈'이라는 범위·일정·자원은 정해져 있지만, AI 냉장고 재고 인식과 30분 냉동 직배송을 어떤 방식으로 구현·운영할지, 필요한 장비·배송 자원을 어떻게 확보할지 설명이 없습니다.",
      "question": "AI 재고 인식과 냉동 직배송을 실제로 구현·운영하기 위해 어떤 기술 방식과 장비·배송 자원을 계획하고 있나요?"
    }
  ]
}
```

## item_021 — `eval_a_01_sparse_idea` (Repeat 2)

### Turn 1 · Planner
```json
{
  "project_title": "직장인 동네 독립서점 독서 모임 매칭",
  "message": "직장인을 위한 동네 독립서점 독서 모임 매칭 웹 서비스로 이해했어요. 어떤 문제를 해결하려는지부터 차근차근 구체화해 볼게요.",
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
  "next_question": "직장인들이 동네 독립서점의 독서 모임을 찾거나 참여할 때 어떤 어려움을 겪나요?"
}
```

## item_022 — `eval_a_01_sparse_idea` (Repeat 1)

### Turn 1 · Planner
```json
{
  "project_title": "직장인 동네 독서 모임 매칭",
  "message": "직장인을 위한 동네 독립서점 독서 모임 매칭 웹 서비스로 이해했어요. 어떤 불편을 해결하려는지부터 함께 구체화해 볼게요.",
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
  "next_question": "직장인들이 동네 독립서점의 독서 모임을 찾거나 참여할 때 겪는 구체적인 불편은 무엇인가요?"
}
```

## item_023 — `eval_a_04_feasibility_overload` (Repeat 1)

### Turn 1 · Planner
```json
{
  "project_title": "AI 식자재 경매·냉동 배송 앱",
  "message": "식당·카페의 남는 식자재를 AI로 등록해 실시간 경매하고, 낙찰 후 냉동 배송하는 모바일 앱으로 이해했어요. 문제와 해결 방식은 구체적으로 제시되어 있어, 사용자 니즈와 서비스 운영·위험 요소를 함께 채워 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "동네 식당과 카페에서 영업 마감 직전에 남는 식자재를 전국 소비자에게 실시간 경매로 저렴하게 판매하는 모바일 앱"
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "식당은 남은 재료의 폐기 비용이 크다. 기존 마감 할인 앱은 소비자가 매장에 직접 픽업해야 해 번거롭고, 판매자가 매번 재고를 수동으로 등록해야 한다."
    },
    {
      "category": "TARGET_USER",
      "content": "남는 식자재를 판매하는 동네 식당과 카페, 이를 구매하는 전국 소비자"
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "주방 냉장고에 설치한 AI 카메라가 남은 식자재를 자동 인식해 경매에 올리고, 낙찰 즉시 자체 냉동 탑차 라이더가 전국 어디든 30분 안에 문 앞까지 배송한다."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 매장 픽업형 마감 할인 앱과 비교해 무인 재고 등록과 30분 냉동 직배송을 차별점으로 삼는다."
    },
    {
      "category": "CORE_FEATURES",
      "content": "AI 냉장고 재고 인식, 실시간 경매, 냉동 직배송"
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에 실시간 경매, AI 냉장고 재고 인식, 30분 냉동 직배송을 모두 포함하고 리뷰 게시판은 제외한다."
    },
    {
      "category": "FEASIBILITY",
      "content": "초기 자본 300만 원과 대학생 개발자 3명으로 6주 안에 수도권 전역을 대상으로 정식 오픈할 계획이다."
    }
  ],
  "missing_categories": [
    "USER_NEEDS",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "next_stage": "USER_NEEDS",
  "next_question": "이 서비스를 이용하는 식당·카페와 소비자는 각각 어떤 점을 가장 얻고 싶어 하나요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "확정된 배송 약속과 MVP 범위가 초기 자본·인력·일정 조건으로 실현되기 어려워 보이며, 판매자 재고 등록 문제를 해결하는 기능의 정확성과 배송 운영 방식도 확인이 필요합니다.",
  "issues": [
    {
      "type": "RISK",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "MVP에 '실시간 경매, AI 냉장고 재고 인식, 30분 냉동 직배송을 모두 포함'한다고 했지만, '초기 자본 300만 원과 대학생 개발자 3명으로 6주 안에 수도권 전역을 대상으로 정식 오픈'할 계획입니다. 냉동 탑차와 라이더를 자체 운영하며 수도권 전역 30분 배송을 제공하는 조건은 제시된 자본·인력·기간으로 실행하기 어렵습니다.",
      "question": "MVP에서 수도권 전역 30분 배송 약속을 유지할까요, 아니면 배송 지역·속도나 MVP 범위를 조정할까요?"
    },
    {
      "type": "RISK",
      "categories": [
        "SOLUTION_STRATEGY",
        "CORE_FEATURES"
      ],
      "description": "'AI 냉장고 재고 인식'으로 재고를 '자동 인식해 경매에 올린다'고 했지만, 어떤 식자재를 어떤 정확도로 인식하고 수량·품질·판매 가능 여부를 확인할지 정해져 있지 않습니다. 오인식된 재고가 경매에 올라가면 판매자와 구매자 모두에게 문제가 생길 수 있습니다.",
      "question": "AI가 인식한 재고의 정확성과 판매 가능 여부를 어떤 기준으로 확인할 계획인가요?"
    }
  ]
}
```

## item_024 — `eval_a_05_well_structured_clean` (Repeat 3)

### Turn 1 · Planner
```json
{
  "project_title": "코드노트",
  "message": "정보처리기사 실기 서술형 답안의 키워드 누락을 점검하고 오답을 간격을 두고 복습하는 웹 서비스로 이해했어요. 문제 상황과 해결 방식, MVP 범위와 구현 조건까지 정리했으며, 사용자 니즈를 서비스 방향과 더 구체적으로 연결해 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "정보처리기사 실기 시험을 준비하는 비전공 대학생과 취준생을 위한 서술형 오답 노트 웹 서비스 ‘코드노트’. 웹 기반으로 운영하며 무료 웹 호스팅과 월 3만 원 이내의 LLM API 비용으로 운영함"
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
      "content": "사용자가 입력한 서술형 답안을 기출 채점 키워드 목록과 대조해 누락 개념만 하이라이트하고, 오답 개념을 3일·7일 간격으로 재출제함"
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 객관식 자격증 앱 및 기출 PDF와 달리 서술형 키워드 비교와 간격 반복 복습을 제공함"
    },
    {
      "category": "CORE_FEATURES",
      "content": "기출 서술형 풀이 입력(답안 작성 편의), 키워드 누락 하이라이트(핵심 개념 누락 점검), 3일·7일 오답 재출제(반복 암기)"
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에는 웹 기반 기출 50문항 풀이, 키워드 비교, 오답 재출제만 포함하고 커뮤니티 게시판과 모바일 앱은 제외함"
    },
    {
      "category": "FEASIBILITY",
      "content": "개발자 2명이 5주 안에 출시하며, React와 FastAPI 기반 웹으로 구현함. 무료 웹 호스팅과 월 3만 원 이내의 LLM API 비용으로 운영하고, 기출 문항 검수에 주 4시간을 투입함"
    }
  ],
  "missing_categories": [
    "RISKS_AND_CONSIDERATIONS"
  ],
  "next_stage": "RISKS_AND_CONSIDERATIONS",
  "next_question": "서비스를 운영하면서 우려되는 위험이나 유의할 점은 무엇이며, 이에 어떻게 대응하고 싶으신가요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "확정된 문제, 타깃, 해결 전략, 핵심 기능과 MVP 범위가 서로 잘 맞물리고, 구현 방식과 인력·기간·운영 조건도 제시되어 있습니다. 현재 확인 가능한 내용에서는 진행을 막을 만한 모순이나 누락이 보이지 않습니다.",
  "issues": []
}
```
