---
title: 주식회사 러닝메이트랩
type: entity
entity_type: company
nature: 고정
sources: [award-ai-contest-2024, cert-rnd-lab, company-profile-2025, insurance-2512, proposal-inst-d, proposal-univ-c]
facts: [company.headcount, company.students_total, company.credit_rating, company.award.ai_contest_2024, company.rnd_lab.recognized_on, cert.iso9001.validity]
confidence: medium
visibility: 내부
created: 2026-11-27
updated: 2026-12-01
---

# 주식회사 러닝메이트랩

## 개요

기업과 공공기관 구성원의 AI 역량을 진단하고, 진단 결과에 맞춘 교육을 운영하고, AX 컨설팅을 하는 회사다[^1]. 사업은 직무 역량진단, AI 교육, AX 컨설팅 세 가지다[^2]. 자사 역량진단 솔루션과 학습 플랫폼을 함께 운영한다. 이 조합이 제안서의 차별화 근거다([[concepts/differentiators]]).

조직은 대표 아래 경영지원본부, 플랫폼사업부, 교육연구소, 교육사업본부의 4개다[^3].

## 핵심 값

| 항목 | 값 | 상태 | 근거 |
|---|---|---|---|
| 대표 | 권도윤 | 확인 | [^4] |
| 설립 | 2018-04-02 | 확인 | [^5] |
| 임직원 수 `{{fact:company.headcount}}` | 39명 (제안서 2026-10-16) | 확정 — [[conflicts/company-headcount]] | [^2] [^6] |
| 누적 수강생 `{{fact:company.students_total}}` | 21,000명 (2025-12) | 확정 — [[conflicts/company-students-total]] | [^7] |
| 학습 플랫폼 누적 가입자 | 58,000명 (2025-11) | 단일 근거 | [^8] |
| 역량진단 고객사 · 누적 진단 | 90여 개사 · 11,000건 이상 (2025-11) | 단일 근거(D 제안서와 일치) | [^9] [^10] |
| 신용평가등급 `{{fact:company.credit_rating}}` | B0 | 확정 — [[conflicts/company-credit-rating]] | [^11] |
| 매출액(2025) | 31억 원 | 확정 — [[conflicts/company-revenue-2025]] | [^12] |
| 기업교육 고객사 수(누적, 기간 제한 없음) | 30개사 이상 | 대학C 제안서 기재값. 받칠 목록 없음(엑셀 기업 시트 10건). 분리 결정 — [[conflicts/company-enterprise-client-count]] | [^13] |
| AI 교육 대상 기업·기관 수(2020~2025) | 12개 기업·기관, AI 교육 39회 | 연구기관D 제안서 기재값. 분리 결정 — [[conflicts/company-enterprise-client-count]] | [^17] |
| 보유 인증 | ISO 9001, 벤처기업, 기업부설연구소 | ISO 9001 유효기간 경과 — [[conflicts/cert-iso9001-validity]] | [^14] |
| 2024 AI 교육 경진대회 `{{fact:company.award.ai_contest_2024}}` | 최우수상(2위) | 확정 — [[conflicts/company-award-ai-contest-2024]] | [^15] |
| 기업부설연구소 인정 `{{fact:company.rnd_lab.recognized_on}}` | 2022-08-17 | 확정 — [[conflicts/company-rnd-lab-recognized-on]] | [^16] |

## 시점별 기록

고정 정보의 시점마다 값을 한 행씩 쌓는다(CLAUDE.md 3.6). 기준 시점은 값이 가리키는 날이다. 문서에 그 날이 없으면 "미기재"로 쓰고 문서 날짜를 괄호에 적는다. 지금 값은 `## 핵심 값`에 있고, 기준 데이터가 있는 값은 사람이 정한다.

| 항목 | 값 | 기준 시점 | 근거 |
|---|---|---|---|
| 임직원 수 | 42명 | 2025-11 | [^18] |
| 임직원 수 | 정규직 38명(4대보험 가입) | 2025-12 | [^19] |
| 임직원 수 | 39명 | 미기재 (대학C 제안서 2026-10-16) | [^20] |
| 임직원 수 | 총종업원수 42명 | 미기재 (연구기관D 제안서 2026-10-19) | [^21] |
| 누적 수강생 | 21,000명 | 2025-12 | [^7] |
| 누적 수강생 | 25,000명 | 미기재 (연구기관D 제안서 2026-10-19) | [^22] |
| 학습 플랫폼 누적 가입자 | 58,000명 | 2025-11 | [^8] |
| 역량진단 고객사 · 누적 진단 | 90여 개사 | 2025-11 | [^9] |
| 매출액(2025) | 31억 원 | 2025 | [^12] |
| 기업교육 고객사 수(누적, 기간 제한 없음) | 30개사 이상 | 미기재 (대학C 제안서 2026-10-16) | [^13] |
| AI 교육 대상 기업·기관 수(2020~2025) | 12개 기업·기관, AI 교육 39회 | 2020~2025 (연구기관D 제안서 2026-10-19) | [^17] |

