[English](README.md) · [简体中文](README.zh-CN.md) · [**한국어**](README.ko.md) · [Русский](README.ru.md)

# 중국 여행 가이드

국제 방문자가 중국 본토에서 실행 가능한 공식 1차 출처 우선 도움을 받을 수 있게 하면서, 변동성이 있거나 안전에 중대한 사실에 대해 근거 없는 확신을 제시하지 않는 Codex용 Agent Skill입니다.

> **상태 및 최신성:** 이 저장소에는 관리되는 안내와 정책 스냅샷이 포함되어 있으며, 이를 보장하지는 않습니다. 입국 심사, 결제, 교통, 영업시간, 의료 정보, 긴급 연락처 및 예약 규정은 변경될 수 있습니다. 행동하기 전에 여행에 중대한 세부 사항을 최신 공식 출처로 확인하세요.

## 이 Skill이 필요한 이유

여행 질문의 답변은 지금 유용하면서도 추가 확인이 필요한 사항을 솔직하게 밝혀야 합니다. 이 Skill은 방문자의 상황을 실용적인 다음 단계로 바꾸고, 결과를 바꿀 수 있는 조건을 명시하며, 오래된 정보를 확정된 사실처럼 제시하는 대신 적절한 공식 기관을 안내합니다.

## 지원 범위

| 영역 | Skill의 역할 | 내장 안전장치 |
| --- | --- | --- |
| 비자 및 입국 | 여권, 목적, 날짜, 경로, 입국 지점 및 이후 여행을 바탕으로 가능한 입국 경로를 평가합니다. | 필수 사실이 없으면 **자격 판단 불가**를 사용합니다. 최종 입국 허가는 이민 당국이 결정합니다. |
| 결제 | 모바일 결제, 해외 카드, 현금 및 은행 카드 대안을 설정하고 문제를 해결하도록 돕습니다. | 변동될 수 있는 한도, 수수료 또는 지원 카드에 관해 언급하기 전 최신 공식 출처를 확인합니다. |
| 철도 및 지역 교통 | 12306 이용, 역 세부 사항 및 지역 교통 계획을 설명합니다. | 시간표, 요금, 예약 규정 및 역 절차를 실시간 정보로 취급합니다. |
| 번역 | 눈에 보이는 여행 관련 텍스트를 번역하고 실용적인 의사소통 카드를 만드는 것을 돕습니다. | 모호한 텍스트는 추측하지 않고 표시하며, 확인 없이는 알레르기 안전을 약속하지 않습니다. |
| 의약품 포장 번역 | 판독 가능한 라벨, 성분, 용법, 경고 및 승인 세부 사항을 번역합니다. | 개인 맞춤 복용량, 상호작용 평가 또는 안전성 확인을 제공하지 않습니다. |
| 긴급 상황 | 즉각적인 안전 조치와 안정적인 전국 긴급 안내를 우선합니다. | 영어 가능 상담원을 보장하지 않으며, 안전한 통역 대안을 제안합니다. |
| 외국인 여행자 영사 지원 | 여권 분실 같은 사건 뒤 여행자를 자국 대사관 또는 영사관으로 안내합니다. | 여행자 본국 정부의 최신 공식 페이지에서 대사관 연락처를 확인해야 합니다. |
| 여행 일정 | 시간 계획, 예약 확인 및 대안을 포함한 현실적인 경로 제안을 만듭니다. | 운영사의 실시간 요구 사항을 확인하고, 휴관·지연·매진에 대비한 대안을 포함합니다. |

## 빠른 시작

가장 쉬운 설치 방법은 공개 Agent Skills 설치 프로그램을 사용하는 것입니다.

```bash
npx skills add plaxkk/china-travel-guide --skill china-travel-guide -g -a codex -y
```

`npx skills`를 사용할 때 `-g`를 생략하면 전역 Codex skills 디렉터리 대신 현재 프로젝트의 에이전트별 Skill 디렉터리에 설치됩니다.

종속성 없이 Codex에 수동으로 설치하려면 다음을 사용하세요.

```bash
git clone https://github.com/plaxkk/china-travel-guide.git
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
cp -R china-travel-guide/skills/china-travel-guide "${CODEX_HOME:-$HOME/.codex}/skills"
```

설치 프로그램이 관리하는 복사본을 업데이트하려면 다음을 사용하세요.

```bash
npx skills update -g china-travel-guide
```

수동 설치의 경우 저장소를 다시 pull한 뒤 Skill 디렉터리를 다시 복사하세요.

## 사용해 보기

Codex에서 다음 프롬프트를 사용하세요.

```text
`$china-travel-guide` Skill을 사용해 내 여권, 경로, 날짜 및 목적이 중국 본토 무비자 입국 요건을 충족할 가능성이 있는지 확인해 줘.
`$china-travel-guide` Skill을 사용해 내 해외 카드가 Alipay에서 작동하지 않는 이유를 진단하고 실용적인 대안을 알려 줘.
`$china-travel-guide` Skill을 사용해 베이징 5일 여행을 계획하고 공식 1차 출처에서 실시간 예약 요건을 확인해 줘.
`$china-travel-guide` Skill을 사용해 상하이에서 내 여권을 도난당한 뒤의 대응을 도와줘. 긴급 조치를 먼저 제시해 줘.
```

