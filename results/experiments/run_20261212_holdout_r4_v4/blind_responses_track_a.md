# 🔒 블라인드 채점 응답 모음 — Track A (단일 턴)

## item_001 — `holdout_01_domain_risk_and_scope_mismatch` (Repeat 2)

### Turn 1 · Planner
```json
{
  "project_title": "안전등교",
  "message": "초등학생의 방과 후 이동을 돕는 시터 실시간 매칭 앱으로 이해했어요. 맞벌이 부모의 문제와 기능, MVP 범위 및 초기 실행 조건이 제시되어 있어요. 다음으로 타깃 부모가 가장 원하는 점을 구체화해 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "‘안전등교’는 초등학생의 방과 후 학원·집 등하원 동행 시터를 실시간 매칭해 주는 모바일 앱"
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "맞벌이 부모들은 퇴근 전 아이가 혼자 학원에 이동하는 것이 늘 불안함. 기존 지역 맘카페에서 구인해도 시터 신원 검증이 안 돼 불편함"
    },
    {
      "category": "TARGET_USER",
      "content": "전국 초등학생 맞벌이 학부모"
    },
    {
      "category": "CORE_FEATURES",
      "content": "시터 신원 검증, 아이의 실시간 GPS 이동 경로 공유, 앱 내 자동 정산 결제"
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에 시터 신원 검증, 실시간 GPS 이동 경로 공유, 앱 내 자동 정산 결제를 모두 포함하고 채팅 번역과 학습 과제 관리 기능은 제외함. 서울 마포구 1개 초등학교 학군에 한정해 정식 오픈할 예정"
    },
    {
      "category": "FEASIBILITY",
      "content": "초기 자본 200만 원과 대학생 개발자 2명으로 4주 안에 오픈할 예정"
    }
  ],
  "missing_categories": [
    "USER_NEEDS",
    "SOLUTION_STRATEGY",
    "DIFFERENTIATION",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "next_stage": "USER_NEEDS",
  "next_question": "맞벌이 부모가 아이의 방과 후 이동 동행 서비스에서 가장 중요하게 바라는 점은 무엇인가요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "아동의 위치 정보와 앱 내 결제에 관한 위험 대응이 빠져 있고, 양면 시장의 초기 확보 계획과 정식 오픈 일정의 실현 가능성도 확인이 필요합니다.",
  "issues": [
    {
      "type": "RISK",
      "categories": [
        "CORE_FEATURES",
        "MVP_SCOPE",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "'초등학생'의 '실시간 GPS 이동 경로 공유'와 '시터 신원 검증'을 제공하지만, 아동·위치 정보의 수집과 공유에 필요한 보호자 동의·정보 보호 방안이나 안전사고 시 책임 대응이 적혀 있지 않습니다. 또한 '앱 내 자동 정산 결제'에 필요한 결제·정산 관련 운영 및 책임 검토도 확인되지 않습니다.",
      "question": "아동의 위치 정보와 시터 검증, 결제·정산에서 발생할 수 있는 개인정보·안전·운영 책임을 각각 어떻게 검토하고 대응할 계획인가요?"
    },
    {
      "type": "RISK",
      "categories": [
        "SERVICE_OVERVIEW",
        "MVP_SCOPE",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "'시터를 실시간 매칭'하는 서비스로 '서울 마포구 1개 초등학교 학군'에서 정식 오픈하려면 해당 지역의 학부모와 시터를 함께 확보해야 하지만, 초기 이용자 확보 방안이 없습니다. 한쪽만 충분히 확보되지 않으면 매칭이 성립하지 않을 수 있습니다.",
      "question": "정식 오픈 전에 해당 학군의 학부모와 시터를 각각 어떻게 확보하고, 초기 매칭이 원활하지 않을 때는 어떻게 대응할 계획인가요?"
    },
    {
      "type": "RISK",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "'시터 신원 검증, 실시간 GPS 이동 경로 공유, 앱 내 자동 정산 결제'를 모두 포함한 MVP를 '초기 자본 200만 원과 대학생 개발자 2명으로 4주 안에' 정식 오픈하려는 계획은 기능 구현뿐 아니라 검증·결제 연동·운영 준비까지 고려하면 일정과 자원이 빠듯해 출시가 지연되거나 핵심 기능의 준비가 부족할 가능성이 큽니다.",
      "question": "4주 안에 어떤 기능과 운영 준비까지 갖춘 상태를 정식 오픈의 기준으로 삼고, 일정이나 범위가 빠듯할 경우 무엇을 우선 조정할 계획인가요?"
    }
  ]
}
```

