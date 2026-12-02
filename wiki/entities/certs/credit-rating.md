---
title: 신용평가등급
type: entity
entity_type: cert
nature: 갱신
sources: [proposal-univ-c, rfp]
facts: [company.credit_rating]
confidence: low
visibility: 내부
created: 2026-11-27
updated: 2026-12-01
---

# 신용평가등급

## 개요

예시 공고의 정량평가(10점)는 신용평가등급으로 매긴다[^1]. 폴더에는 확인서가 없고 지난 제안서에 등급만 적혀 있다.

## 핵심 값

| 항목 | 값 | 상태 | 근거 |
|---|---|---|---|
| 등급 `{{fact:company.credit_rating}}` | B0 | 확정 — [[conflicts/company-credit-rating]] | [^2] |
| 확인서 | 없음 | 최근년도 확인서 필요 | [^3] |

## 이력

| 항목 | 값 | 적용 시점 | 근거 |
|---|---|---|---|

바뀐 값이 아직 없다. 위키 구축(2026-11-27) 때의 값이 지금 값이다. 값이 바뀌면 옛 값을 여기에 한 행으로 옮긴다(CLAUDE.md 3.6).

## 관련 페이지

- [[concepts/evaluation-criteria]] · [[syntheses/missing-evidence]] · [[entities/company/learningmate-lab]]

## 참고 문서

<!-- refs:start -->
| 문서 | 원본 경로 | 근거 등급 | 쓴 청크 |
|---|---|---|---|
| [[sources/rfp]] | `교육생배포/자료/01_예시공고/제안요청서.hwpx` | 1 | #070, #071 |
| [[sources/proposal-univ-c]] | `교육생배포/자료/02_지난제안서/대학C_역량강화_제안서_최종.hwpx` | 5 | #050 |
<!-- refs:end -->

[^1]: `rfp#070` (문단70) · "경영상태(신용평가등급)"
[^2]: `proposal-univ-c#050` (문단50) · "B0(신용평가등급 확인서 별첨)"
[^3]: `rfp#071` (문단71) · "신용평가등급, 등급평가일 및 등급유효기간 등이 명시된 최근년도 신용평가등급확인서 제출"