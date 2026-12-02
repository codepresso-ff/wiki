---
title: 임직원 수
type: conflict
fact_id: company.headcount
status: 해결
grade: 재확인
nature: 고정
kind: 값 충돌
decider: 경영지원팀장
sources: [company-profile-2025, insurance-2512, proposal-univ-c, proposal-inst-d]
facts: [company.headcount]
confidence: low
visibility: 내부
created: 2026-11-27
updated: 2026-11-30
---

# 임직원 수

토큰: `{{fact:company.headcount}}` · 등급 **재확인** · 결정권자 **경영지원팀장** · 상태 **해결**

## 질문

이번 제안서에 쓸 인원 수와 기준일, 포함 범위(정규직·인턴·파트타임)는 무엇인가요?

## 후보 값

| 값 | 문서 | 근거 등급 | 인용 |
|---|---|---|---|
| 42명 (2025-11) | [[sources/company-profile-2025]] | 4 | [^1] |
| 정규직 38 + 인턴 2 + 파트타임 2 (2025-12) | [[sources/insurance-2512]] | 2 | [^2] |
| 39명 (2026-10-16 제안서) | [[sources/proposal-univ-c]] | 5 | [^3] |
| 42명 (2026-10-19 제안서) | [[sources/proposal-inst-d]] | 5 | [^4] |

## 판단 근거

- 4대보험 요약(등급 2)으로는 정규직 38명, 전체 42명이다.
- 같은 달(2026-10)에 낸 제안서 두 건이 39명과 42명으로 다르다.
- 공고가 '임직원'을 어떻게 세는지에 따라 쓸 값이 달라진다. 기준(정규직만/전체)과 기준월을 함께 정해야 한다.

근거 등급 규칙은 [[concepts/source-authority]]를 따른다. 위키는 값을 확정하지 않는다.

## 결정

- 상태: **해결** — 확정 값 **39명 (제안서 2026-10-16)** (정합성 확인 앱 `company.headcount`, 버전 1)
- 결정: 채택 · 오은재 경영지원팀장 · 2026-11-29 19:46 (KST)
- 이유: 최근 제안서 기준임
- 근거: 대학C_역량강화_제안서_최종.hwpx · 표 4 일반 현황

## 영향 받는 페이지

- [[entities/company/learningmate-lab]]
- [[sources/proposal-univ-c]]

## 참고 문서

| 문서 | 원본 경로 | 근거 등급 | 쓴 청크 |
|---|---|---|---|
| [[sources/company-profile-2025]] | `교육생배포/자료/03_회사자료/회사소개서_2025.pdf` | 4 | 각주 참조 |
| [[sources/insurance-2512]] | `교육생배포/자료/03_회사자료/인력/4대보험_가입자_요약_2512.xlsx` | 2 | 각주 참조 |
| [[sources/proposal-univ-c]] | `교육생배포/자료/02_지난제안서/대학C_역량강화_제안서_최종.hwpx` | 5 | 각주 참조 |
| [[sources/proposal-inst-d]] | `교육생배포/자료/02_지난제안서/연구기관D_전문인력양성_제안서_최종_수정2.hwpx` | 5 | 각주 참조 |

[^1]: `company-profile-2025#001` (p1) · "임직원 42명(2025년 11월)"
[^2]: `insurance-2512#001` (sheet:2025-12) · "정규직(4대보험 가입) | 38"
[^3]: `proposal-univ-c#057` (문단57) · "러닝메이트랩의 임직원은 39명이며"
[^4]: `proposal-inst-d#147` (문단147) · "총종업원수 42명"