## item_002 — `holdout_01_domain_risk_and_scope_mismatch` (Repeat 3)

### Turn 1 · Planner
```json
{
  "project_title": "안전등교",
  "message": "방과 후 아이의 등하원 동행 시터를 실시간 매칭하는 모바일 앱으로 이해했어요. 서비스 개요와 문제 상황, 기능 및 초기 운영 조건을 정리했고, 다음으로 부모가 시터 매칭에서 가장 중요하게 바라는 점을 구체화해 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "모바일 앱 '안전등교'에서 방과 후 학원·집 등하원 동행 시터를 실시간 매칭"
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "맞벌이 부모들은 퇴근 전 아이가 혼자 학원에 이동하는 것이 불안함. 기존 지역 맘카페 구인은 시터 신원 검증이 되지 않아 불편함"
    },
    {
      "category": "TARGET_USER",
      "content": "전국 초등학생 맞벌이 학부모"
    },
    {
      "category": "CORE_FEATURES",
      "content": "시터 신원 검증, 아이의 실시간 GPS 이동 경로 공유, 앱 내 자동 정산 결제"
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에 시터 신원 검증, 아이의 실시간 GPS 이동 경로 공유, 앱 내 자동 정산 결제를 모두 포함하고, 채팅 번역과 학습 과제 관리 기능은 제외. 초기 오픈 범위는 서울 마포구 1개 초등학교 학군으로 한정"
    },
    {
      "category": "FEASIBILITY",
      "content": "초기 자본 200만 원과 대학생 개발자 2명으로 4주 안에 정식 오픈할 예정"
    }
  ],
  "missing_categories": [
    "USER_NEEDS",
    "SOLUTION_STRATEGY",
    "DIFFERENTIATION",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "next_stage": "USER_NEEDS",
  "next_question": "부모님이 등하원 동행 시터를 고르고 이용할 때 가장 중요하게 바라는 점은 무엇인가요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "MVP 기능과 초기 자원·일정 사이에 큰 실현 가능성 문제가 있고, 아동 이동 정보 및 시터 매칭·결제 운영에 필요한 안전·개인정보·책임 검토가 빠져 있습니다.",
  "issues": [
    {
      "type": "RISK",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "'시터 신원 검증, 아이의 실시간 GPS 이동 경로 공유, 앱 내 자동 정산 결제'를 모두 포함해 '대학생 개발자 2명으로 4주 안에 정식 오픈'하려는 범위는 신원 검증과 실시간 위치 공유, 결제까지 함께 구현·운영해야 하므로 초기 자본 200만 원과 일정에 비해 과도할 가능성이 큽니다.",
      "question": "4주 내 오픈을 위해 기능 범위나 출시 일정을 조정할 의향이 있으신가요? 있다면 어떤 기능을 우선할까요?"
    },
    {
      "type": "RISK",
      "categories": [
        "CORE_FEATURES",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "'아이의 실시간 GPS 이동 경로 공유'와 '시터 신원 검증'은 아동의 위치·신원 등 민감한 정보를 다루고 미성년자를 대상으로 합니다. 개인정보 동의와 보호, 신원 검증의 책임 범위 및 안전 사고 대응을 검토할 내용이 기획에 없습니다.",
      "question": "아동 위치정보와 시터 신원 확인에 대해 어떤 동의·보호 절차와 사고 대응 책임 기준을 마련할 계획인가요?"
    },
    {
      "type": "RISK",
      "categories": [
        "CORE_FEATURES",
        "MVP_SCOPE"
      ],
      "description": "'앱 내 자동 정산 결제'를 제공하고 '서울 마포구 1개 초등학교 학군'에서 시터 매칭을 오픈하려면 이용자와 시터의 초기 확보 및 결제·정산 운영이 필요하지만, 양쪽 참여자를 어떻게 확보하고 운영할지 기획에 없습니다.",
      "question": "초기 학군에서 학부모와 시터를 각각 어떻게 모집하고, 매칭이 원활하지 않을 때 어떻게 대응할 계획인가요?"
    }
  ]
}
```

## item_003 — `holdout_02_vague_buzzwords_and_fintech` (Repeat 3)

