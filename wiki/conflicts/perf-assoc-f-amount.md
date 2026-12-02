---
title: 산업 협회 F 계약 금액
type: conflict
fact_id: perf.assoc_f.amount
status: 해결
grade: 필수
nature: 누적
kind: 값 충돌
decider: 경영지원팀장
sources: [cert-perf-assoc-f, perf-list-v3, proposal-univ-c]
facts: [perf.assoc_f.amount]
confidence: low
visibility: 내부
created: 2026-11-27
updated: 2026-11-30
---

# 산업 협회 F 계약 금액

토큰: `{{fact:perf.assoc_f.amount}}` · 등급 **필수** · 결정권자 **경영지원팀장** · 상태 **해결**

## 질문

기준 금액과 부가세 포함 여부는 무엇인가요? 두 시트의 항목은 같은 계약인가요?

## 후보 값

| 값 | 문서 | 근거 등급 | 인용 |
|---|---|---|---|
| 24,000,000 (부가세 별도) | [[sources/cert-perf-assoc-f]] | 1 | [^1] |
| 24,000,000 (부가세 표기 없음, 기업 시트) | [[sources/perf-list-v3]] | 4 | [^2] |
| 26,400,000 (부가세 표기 없음, 공공 시트) | [[sources/perf-list-v3]] | 4 | [^3] |
| 24,000,000 (대학C 제안서) | [[sources/proposal-univ-c]] | 5 | [^4] |

## 판단 근거

- 실적증명서(등급 1)는 24,000,000원(부가세 별도)이다.
- 26,400,000 = 24,000,000 × 1.1 이다. 공공 시트 값은 부가세 포함액일 가능성이 높다(추정).
- 같은 건이 엑셀 두 시트에 있어 실적을 합산하면 두 번 셈한다.
- 기준 데이터에는 금액과 부가세 기준을 함께 적어야 한다([[concepts/units-and-formats]]).

근거 등급 규칙은 [[concepts/source-authority]]를 따른다. 위키는 값을 확정하지 않는다.

## 결정

- 상태: **해결** — 확정 값 **24,000,000 (부가세 별도)** (정합성 확인 앱 `perf.assoc_f.amount`, 버전 1)
- 결정: 채택 · 오은재 경영지원팀장 · 2026-11-29 19:52 (KST)
- 이유: 실적증명서 기준으로 통일
- 근거: 산업협회F_실적증명서.pdf · 계약 금액

## 영향 받는 페이지

- [[entities/projects/assoc-f-data-training]]
- [[sources/perf-list-v3]]

## 참고 문서

| 문서 | 원본 경로 | 근거 등급 | 쓴 청크 |
|---|---|---|---|
| [[sources/cert-perf-assoc-f]] | `교육생배포/자료/03_회사자료/실적증명/산업협회F_실적증명서.pdf` | 1 | 각주 참조 |
| [[sources/perf-list-v3]] | `교육생배포/자료/03_회사자료/수행실적_정리_v3.xlsx` | 4 | 각주 참조 |
| [[sources/proposal-univ-c]] | `교육생배포/자료/02_지난제안서/대학C_역량강화_제안서_최종.hwpx` | 5 | 각주 참조 |

[^1]: `cert-perf-assoc-f#001` (p1) · "계약 금액 24,000,000원(부가세 별도)"
[^2]: `perf-list-v3#009` (sheet:기업) · "공공 시트에도 있음?"
[^3]: `perf-list-v3#013` (sheet:공공) · "회원사 재직자 데이터 활용 교육 위탁 | 2025-11 | 2025-11 | 26400000"
[^4]: `proposal-univ-c#067` (문단67) · "24,000,000"