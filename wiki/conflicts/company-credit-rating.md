---
title: 신용평가등급
type: conflict
fact_id: company.credit_rating
status: 해결
grade: 필수
nature: 갱신
kind: 값 충돌
decider: 경영지원팀장
sources: [proposal-univ-c]
facts: [company.credit_rating]
confidence: low
visibility: 내부
created: 2026-11-27
updated: 2026-11-30
---

# 신용평가등급

토큰: `{{fact:company.credit_rating}}` · 등급 **필수** · 결정권자 **경영지원팀장** · 상태 **해결**

## 질문

유효한 신용평가등급확인서의 등급과 유효기간은 무엇인가요?

## 후보 값

| 값 | 문서 | 근거 등급 | 인용 |
|---|---|---|---|
| B0 | [[sources/proposal-univ-c]] | 5 | [^1] |

## 판단 근거

- 등급을 적은 곳은 지난 제안서(등급 5)뿐이다. 확인서 원본, 평가일, 유효기간이 폴더에 없다.
- 예시 공고는 정량평가 10점을 신용평가등급으로 매긴다. 최근년도 확인서를 내야 한다.

근거 등급 규칙은 [[concepts/source-authority]]를 따른다. 위키는 값을 확정하지 않는다.

## 결정

- 상태: **해결** — 확정 값 **B0** (정합성 확인 앱 `company.credit_rating`, 버전 1)
- 결정: 채택 · 오은재 경영지원팀장 · 2026-11-29 19:54 (KST)
- 이유: 신용평가등급 기준으로 예시를 둠
- 근거: 대학C_역량강화_제안서_최종.hwpx · 표 4 일반 현황

## 영향 받는 페이지

- [[entities/certs/credit-rating]]
- [[entities/company/learningmate-lab]]
- [[concepts/evaluation-criteria]]
- [[syntheses/missing-evidence]]

## 참고 문서

| 문서 | 원본 경로 | 근거 등급 | 쓴 청크 |
|---|---|---|---|
| [[sources/proposal-univ-c]] | `교육생배포/자료/02_지난제안서/대학C_역량강화_제안서_최종.hwpx` | 5 | 각주 참조 |

[^1]: `proposal-univ-c#050` (문단50) · "B0(신용평가등급 확인서 별첨)"