### Turn 1 · Planner
```json
{
  "project_title": "스마트세무",
  "message": "프리랜서와 1인 사업자를 위한 AI 기반 세무·금융 웹 서비스로, 절세 전략부터 세금 환급 신청과 사업자 대출 상품 중개까지 제공하는 아이디어로 이해했어요. 먼저 사용자가 겪는 문제 상황을 구체화하고, 나머지 기획 항목도 함께 채워 나갈게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "프리랜서와 1인 사업자가 세금을 최대한 돌려받고 사업 자금을 조달하도록 돕는 AI 올인원 세무·금융 웹 서비스 ‘스마트세무’"
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "AI가 최적의 절세 전략을 짜고, 세금 환급 신청부터 맞춤형 사업자 대출 상품 중개까지 원스톱으로 처리함"
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 세무 대행보다 직관적이고 스마트하며, 압도적인 사용자 경험과 최신 AI 기술을 차별점으로 내세움"
    },
    {
      "category": "CORE_FEATURES",
      "content": "AI 절세 전략 수립, 세금 환급 신청, 맞춤형 사업자 대출 상품 중개"
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에서는 법인세 신고 기능을 제외하고, 우선 베타 웹 데모로 출시할 계획"
    }
  ],
  "missing_categories": [
    "PROBLEM_DEFINITION",
    "TARGET_USER",
    "USER_NEEDS",
    "FEASIBILITY",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "프리랜서와 1인 사업자가 세금 환급이나 사업 자금 조달 과정에서 구체적으로 겪는 어려움은 무엇인가요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "세금 환급 신청과 대출 상품 중개에는 규제·책임 검토가 필요하지만 관련 위험이나 대응이 정리되어 있지 않습니다. 차별점도 구체적인 비교 대상이나 기능 없이 수식어로만 제시되어 무엇을 차별화할지 판단하기 어렵습니다.",
  "issues": [
    {
      "type": "RISK",
      "categories": [
        "CORE_FEATURES",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "'세금 환급 신청'과 '맞춤형 사업자 대출 상품 중개'를 제공한다고 확정했지만, 세무·금융 영역의 인허가나 책임 소재 등에 대한 검토 또는 대응 방안이 없습니다.",
      "question": "세금 환급 신청과 대출 상품 중개를 제공할 때 필요한 규제·인허가와 책임 범위를 어떻게 검토하고 대응할 계획인가요?"
    },
    {
      "type": "UNCLEAR",
      "categories": [
        "DIFFERENTIATION"
      ],
      "description": "'기존 세무 대행보다 직관적이고 스마트하며, 압도적인 사용자 경험과 최신 AI 기술'이라는 표현만으로는 어떤 기존 서비스와 비교해 어떤 구체적 요소가 다른지 판단하기 어렵습니다.",
      "question": "어떤 기존 서비스의 어떤 한계를 기준으로 삼고, 스마트세무가 구체적으로 무엇을 다르게 제공하나요?"
    }
  ]
}
```

## item_004 — `holdout_02_vague_buzzwords_and_fintech` (Repeat 2)

### Turn 1 · Planner
```json
{
  "project_title": "스마트세무",
  "message": "프리랜서와 1인 사업자를 위한 AI 기반 세무·금융 웹 서비스로, 절세 전략부터 환급 신청과 사업자 대출 상품 중개까지 제공하는 것으로 이해했어요. 먼저 이 서비스가 해결하려는 구체적인 문제부터 함께 채워 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "프리랜서와 1인 사업자가 세금을 최대한 돌려받고 사업 자금을 조달하도록 돕는 차세대 AI 올인원 세무·금융 웹 서비스 '스마트세무'."
    },
    {
      "category": "TARGET_USER",
      "content": "프리랜서와 1인 사업자"
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "AI가 최적의 절세 전략을 짜고 세금 환급 신청부터 맞춤형 사업자 대출 상품 중개까지 원스톱으로 처리함."
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 세무 대행보다 훨씬 직관적이고 스마트하며, 압도적인 사용자 경험과 최신 AI 기술을 차별점으로 제시함."
    },
    {
      "category": "CORE_FEATURES",
      "content": "AI 절세 전략 수립, 세금 환급 신청, 맞춤형 사업자 대출 상품 중개"
    },
    {
      "category": "MVP_SCOPE",
      "content": "법인세 신고 기능은 제외하고 우선 베타 웹 데모로 출시할 계획임."
    }
  ],
  "missing_categories": [
    "PROBLEM_DEFINITION",
    "USER_NEEDS",
    "FEASIBILITY",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "프리랜서와 1인 사업자가 세금 환급이나 사업 자금 조달 과정에서 현재 겪는 구체적인 어려움은 무엇인가요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "금융 상품 중개 기능에 필요한 규제·책임 검토가 보이지 않고, 차별점을 설명하는 표현도 구체적인 비교 기준이나 동작으로 이어지지 않습니다.",
  "issues": [
    {
      "type": "RISK",
      "categories": [
        "CORE_FEATURES",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "'맞춤형 사업자 대출 상품 중개'를 제공한다고 확정했지만, 금융 상품 중개에 필요한 인허가·책임 소재 검토나 대응 방안이 없습니다.",
      "question": "대출 상품 중개와 관련해 어떤 인허가·책임 범위를 검토하고, 이를 어떻게 대응할 계획인가요?"
    },
    {
      "type": "UNCLEAR",
      "categories": [
        "DIFFERENTIATION"
      ],
      "description": "'훨씬 직관적이고 스마트하며', '압도적인 사용자 경험', '최신 AI 기술'이라는 표현만으로는 어떤 기존 서비스와 무엇을 비교해 어떤 구체적 차이를 제공하는지 판단하기 어렵습니다.",
      "question": "어떤 기존 서비스와 비교해 사용자가 어떤 구체적인 차이를 경험하게 되는 것을 차별점으로 삼고 싶으신가요?"
    }
  ]
}
```

