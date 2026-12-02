---
title: 실적 인정 기준
type: concept
sources: [bid-notice, rfp]
facts: [perf.certificate.issue_date]
confidence: high
visibility: 내부
created: 2026-11-27
updated: 2026-11-27
---

# 실적 인정 기준

## 정의

제안서의 "유사 실적"으로 인정받는 조건이다. 공고마다 다르므로 그 공고의 문구를 따른다. 아래는 예시 공고 기준이다.

## 규칙

1. **기간:** 최근 3년 사업실적을 쓴다[^1]. 2026-11 기준이면 대략 2023-11 이후 건이다.
2. **증빙:** 실적증명서는 입찰참가 기준일로부터 6개월 이내 발급분이 원칙이다[^2].
3. **사실성:** 모든 기재 사항은 객관적으로 입증할 수 있어야 한다. 허위가 드러나면 선정이 무효가 된다[^3].
4. **금액:** 부가세 포함·별도를 함께 적는다([[concepts/units-and-formats]]).

## 적용 예

| 실적 | 인정 여부(예시 공고) | 이유 |
|---|---|---|
| [[entities/projects/assoc-f-data-training]] | 인정 후보 | 2025-11, 증명서 있음. 발급일 확인 필요 |
| [[entities/projects/telecom-b-ai-course]] | 제외 가능성 높음 | 2022-11 ~ 2023-08, 증명서 있음. 최근 3년 시작(2023-11) 전에 끝남 |
| [[entities/projects/telecom-b-ai-course-2023]] | 증빙 필요 | 2023-11 ~ 2024-08, 기간은 범위 안. 이 기간 증명서 없음 |
| [[entities/projects/public-e-data-course]] | 제외 | 2022년 |
| [[entities/projects/regional-youth-ai-dev-2020]] | 제외 | 2020년 |
| [[entities/projects/univ-h-sw-hackathon]] | 증빙 필요 | 증명서 없음, 시기 충돌 |

## 관련 페이지

- [[conflicts/perf-certificate-issue-date]] · [[entities/bids/dku-livinglab-2026]] · [[sources/gov-guide]]

## 참고 문서

<!-- refs:start -->
| 문서 | 원본 경로 | 근거 등급 | 쓴 청크 |
|---|---|---|---|
| [[sources/bid-notice]] | `교육생배포/자료/01_예시공고/입찰공고문(유의서 포함).hwp` | 1 | #017 |
| [[sources/rfp]] | `교육생배포/자료/01_예시공고/제안요청서.hwpx` | 1 | #056, #062 |
<!-- refs:end -->

[^1]: `rfp#056` (문단56) · "해당 사업과 관련이 있는 사업실적(최근 3년)을 제시"
[^2]: `bid-notice#017` (문단17) · "실적증명서는 입찰참가 기준일로부터 6개월 이내 발급된 서류를 제출하는 것을 원칙으로 한다"
[^3]: `rfp#062` (문단62) · "모든 기재 사항은 객관적으로 입증할 수 있어야 하고"