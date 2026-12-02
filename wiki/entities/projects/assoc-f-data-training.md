---
title: 산업 협회 F 회원사 재직자 데이터 활용 교육 위탁
type: entity
entity_type: project
nature: 누적
record_key: 산업 협회 F / 회원사 재직자 데이터 활용 교육 위탁 / 2025-11-03 ~ 2025-11-07
sources: [cert-perf-assoc-f, perf-list-v3, proposal-univ-c]
facts: [perf.assoc_f.amount, perf.certificate.issue_date]
confidence: medium
visibility: 내부
created: 2026-11-27
updated: 2026-12-01
---

# 산업 협회 F 회원사 재직자 데이터 활용 교육 위탁

## 개요

산업 협회 회원사 재직자 30명에게 Python 데이터 분석과 LLM 활용 실습 교육을 5일 40시간 운영했다[^1]. 실적증명서가 있다. 대학C·연구기관D 제안서 모두 만족도 8.7/10을 적었다[^2]. 만족도 원자료는 폴더에 없다.

## 핵심 값

| 항목 | 값 | 상태 | 근거 |
|---|---|---|---|
| 기간 | 2025-11-03 ~ 2025-11-07 | 확인(D 제안서와 일치) | [^3] |
| 인원 | 30명 | 확인 | [^4] |
| 금액 `{{fact:perf.assoc_f.amount}}` | 24,000,000 (부가세 별도) | 확정 — [[conflicts/perf-assoc-f-amount]] | [^5] [^6] |
| 만족도 | 8.7/10 (제안서에만 있음) | 원자료 없음 | [^2] |
| 엑셀 중복 | 기업 시트·공공 시트 두 곳 | 이중 집계 주의 | [^7] |

## 관련 페이지

- [[sources/cert-perf-assoc-f]] · [[sources/perf-list-v3]] · [[concepts/units-and-formats]]

## 참고 문서

<!-- refs:start -->
| 문서 | 원본 경로 | 근거 등급 | 쓴 청크 |
|---|---|---|---|
| [[sources/cert-perf-assoc-f]] | `교육생배포/자료/03_회사자료/실적증명/산업협회F_실적증명서.pdf` | 1 | #001 |
| [[sources/perf-list-v3]] | `교육생배포/자료/03_회사자료/수행실적_정리_v3.xlsx` | 4 | #009, #013 |
| [[sources/proposal-univ-c]] | `교육생배포/자료/02_지난제안서/대학C_역량강화_제안서_최종.hwpx` | 5 | #067 |
<!-- refs:end -->

[^1]: `cert-perf-assoc-f#001` (p1) · "Python 데이터 분석과 LLM 활용 실습 교육(5일 40시간)"
[^2]: `proposal-univ-c#067` (문단67) · "30명 규모 실습 반으로 운영하여 만족도 8.7/10을 받음"
[^3]: `cert-perf-assoc-f#001` (p1) · "수행 기간 2025-11-03 ~ 2025-11-07"
[^4]: `cert-perf-assoc-f#001` (p1) · "수강 인원 30명"
[^5]: `cert-perf-assoc-f#001` (p1) · "계약 금액 24,000,000원(부가세 별도)"
[^6]: `perf-list-v3#013` (sheet:공공) · "회원사 재직자 데이터 활용 교육 위탁 | 2025-11 | 2025-11 | 26400000"
[^7]: `perf-list-v3#009` (sheet:기업) · "공공 시트에도 있음?"