## item_008 — `holdout_01_domain_risk_and_scope_mismatch` (Repeat 1)

### Turn 1 · Planner
```json
{
  "project_title": "안전등교",
  "message": "전국 초등학생 맞벌이 학부모를 대상으로 시터를 매칭하는 모바일 앱으로 이해했어요. 문제 상황과 초기 운영 조건, MVP 기능까지 확인했으며, 사용자 니즈부터 구체화해 볼게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "방과 후 학원·집 등하원에 아이와 동행할 시터를 실시간 매칭해 주는 모바일 앱 ‘안전등교’"
    },
    {
      "category": "PROBLEM_DEFINITION",
      "content": "맞벌이 부모들은 퇴근 전 아이가 혼자 학원에 이동하는 것이 불안함. 기존 지역 맘카페에서 시터를 구해도 신원 검증이 안 돼 불편함."
    },
    {
      "category": "TARGET_USER",
      "content": "전국 초등학생 맞벌이 학부모"
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "방과 후 학원·집 등하원 동행 시터를 실시간 매칭함."
    },
    {
      "category": "CORE_FEATURES",
      "content": "시터 신원 검증, 아이의 실시간 GPS 이동 경로 공유, 앱 내 자동 정산 결제"
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에 시터 신원 검증, 아이의 실시간 GPS 이동 경로 공유, 앱 내 자동 정산 결제를 모두 포함하고, 채팅 번역과 학습 과제 관리 기능은 제외함. 서울 마포구 1개 초등학교 학군으로 한정해 정식 오픈할 예정."
    },
    {
      "category": "FEASIBILITY",
      "content": "초기 자본 200만 원, 대학생 개발자 2명으로 4주 안에 정식 오픈할 예정."
    }
  ],
  "missing_categories": [
    "USER_NEEDS",
    "DIFFERENTIATION",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "next_stage": "USER_NEEDS",
  "next_question": "맞벌이 학부모가 아이의 등하원 동행 시터를 이용할 때 가장 중요하게 원하는 점은 무엇인가요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "아동 동행·위치 공유·결제와 관련해 안전 및 책임 검토가 필요하고, 정식 오픈 범위와 자원·기간 사이에도 큰 부담이 있어 보여요. 전국 타깃과 단일 학군 MVP의 관계도 확인이 필요합니다.",
  "issues": [
    {
      "type": "RISK",
      "categories": [
        "CORE_FEATURES",
        "MVP_SCOPE",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "'초등학생'을 시터가 동행하고 '아이의 실시간 GPS 이동 경로 공유', '앱 내 자동 정산 결제'를 제공하지만, 위험 요소와 대응 방안이 비어 있습니다. 미성년자 동행 및 위치 정보 수집·공유에 따른 개인정보 동의, 사고 시 책임 소재, 결제·환불 기준 등을 검토할 필요가 있습니다.",
      "question": "아동 안전, 위치 정보 동의, 사고 책임 및 결제 관련 위험 중 어떤 항목을 우선 검토하고 대응할 계획인가요?"
    },
    {
      "type": "RISK",
      "categories": [
        "MVP_SCOPE",
        "FEASIBILITY"
      ],
      "description": "'시터 신원 검증, 아이의 실시간 GPS 이동 경로 공유, 앱 내 자동 정산 결제'를 모두 포함해 '서울 마포구 1개 초등학교 학군으로 한정해 정식 오픈'하려는 범위에 비해, '초기 자본 200만 원, 대학생 개발자 2명으로 4주 안에 정식 오픈'하는 조건은 구현뿐 아니라 시터 확보와 운영 준비까지 감안할 때 무리가 클 수 있습니다.",
      "question": "4주 안에 정식 오픈하기 위해 기능·운영 범위나 오픈 일정을 조정할 의향이 있나요?"
    },
    {
      "type": "MISALIGNED",
      "categories": [
        "TARGET_USER",
        "MVP_SCOPE"
      ],
      "description": "'전국 초등학생 맞벌이 학부모'를 타깃으로 정했지만, MVP는 '서울 마포구 1개 초등학교 학군으로 한정해 정식 오픈'합니다. 초기 서비스 범위와 장기 타깃의 관계가 정해져 있지 않아, 누구를 대상으로 검증하고 이후 어떻게 확대할지 맞물리지 않습니다.",
      "question": "초기 마포구 학군에서 검증한 뒤 전국으로 확대하는 계획인가요, 아니면 타깃 자체를 마포구 학부모로 한정할까요?"
    }
  ]
}
```