## 관련 페이지

- 인증·수상: [[entities/certs/iso9001]] · [[entities/certs/venture]] · [[entities/certs/rnd-lab]] · [[entities/certs/ai-contest-2024-award]] · [[entities/certs/credit-rating]]
- 실적: [[entities/projects/telecom-b-ai-course]] · [[entities/projects/telecom-b-ai-course-2023]] · [[entities/projects/assoc-f-data-training]] · [[entities/projects/other-performance]]
- 사람: [[entities/people/gil-taeo]] · [[entities/people/yeon-seojin]] · [[entities/people/seok-dawon]] · [[entities/people/pyo-haram]] · [[entities/people/proposal-only-staff]]
- 입찰 결과: [[syntheses/bid-results-analysis]]

## 참고 문서

<!-- refs:start -->
| 문서 | 원본 경로 | 근거 등급 | 쓴 청크 |
|---|---|---|---|
| [[sources/award-ai-contest-2024]] | `교육생배포/자료/03_회사자료/인증_수상/상장_AI교육경진대회_2024.pdf` | 2 | #001 |
| [[sources/cert-rnd-lab]] | `교육생배포/자료/03_회사자료/인증_수상/기업부설연구소_인정서.pdf` | 2 | #001 |
| [[sources/insurance-2512]] | `교육생배포/자료/03_회사자료/인력/4대보험_가입자_요약_2512.xlsx` | 2 | #001 |
| [[sources/company-profile-2025]] | `교육생배포/자료/03_회사자료/회사소개서_2025.pdf` | 4 | #001, #002 |
| [[sources/proposal-inst-d]] | `교육생배포/자료/02_지난제안서/연구기관D_전문인력양성_제안서_최종_수정2.hwpx` | 5 | #146, #147, #152 |
| [[sources/proposal-univ-c]] | `교육생배포/자료/02_지난제안서/대학C_역량강화_제안서_최종.hwpx` | 5 | #050, #057, #062 |
<!-- refs:end -->

[^1]: `company-profile-2025#001` (p1) · "구성원이 AI를 업무에 쓸 수 있도록 역량을 진단하고"
[^2]: `company-profile-2025#001` (p1) · "임직원 42명(2025년 11월)"
[^3]: `proposal-univ-c#057` (문단57) · "경영지원본부, 플랫폼사업부, 교육연구소(R&D), 교육사업본부의 4개 조직"
[^4]: `company-profile-2025#001` (p1) · "대표 권도윤"
[^5]: `proposal-univ-c#050` (문단50) · "2018.04.02."
[^6]: `insurance-2512#001` (sheet:2025-12) · "정규직(4대보험 가입) | 38"
[^7]: `company-profile-2025#001` (p1) · "누적 수강생 21,000명 2025년 12월"
[^8]: `company-profile-2025#001` (p1) · "학습 플랫폼 누적 가입자 58,000명 2025년 11월"
[^9]: `company-profile-2025#001` (p1) · "역량진단 고객사 90여 개사 2025년 11월"
[^10]: `proposal-inst-d#146` (문단146) · "역량진단 고객사는 90여 곳이고, 누적 역량진단은 11,000건 이상임"
[^11]: `proposal-univ-c#050` (문단50) · "B0(신용평가등급 확인서 별첨)"
[^12]: `proposal-inst-d#147` (문단147) · "31억 원(2025년)"
[^13]: `proposal-univ-c#062` (문단62) · "30개사 이상의 기업교육 경험을"
[^14]: `company-profile-2025#002` (p2) · "ISO 9001(품질경영시스템), 벤처기업"
[^15]: `award-ai-contest-2024#001` (p1) · "최우수상(2위)"
[^16]: `cert-rnd-lab#001` (p1) · "인정일: 2022년 8월 17일"
[^17]: `proposal-inst-d#152` (문단152) · "2020~2025년 12개 기업·기관을 대상으로 AI 교육을 39회 운영함"
[^18]: `company-profile-2025#001` (p1) · "임직원 42명(2025년 11월)"
[^19]: `insurance-2512#001` (sheet:2025-12) · "정규직(4대보험 가입) | 38"
[^20]: `proposal-univ-c#057` (문단57) · "러닝메이트랩의 임직원은 39명이며"
[^21]: `proposal-inst-d#147` (문단147) · "총종업원수 42명"
[^22]: `proposal-inst-d#146` (문단146) · "누적 수강생은 25,000명임"