## 작동 방식

이 Skill은 [`SKILL.md`](skills/china-travel-guide/SKILL.md)에서 시작하여 질문과 관련된 리소스를 점진적으로 불러옵니다. 여기에는 [`data/`](skills/china-travel-guide/data/)의 관리되는 정책 및 여행 데이터, [`references/`](skills/china-travel-guide/references/)의 공식 출처 등록부, [`scripts/`](skills/china-travel-guide/scripts/)의 검증 도우미, [`tests/`](skills/china-travel-guide/tests/)의 동작 및 단위 테스트가 포함됩니다.

이 저장소는 [`.codex-plugin/plugin.json`](.codex-plugin/plugin.json)을 통해 Skill 전용 Codex 플러그인으로 패키징되며, 매니페스트는 `./skills/`를 Skill 컬렉션 디렉터리로 노출합니다.

동적으로 변하는 운영 질문의 경우 [공식 출처 등록부](skills/china-travel-guide/references/official-sources.md)에서 시작한 다음 관련 당국의 현재 페이지를 확인합니다. 응답은 확인된 사실, 조건부 결론 및 누락된 정보를 구분합니다.

## 안전 및 신뢰 모델

- 최신 공식 확인 결과가 포함된 스냅샷과 충돌하면 최신 공식 확인을 권위 있는 정보로 취급하고 불일치를 알립니다.
- 필수 사실과 최신 출처가 뒷받침할 때까지 입국, 안전, 금전 및 당일 여행 안내를 조건부로 유지합니다.
- 생명이나 안전에 즉각적인 위협이 있으면 긴급 조치를 먼저 제시합니다. 조사나 일정 세부 사항 때문에 지연하지 않습니다.
- 의약품 포장은 텍스트가 보이고 판독 가능할 때만 번역합니다. 개인 복용량, 약물 상호작용 및 적합성은 면허를 갖춘 약사 또는 임상의가 다뤄야 합니다.
- 영사 지원에는 여행자 본국 정부의 공식 공관 페이지를 사용합니다. 중국의 12308 서비스를 외국인 여행자 영사 보호로 간주하지 않습니다.

## 저장소 구조

```text
.codex-plugin/
└── plugin.json                     # Codex 플러그인 매니페스트
skills/
└── china-travel-guide/
    ├── SKILL.md                    # 런타임 지침 및 리소스 라우팅
    ├── agents/openai.yaml          # Codex용 Skill 메타데이터
    ├── data/                       # 관리되는 정책, 긴급, 문구 및 경로 스냅샷
    ├── references/                 # 공식 출처 등록부
    ├── scripts/                    # Skill 검증기
    └── tests/                      # 동작 사례 목록 및 Skill 단위 테스트
tests/
└── test_plugin_layout.py           # 저장소 패키징 통합 테스트
```

## 검증

저장소 루트에서 다음 검사를 실행하세요. 처음 두 명령은 환경에 따라 달라질 수 있는 로컬 Codex 시스템 Skill 경로를 사용합니다.

```bash
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/plugin-creator/scripts/validate_plugin.py" .
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" skills/china-travel-guide
python3 skills/china-travel-guide/scripts/validate_skill.py
python3 skills/china-travel-guide/scripts/validate_visa_policies.py
python3 -m unittest discover -s skills/china-travel-guide/tests -v
python3 -m unittest discover -s tests -v
```

체크인된 산출물을 기준으로 이 저장소에는 현재 동작 사례 18개와 Skill 및 저장소 패키징 검사를 아우르는 단위 테스트 9개가 있습니다. 이는 목록 수이며, 커버리지 주장이 아닙니다.

## 데이터 최신성

정책 관리자는 업데이트의 출발점으로 [공식 출처 등록부](skills/china-travel-guide/references/official-sources.md)를 사용해야 합니다. 여행에 중대한 변경마다 출처 URL, 출처 날짜 및 확인일을 업데이트한 후, 현재 공식 페이지가 여전히 해당 안내를 뒷받침하는지 확인하세요.

## 기여하기

기여는 관리되는 스냅샷과 실시간 공식 확인의 구분을 보존해야 합니다. 여행에 중대한 안내를 변경할 때는 출처 URL, 출처 날짜 및 확인일을 포함하고, 관련 데이터 또는 참고 파일을 업데이트하며, 변경을 열기 전에 [검증](#검증) 섹션의 모든 검증기를 실행하세요. `README.md`가 기준이 되는 정본이며, README를 변경할 때는 같은 풀 리퀘스트에서 네 가지 언어판을 모두 함께 업데이트해야 합니다.

## 면책 조항

이 저장소는 독립적이며 정부 기관, OpenAI, 교통 운영사, 대사관 또는 의료 제공자와 제휴하지 않습니다. 이 저장소는 이민 당국, 법률 자문가, 임상의, 약사, 응급 구조대원 또는 영사관 직원을 대체하지 않습니다.

## 라이선스

현재 오픈 소스 라이선스는 포함되어 있지 않습니다. 저장소 소유자가 라이선스를 추가하지 않는 한 모든 권리는 보유됩니다.