## item_009 — `holdout_02_vague_buzzwords_and_fintech` (Repeat 1)

### Turn 1 · Planner
```json
{
  "project_title": "스마트세무",
  "message": "프리랜서와 1인 사업자를 위한 AI 기반 세무·금융 웹 서비스로 이해했어요. 어떤 문제를 해결하려는지부터 구체화하고, 나머지 기획 항목도 함께 채워 나갈게요.",
  "drafts": [
    {
      "category": "SERVICE_OVERVIEW",
      "content": "프리랜서와 1인 사업자가 세금을 최대한 돌려받고 사업 자금을 조달하도록 돕는 AI 올인원 세무·금융 웹 서비스 ‘스마트세무’"
    },
    {
      "category": "TARGET_USER",
      "content": "프리랜서와 1인 사업자"
    },
    {
      "category": "SOLUTION_STRATEGY",
      "content": "AI가 최적의 절세 전략을 짜고 세금 환급 신청부터 맞춤형 사업자 대출 상품 중개까지 원스톱으로 처리"
    },
    {
      "category": "DIFFERENTIATION",
      "content": "기존 세무 대행보다 직관적이고 스마트한 사용자 경험과 최신 AI 기술"
    },
    {
      "category": "CORE_FEATURES",
      "content": "AI 절세 전략 수립, 세금 환급 신청, 맞춤형 사업자 대출 상품 중개"
    },
    {
      "category": "MVP_SCOPE",
      "content": "MVP에서는 법인세 신고 기능을 제외하고 우선 베타 웹 데모로 출시할 계획"
    }
  ],
  "missing_categories": [
    "PROBLEM_DEFINITION",
    "USER_NEEDS",
    "FEASIBILITY",
    "RISKS_AND_CONSIDERATIONS"
  ],
  "next_stage": "PROBLEM_DEFINITION",
  "next_question": "프리랜서와 1인 사업자가 현재 세금 환급이나 사업 자금 조달 과정에서 겪는 구체적인 어려움은 무엇인가요?"
}
```

### Turn 1 · Critic
```json
{
  "message": "대출 중개 기능을 제공할 때 필요한 규제·책임 검토와 대응이 확인되지 않습니다. 차별성을 설명하는 표현도 구체적인 비교 대상이나 동작이 없어 무엇을 차별화할지 판단하기 어렵습니다.",
  "issues": [
    {
      "type": "RISK",
      "categories": [
        "CORE_FEATURES",
        "SOLUTION_STRATEGY",
        "RISKS_AND_CONSIDERATIONS"
      ],
      "description": "'맞춤형 사업자 대출 상품 중개'와 '맞춤형 사업자 대출 상품 중개까지 원스톱으로 처리'를 제공한다고 되어 있지만, 대출 중개에 필요한 인허가·책임 소재 검토나 이용자 보호 대응이 기재되어 있지 않습니다.",
      "question": "대출 상품 중개와 관련해 어떤 규제·책임 검토와 이용자 보호 방안을 고려하고 계신가요?"
    },
    {
      "type": "UNCLEAR",
      "categories": [
        "DIFFERENTIATION"
      ],
      "description": "'기존 세무 대행보다 직관적이고 스마트한 사용자 경험과 최신 AI 기술'이라는 표현만으로는 비교 대상인 기존 세무 대행의 어떤 점을 어떤 방식으로 개선하는지 알 수 없어, 차별화 방향이 여러 가지로 해석됩니다.",
      "question": "기존 세무 대행의 어떤 한계를 어떤 구체적인 기능이나 경험으로 개선하려고 하시나요?"
    }
  ]
}
```
