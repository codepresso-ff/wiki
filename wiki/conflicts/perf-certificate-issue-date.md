---
title: 실적증명서 발급일
type: conflict
fact_id: perf.certificate.issue_date
status: 미해결
grade: 필수
nature: 누적
kind: 값 충돌
decider: 경영지원팀장
sources: [cert-perf-assoc-f, cert-perf-telecom-b, bid-notice]
facts: [perf.certificate.issue_date]
confidence: low
visibility: 내부
created: 2026-11-27
updated: 2026-11-30
---

# ⚠ 실적증명서 발급일

토큰: `{{fact:perf.certificate.issue_date}}` · 등급 **필수** · 결정권자 **경영지원팀장** · 상태 **미해결**

## 질문

발급일을 확인할 수 있나요? 제출 기준에 맞는 증명서를 다시 발급받아야 하나요?

## 후보 값

| 값 | 문서 | 근거 등급 | 인용 |
|---|---|---|---|
| (발급일 없음) 산업 협회 F | [[sources/cert-perf-assoc-f]] | 1 | [^1] |
| (발급일 없음) 통신 대기업 B | [[sources/cert-perf-telecom-b]] | 1 | [^2] |
| 기준: 입찰참가 기준일 6개월 이내 발급 | [[sources/bid-notice]] | 1 | [^3] |

## 판단 근거

- 보유한 증명서 2건에 발급일이 없다.
- 예시 공고는 6개월 이내 발급분을 요구하므로 재발급이 필요한지 확인해야 한다.

근거 등급 규칙은 [[concepts/source-authority]]를 따른다. 위키는 값을 확정하지 않는다.

## 결정

- 상태: **미해결** · 보류 — 결정권자가 판단을 미룸 (정합성 확인 앱 `perf.certificate.issue_date`, 버전 1)
- 보류: 오은재 경영지원팀장 · 2026-11-29 19:52 (KST) · 발급일을 확인할 수 없음
- 다음 단계: 근거가 생기면 정합성 확인 앱에서 다시 결정한다.

## 영향 받는 페이지

- [[entities/projects/telecom-b-ai-course]]
- [[entities/projects/assoc-f-data-training]]
- [[concepts/performance-recognition]]
- [[syntheses/missing-evidence]]

## 참고 문서

| 문서 | 원본 경로 | 근거 등급 | 쓴 청크 |
|---|---|---|---|
| [[sources/cert-perf-assoc-f]] | `교육생배포/자료/03_회사자료/실적증명/산업협회F_실적증명서.pdf` | 1 | 각주 참조 |
| [[sources/cert-perf-telecom-b]] | `교육생배포/자료/03_회사자료/실적증명/통신대기업B_실적증명서.pdf` | 1 | 각주 참조 |
| [[sources/bid-notice]] | `교육생배포/자료/01_예시공고/입찰공고문(유의서 포함).hwp` | 1 | 각주 참조 |

[^1]: `cert-perf-assoc-f#001` (p1) · "위와 같이 용역을 수행하였음을 증명합니다."
[^2]: `cert-perf-telecom-b#001` (p1) · "위와 같이 용역을 수행하였음을 증명합니다."
[^3]: `bid-notice#017` (문단17) · "실적증명서는 입찰참가 기준일로부터 6개월 이내 발급된 서류를 제출하는 것을 원칙으로 한다"