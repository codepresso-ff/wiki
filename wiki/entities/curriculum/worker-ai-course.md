---
title: 재직자 AI 실무 과정 커리큘럼
type: entity
entity_type: curriculum
nature: 갱신
sources: [curriculum-final, curriculum-final-rev, curriculum-hwpx-2511]
facts: [curriculum.worker_ai.version]
confidence: low
visibility: 내부
created: 2026-11-27
updated: 2026-12-01
---

# 재직자 AI 실무 과정 커리큘럼

## 개요

재직자 대상 AI 실무 과정의 회차 구성이다. 판본이 3개이고 어느 것이 최신인지 문서만으로는 정할 수 없다. 교육기획팀이 제안 때마다 다시 답해야 했던 문제다([[sources/problem-sheet]]).

## 핵심 값

| 항목 | 값 | 상태 | 근거 |
|---|---|---|---|
| 기준판 `{{fact:curriculum.worker_ai.version}}` | 정해지지 않음 (판본 3개: hwpx 2025-11 개정 6회차 18시간 · xlsx 2종 5회차 16시간) | ⚠ 갱신 확인 — [[conflicts/curriculum-worker-ai-version]] | [^1] |
| 공통 회차 | 생성형 AI 이해, 업무 문서 작성, 데이터 분석, 업무 자동화, 프로젝트 | 확인(세 판본 공통) | [^5] |

## 이력

갱신 정보다(CLAUDE.md 3.6). 지금 판본이 정해지기 전이라 알려진 판본을 모두 적었다. 교육기획팀이 하나를 정하면 그 판본이 `## 핵심 값`으로 가고 나머지는 여기 남는다.

| 항목 | 값 | 적용 시점 | 근거 |
|---|---|---|---|
| 기준판 | hwpx(교육기획팀 전달) 6회차 18시간, 4회차 AI 에이전트 실습 추가 | 2025-11 개정 | [^1] [^2] |
| 기준판 | 커리큘럼_최종.xlsx 5회차 16시간, 데이터 분석 4h · 프로젝트 2h | 미기재 | [^3] |
| 기준판 | 커리큘럼_최종_수정.xlsx 5회차 16시간, 데이터 분석 3h · 프로젝트 3h | 미기재 | [^4] |

## 관련 페이지

- [[sources/curriculum-hwpx-2511]] · [[sources/curriculum-final]] · [[sources/curriculum-final-rev]]

## 참고 문서

<!-- refs:start -->
| 문서 | 원본 경로 | 근거 등급 | 쓴 청크 |
|---|---|---|---|
| [[sources/curriculum-final]] | `교육생배포/자료/03_회사자료/커리큘럼/커리큘럼_최종.xlsx` | 3 | #003 |
| [[sources/curriculum-final-rev]] | `교육생배포/자료/03_회사자료/커리큘럼/커리큘럼_최종_수정.xlsx` | 3 | #001, #003 |
| [[sources/curriculum-hwpx-2511]] | `교육생배포/자료/03_회사자료/커리큘럼/커리큘럼(교육기획팀 전달).hwpx` | 3 | #005, #007 |
<!-- refs:end -->

[^1]: `curriculum-hwpx-2511#007` (문단7) · "교육기획팀 문가람, 2025-11 개정"
[^2]: `curriculum-hwpx-2511#005` (문단5) · "여러 단계 업무를 AI 도구로 연결하기"
[^3]: `curriculum-final#003` (sheet:커리큘럼) · "3 | 데이터 분석 | 엑셀·Python으로 업무 데이터 분석 | 4"
[^4]: `curriculum-final-rev#003` (sheet:커리큘럼) · "3 | 데이터 분석 | 엑셀·Python으로 업무 데이터 분석 | 3"
[^5]: `curriculum-final-rev#001` (sheet:커리큘럼) · "1 | 생성형 AI 이해 | 원리와 한계, 사실 확인 습관 | 3"