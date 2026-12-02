---
title: 기업교육 고객사 수
type: conflict
fact_id: company.enterprise_clients.count
status: 해결
resolution: 분리
split_into: [entities/company/learningmate-lab]
grade: 재확인
nature: 고정
kind: 동일성 확인
decider: 사업운영팀
sources: [proposal-univ-c, proposal-inst-d, perf-list-v3]
facts: []
confidence: medium
visibility: 내부
created: 2026-11-27
updated: 2026-11-30
---

# 기업교육 고객사 수 (분리됨)

토큰: `{{fact:company.enterprise_clients.count}}` · 등급 **재확인** · 결정권자 **사업운영팀** · 상태 **해결(분리)**

## 질문

기업교육 고객사 수의 기준 값은 무엇인가?

## 같은 대상 확인

- 대조한 키: 세는 대상 · 기준 기간.
- 대학C 제안서: 기업교육 고객사, 기간 제한 없는 누적[^1]. 연구기관D 제안서: AI 교육 대상 기업·기관, 2020~2025년[^2]. 엑셀: 기업 시트 행 수[^3].
- 다른 키: 세는 대상(기업만/기관 포함, 교육 전체/AI 교육)과 기준 기간(누적/2020~2025)이 모두 다르다.
- 처음 판정(2026-11-27): 이 섹션 없이 값 충돌로 만들었다(5.0 도입 전).
- 결정(2026-11-29): **다른 지표**. 아래 `## 결정` 참고.

## 후보 값

| 값 | 문서 | 근거 등급 | 인용 |
|---|---|---|---|
| 30개사 이상 | [[sources/proposal-univ-c]] | 5 | [^1] |
| 2020~2025년 12개 기업·기관, AI 교육 39회 | [[sources/proposal-inst-d]] | 5 | [^2] |
| 엑셀 기업 시트 10건 | [[sources/perf-list-v3]] | 4 | [^3] |

## 판단 근거

- 대학C 제안서의 '30개사 이상'을 받칠 목록이 폴더에 없다. 엑셀 기업 시트는 10건이다.
- 두 제안서가 다른 숫자를 쓴다. 세는 범위(기업만/기관 포함, AI 교육만/전체)와 기간(누적/2020~2025)이 달라 같은 지표가 아니다. 처음 정리할 때 지표 정의를 맞춰 보지 않고 값 충돌로 만들었다(2026-11-30 스키마 수정 계기, CLAUDE.md 5.0).

근거 등급 규칙은 [[concepts/source-authority]]를 따른다. 위키는 값을 확정하지 않는다.

## 결정

- 상태: **해결(분리)** — 값 충돌이 아니라 기간·범위가 다른 지표 2개 (정합성 확인 앱 `company.enterprise_clients.count`, 버전 1, 앱 상태 분리필요)
- 둘 다 맞음: 오은재 경영지원팀장 · 2026-11-29 19:49 (KST) · 기한이 있는 수행 실적과 기한이 한정된 수행 실적은 다름
- 분리 결과([[entities/company/learningmate-lab]] 핵심 값 2행):
  - 기업교육 고객사 수(누적, 기간 제한 없음): 30개사 이상 — 받칠 목록 없음(엑셀 기업 시트 10건). 새 fact ID 후보 `company.enterprise_clients.total`
  - AI 교육 대상 기업·기관 수(2020~2025): 12개 기업·기관, AI 교육 39회. 새 fact ID 후보 `company.ai_training_clients_2020_2025`
- 남은 일: 새 fact ID를 기준 데이터에 등록할지, '30개사 이상' 목록을 받을지 사람이 정한다.

## 영향 받는 페이지

- [[entities/company/learningmate-lab]]
- [[sources/proposal-univ-c]]

## 참고 문서

| 문서 | 원본 경로 | 근거 등급 | 쓴 청크 |
|---|---|---|---|
| [[sources/proposal-univ-c]] | `교육생배포/자료/02_지난제안서/대학C_역량강화_제안서_최종.hwpx` | 5 | 각주 참조 |
| [[sources/proposal-inst-d]] | `교육생배포/자료/02_지난제안서/연구기관D_전문인력양성_제안서_최종_수정2.hwpx` | 5 | 각주 참조 |
| [[sources/perf-list-v3]] | `교육생배포/자료/03_회사자료/수행실적_정리_v3.xlsx` | 4 | 각주 참조 |

[^1]: `proposal-univ-c#062` (문단62) · "30개사 이상의 기업교육 경험을"
[^2]: `proposal-inst-d#152` (문단152) · "2020~2025년 12개 기업·기관을 대상으로 AI 교육을 39회 운영함"
[^3]: `perf-list-v3#010` (sheet:기업) · "강사 파견"