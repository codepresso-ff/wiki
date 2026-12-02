---
title: 누적 수강생 수
type: conflict
fact_id: company.students_total
status: 해결
grade: 재확인
nature: 고정
kind: 값 충돌
decider: 경영지원팀장
sources: [company-profile-2025, draft-revised, proposal-inst-d, draft-ai]
facts: [company.students_total]
confidence: low
visibility: 내부
created: 2026-11-27
updated: 2026-11-30
---

# 누적 수강생 수

토큰: `{{fact:company.students_total}}` · 등급 **재확인** · 결정권자 **경영지원팀장** · 상태 **해결**

## 질문

21,000명(2025-12 기준)을 지금도 쓸 수 있나요? 집계 근거는 무엇인가요?

## 후보 값

| 값 | 문서 | 근거 등급 | 인용 |
|---|---|---|---|
| 21,000명 (2025-12) | [[sources/company-profile-2025]] | 4 | [^1] |
| 21,000명 (2025-12) | [[sources/draft-revised]] | 6 | [^2] |
| 25,000명 | [[sources/proposal-inst-d]] | 5 | [^3] |
| 5만 명 이상 | [[sources/draft-ai]] | 6 | [^4] |

## 판단 근거

- 회사소개서와 서하늘 매니저 수정본은 21,000명(2025-12)으로 같다.
- 연구기관D 제안서는 기준일 없이 25,000명이다.
- AI 초안의 5만 명은 근거가 없다. 플랫폼 누적 가입자 58,000명과 섞인 것으로 보인다(추정).

근거 등급 규칙은 [[concepts/source-authority]]를 따른다. 위키는 값을 확정하지 않는다.

## 결정

- 상태: **해결** — 확정 값 **21,000명 (2025-12)** (정합성 확인 앱 `company.students_total`, 버전 1)
- 결정: 채택 · 오은재 경영지원팀장 · 2026-11-29 19:58 (KST)
- 이유: 사내 집계 데이터 기준
- 근거: 회사소개서_2025.pdf · 주요 수치

## 영향 받는 페이지

- [[entities/company/learningmate-lab]]
- [[sources/draft-ai]]
- [[sources/proposal-inst-d]]

## 참고 문서

| 문서 | 원본 경로 | 근거 등급 | 쓴 청크 |
|---|---|---|---|
| [[sources/company-profile-2025]] | `교육생배포/자료/03_회사자료/회사소개서_2025.pdf` | 4 | 각주 참조 |
| [[sources/draft-revised]] | `교육생배포/자료/05_작성참고/사업이해_수정본.hwpx` | 6 | 각주 참조 |
| [[sources/proposal-inst-d]] | `교육생배포/자료/02_지난제안서/연구기관D_전문인력양성_제안서_최종_수정2.hwpx` | 5 | 각주 참조 |
| [[sources/draft-ai]] | `교육생배포/자료/05_작성참고/사업이해_AI초안.docx` | 6 | 각주 참조 |

[^1]: `company-profile-2025#001` (p1) · "누적 수강생 21,000명 2025년 12월"
[^2]: `draft-revised#005` (문단5) · "누적 수강생은 21,000명(2025년 12월 기준)임"
[^3]: `proposal-inst-d#146` (문단146) · "누적 수강생은 25,000명임"
[^4]: `draft-ai#001` (문단1) · "누적 수강생 5만 명 이상"