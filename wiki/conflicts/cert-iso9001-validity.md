---
title: ISO 9001 인증 유효기간
type: conflict
fact_id: cert.iso9001.validity
status: 미해결
grade: 필수
nature: 갱신
kind: 갱신 확인
decider: 경영지원팀장
sources: [cert-iso9001, proposal-inst-d, company-profile-2025]
facts: [cert.iso9001.validity]
confidence: low
visibility: 내부
created: 2026-11-27
updated: 2026-12-01
---

# ⚠ ISO 9001 인증 유효기간

토큰: `{{fact:cert.iso9001.validity}}` · 등급 **필수** · 결정권자 **경영지원팀장** · 상태 **미해결**

## 질문

갱신했나요? 갱신했다면 새 유효기간과 인증서를 알려 주세요.

## 후보 값

| 값 | 문서 | 근거 등급 | 인용 |
|---|---|---|---|
| 2026-05-14 까지 | [[sources/cert-iso9001]] | 2 | [^1] |
| 2024-05 1차 사후심사 적합 | [[sources/proposal-inst-d]] | 5 | [^2] |
| 보유 인증으로 표기 | [[sources/company-profile-2025]] | 4 | [^3] |

## 판단 근거

- 인증서 기준 유효기간이 2026-05-14에 끝났다. 오늘은 2026-11-27이다.
- 갱신 인증서나 2차 사후심사 결과가 폴더에 없다. 소개서와 제안서에는 '보유'로 적혀 있다.

근거 등급 규칙은 [[concepts/source-authority]]를 따른다. 위키는 값을 확정하지 않는다.

## 결정

- 상태: **미해결** (정합성 확인 앱 `cert.iso9001.validity`, 버전 0)
- 결정 방법: [정합성 확인 앱](https://factcheck-s05-e871f5.web.app)에서 결정권자(경영지원팀장)가 채택·새 값 입력·둘 다 맞음·보류 중 하나를 고른다.
- 결정이 나면 CLAUDE.md 5.2(Resolve) 순서로 이 섹션에 값·결정자·시각·이유·근거·버전을 적는다.

## 영향 받는 페이지

- [[entities/certs/iso9001]]
- [[entities/company/learningmate-lab]]

## 참고 문서

| 문서 | 원본 경로 | 근거 등급 | 쓴 청크 |
|---|---|---|---|
| [[sources/cert-iso9001]] | `교육생배포/자료/03_회사자료/인증_수상/ISO9001_인증서.pdf` | 2 | 각주 참조 |
| [[sources/proposal-inst-d]] | `교육생배포/자료/02_지난제안서/연구기관D_전문인력양성_제안서_최종_수정2.hwpx` | 5 | 각주 참조 |
| [[sources/company-profile-2025]] | `교육생배포/자료/03_회사자료/회사소개서_2025.pdf` | 4 | 각주 참조 |

[^1]: `cert-iso9001#001` (p1) · "유효기간: 2026년 5월 14일까지"
[^2]: `proposal-inst-d#148` (문단148) · "ISO 9001 품질경영시스템 1차 사후심사 적합"
[^3]: `company-profile-2025#002` (p2) · "ISO 9001(품질경영시스템), 벤처기업"