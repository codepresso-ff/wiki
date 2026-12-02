---
title: 공공기관 E 계약 금액
type: conflict
fact_id: perf.public_e.amount
status: 미해결
grade: 필수
nature: 누적
kind: 값 충돌
decider: 경영지원팀장
sources: [perf-list-v3]
facts: [perf.public_e.amount]
confidence: low
visibility: 내부
created: 2026-11-27
updated: 2026-11-30
---

# ⚠ 공공기관 E 계약 금액

토큰: `{{fact:perf.public_e.amount}}` · 등급 **필수** · 결정권자 **경영지원팀장** · 상태 **미해결**

## 질문

185,000원이 맞나요? 단위가 다르다면 정확한 금액과 근거를 적어 주세요.

## 후보 값

| 값 | 문서 | 근거 등급 | 인용 |
|---|---|---|---|
| 185,000 (원) | [[sources/perf-list-v3]] | 4 | [^1] |

## 판단 근거

- 8개월 과정의 계약금액으로 185,000원은 지나치게 작다. 단위 오류(185,000,000원 또는 185,000천원)일 가능성이 있다(추정).
- 실적증명서가 없다. 대학C 제안서는 이 건의 금액을 적지 않았다.
- 2022년 건이라 2026-11 기준 '최근 3년' 밖이다.

근거 등급 규칙은 [[concepts/source-authority]]를 따른다. 위키는 값을 확정하지 않는다.

## 결정

- 상태: **미해결** · 미확인 — 아직 결정 없음 (정합성 확인 앱 `perf.public_e.amount`, 버전 0)
- 의견: 오은재 경영지원팀장 · 2026-11-29 19:54 (KST) · 확인 필요. 실적에서 제외해주세요

## 영향 받는 페이지

- [[entities/projects/public-e-data-course]]
- [[sources/perf-list-v3]]

## 참고 문서

| 문서 | 원본 경로 | 근거 등급 | 쓴 청크 |
|---|---|---|---|
| [[sources/perf-list-v3]] | `교육생배포/자료/03_회사자료/수행실적_정리_v3.xlsx` | 4 | 각주 참조 |

[^1]: `perf-list-v3#011` (sheet:공공) · "공공 데이터 분석 실무자 과정 운영 | 2022-05 | 2022-12 | 185000"