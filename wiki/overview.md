---
title: 위키 개요
type: overview
sources: [problem-sheet]
facts: []
confidence: high
visibility: 내부
created: 2026-11-27
updated: 2026-11-30
---

# 러닝메이트랩 제안 자료 위키 — 개요

러닝메이트랩 공유 폴더의 문서 38개를 청크 623개로 나눴다. 그 청크를 근거로 회사·사람·실적·인증·입찰·커리큘럼을 정리했다. 제안서를 쓰는 사람과 에이전트가 "이미 해 본 일, 가진 사람, 써 본 문장"을 한 곳에서 찾게 하는 것이 목적이다[^1].

## 이 위키가 하는 일과 하지 않는 일

- **한다:** 모든 사실에 청크 단위 근거를 단다. 문서 간 다른 값을 conflict 페이지로 모은다. 기준 데이터 ID(`{{fact:...}}`)로 정합성 확인 앱과 잇는다.
- **하지 않는다:** 충돌 값을 스스로 확정하지 않는다. 결정은 담당자가 [정합성 확인 앱](https://factcheck-s05-e871f5.web.app)에서 한다. 위키는 그 결정을 받아 적는다(CLAUDE.md 5.2).

## 현재 상태 (2026-11-30)

- 정보 성격(CLAUDE.md 3.6): 엔티티 31쪽 = 고정 1(회사, 시점별 기록) · 누적 16(실적·입찰·수상, 기록 1건 1쪽) · 갱신 14(사람·인증·커리큘럼, 이력)
- 충돌 기록 17쪽: 해결 12건(확정 10, 다른 대상으로 분리 2), 열림 5건
- 열린 충돌: H대 해커톤 시기(같은 실적인지부터 확인), 커리큘럼 판본, ISO 9001 유효기간, 실적증명서 발급일(보류), 공공기관 E 금액
- 빠진 증빙: 신용평가등급 확인서, 발급일 있는 실적증명서, ISO 갱신 인증서 → [[syntheses/missing-evidence]]

## 읽는 순서

1. [[index]] — 전체 목록
2. [[entities/company/learningmate-lab]] — 회사 핵심 값과 충돌 표시
3. [[syntheses/bid-results-analysis]] — 강점과 약점
4. [[entities/bids/dku-livinglab-2026]] — 시연 공고
5. [[concepts/source-authority]] · [[concepts/writing-rules]] — 판단 규칙

## 참고 문서

<!-- refs:start -->
| 문서 | 원본 경로 | 근거 등급 | 쓴 청크 |
|---|---|---|---|
| [[sources/problem-sheet]] | `교육생배포/00_문제지_문제03.pdf` | 9 | #001 |
<!-- refs:end -->

[^1]: `problem-sheet#001` (p1) · "제안서에 쓸 회사 자료가 흩어져 있고, 최신 내용으로 정리되지 않았습니다"