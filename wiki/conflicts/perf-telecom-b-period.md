---
title: 통신 대기업 B 실적 수행 기간
type: conflict
fact_id: perf.telecom_b.period
status: 해결
resolution: 분리
split_into: [entities/projects/telecom-b-ai-course, entities/projects/telecom-b-ai-course-2023]
grade: 필수
nature: 누적
kind: 동일성 확인
decider: 경영지원팀장
sources: [cert-perf-telecom-b, perf-list-v3, proposal-univ-c, proposal-inst-d]
facts: [perf.telecom_b.period]
confidence: medium
visibility: 내부
created: 2026-11-27
updated: 2026-11-30
---

# 통신 대기업 B 실적 수행 기간 (분리됨)

토큰: `{{fact:perf.telecom_b.period}}` · 등급 **필수** · 결정권자 **경영지원팀장** · 상태 **해결(분리)**

## 질문

실제 수행 기간은 어느 것인가요? 계약서 등 추가 근거가 있으면 적어 주세요.

## 같은 대상 확인

- 대조한 키: 발주처(통신 대기업 B) · 사업명(임직원 AI 실무 역량 과정) · 계약 단위(수행 기간).
- 같은 키: 발주처, 사업명, 금액, 수료 인원은 모든 문서가 같다.
- 다른 키: 수행 기간이 2022-11-01 ~ 2023-08-31[^1]과 2023-11 ~ 2024-08[^2]로 겹치지 않는다.
- 처음 판정(2026-11-27): 이 섹션 없이 값 충돌로 만들었다(5.0 도입 전).
- 결정(2026-11-29): **다른 대상**. 경영지원팀장이 기간이 다른 별개 실적으로 결정했다. 아래 `## 결정` 참고.

## 후보 값

| 값 | 문서 | 근거 등급 | 인용 |
|---|---|---|---|
| 2022-11-01 ~ 2023-08-31 | [[sources/cert-perf-telecom-b]] | 1 | [^1] |
| 2023-11 ~ 2024-08 | [[sources/perf-list-v3]] | 4 | [^2] |
| 2023.11 ~ 2024.08 (10개월) | [[sources/proposal-univ-c]] | 5 | [^3] |
| 2023.11. ~ 2024.8. | [[sources/proposal-inst-d]] | 5 | [^4] |

## 판단 근거

- 발주처가 발급한 실적증명서(등급 1)는 2022-11-01 ~ 2023-08-31이다.
- 엑셀과 제안서 2건은 모두 2023-11 ~ 2024-08로, 정확히 1년 뒤다. 처음 정리할 때 엑셀 값이 제안서로 퍼졌을 가능성(추정)만 적었고, 같은 발주처가 다시 맡긴 별개 계약일 가능성은 적지 않았다. 이 페이지는 '같은 실적인가'를 먼저 묻지 않고 값 충돌로 만든 사례다(2026-11-30 스키마 수정 계기, CLAUDE.md 5.0).
- 금액 65,000,000원과 210명은 모든 문서가 같다.
- 증명서 기간이면 2026-11 기준 '최근 3년' 경계(2023-11)에 걸린다. 인정 범위가 바뀔 수 있다([[concepts/performance-recognition]]).

근거 등급 규칙은 [[concepts/source-authority]]를 따른다. 위키는 값을 확정하지 않는다.

## 결정

- 상태: **해결(분리)** — 값 충돌이 아니라 서로 다른 실적 2건 (정합성 확인 앱 `perf.telecom_b.period`, 버전 1, 앱 상태 분리필요)
- 둘 다 맞음: 오은재 경영지원팀장 · 2026-11-29 19:51 (KST) · 기한이 다른  두 개의 다른 실적임
- 분리 결과:
  - 1차 2022-11-01 ~ 2023-08-31, 실적증명서 있음 → [[entities/projects/telecom-b-ai-course]] (새 fact ID 후보 `perf.telecom_b_2022.period`)
  - 2차 2023-11 ~ 2024-08, 엑셀·제안서만 있음, 증명서 없음 → [[entities/projects/telecom-b-ai-course-2023]] (새 fact ID 후보 `perf.telecom_b_2023.period`)
- 남은 일: 새 fact ID를 기준 데이터에 등록할지, 2차 실적증명서를 받을지 사람이 정한다.

## 영향 받는 페이지

- [[entities/projects/telecom-b-ai-course]]
- [[entities/projects/telecom-b-ai-course-2023]]
- [[sources/perf-list-v3]]
- [[sources/proposal-univ-c]]
- [[sources/proposal-inst-d]]

## 참고 문서

| 문서 | 원본 경로 | 근거 등급 | 쓴 청크 |
|---|---|---|---|
| [[sources/cert-perf-telecom-b]] | `교육생배포/자료/03_회사자료/실적증명/통신대기업B_실적증명서.pdf` | 1 | 각주 참조 |
| [[sources/perf-list-v3]] | `교육생배포/자료/03_회사자료/수행실적_정리_v3.xlsx` | 4 | 각주 참조 |
| [[sources/proposal-univ-c]] | `교육생배포/자료/02_지난제안서/대학C_역량강화_제안서_최종.hwpx` | 5 | 각주 참조 |
| [[sources/proposal-inst-d]] | `교육생배포/자료/02_지난제안서/연구기관D_전문인력양성_제안서_최종_수정2.hwpx` | 5 | 각주 참조 |

[^1]: `cert-perf-telecom-b#001` (p1) · "수행 기간 2022-11-01 ~ 2023-08-31"
[^2]: `perf-list-v3#001` (sheet:기업) · "2023-11 ~ 2024-08"
[^3]: `proposal-univ-c#067` (문단67) · "10개월간 210명이 수료한"
[^4]: `proposal-inst-d#153` (문단153) · "2023.11.~2024.8."