---
title: 기업부설연구소 인정일
type: conflict
fact_id: company.rnd_lab.recognized_on
status: 해결
grade: 필수
nature: 갱신
kind: 값 충돌
decider: 경영지원팀장
sources: [cert-rnd-lab, company-profile-2025, proposal-univ-c]
facts: [company.rnd_lab.recognized_on]
confidence: low
visibility: 내부
created: 2026-11-27
updated: 2026-11-30
---

# 기업부설연구소 인정일

토큰: `{{fact:company.rnd_lab.recognized_on}}` · 등급 **필수** · 결정권자 **경영지원팀장** · 상태 **해결**

## 질문

인정 시점은 언제인가요? 재인정 등 두 날짜의 의미가 다른가요?

## 후보 값

| 값 | 문서 | 근거 등급 | 인용 |
|---|---|---|---|
| 2022-08-17 | [[sources/cert-rnd-lab]] | 2 | [^1] |
| 2021-08 | [[sources/company-profile-2025]] | 4 | [^2] |
| 2022.08 | [[sources/proposal-univ-c]] | 5 | [^3] |

## 판단 근거

- 인정서 원본(등급 2)은 2022-08-17이다. 대학C 제안서도 2022.08이다.
- 회사소개서 연혁만 2021.08이다.

근거 등급 규칙은 [[concepts/source-authority]]를 따른다. 위키는 값을 확정하지 않는다.

## 결정

- 상태: **해결** — 확정 값 **2022-08-17** (정합성 확인 앱 `company.rnd_lab.recognized_on`, 버전 1)
- 결정: 채택 · 오은재 경영지원팀장 · 2026-11-29 19:55 (KST)
- 이유: 기업부설연구소 인정서 기준
- 근거: 기업부설연구소_인정서.pdf · 인정일

## 영향 받는 페이지

- [[entities/certs/rnd-lab]]
- [[entities/company/learningmate-lab]]
- [[sources/company-profile-2025]]

## 참고 문서

| 문서 | 원본 경로 | 근거 등급 | 쓴 청크 |
|---|---|---|---|
| [[sources/cert-rnd-lab]] | `교육생배포/자료/03_회사자료/인증_수상/기업부설연구소_인정서.pdf` | 2 | 각주 참조 |
| [[sources/company-profile-2025]] | `교육생배포/자료/03_회사자료/회사소개서_2025.pdf` | 4 | 각주 참조 |
| [[sources/proposal-univ-c]] | `교육생배포/자료/02_지난제안서/대학C_역량강화_제안서_최종.hwpx` | 5 | 각주 참조 |

[^1]: `cert-rnd-lab#001` (p1) · "인정일: 2022년 8월 17일"
[^2]: `company-profile-2025#002` (p2) · "2021.08 기업부설연구소 인정"
[^3]: `proposal-univ-c#055` (문단55) · "기업부설연구소 인정"