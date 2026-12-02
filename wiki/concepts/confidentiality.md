---
title: 대외비·개인정보 취급 규칙
type: concept
sources: [cv-ha-yerin, data-guide, gov-guide, investment-terms]
facts: []
confidence: high
visibility: 내부
created: 2026-11-27
updated: 2026-11-27
---

# 대외비·개인정보 취급 규칙

## 정의

제안서 근거로 쓰면 안 되는 문서와, 외부로 내기 전에 가려야 하는 정보다.

## 규칙

1. **대외비 문서:** `investment-terms`는 경영진 내부 검토용 대외비다[^1]. 외부 공유가 금지돼 있다[^2]. 위키는 이 문서의 값을 다른 페이지로 옮기지 않는다. Step 5 생성 입력에서도 뺀다.
2. **개인정보:** 하예린 이력서 원본에는 휴대전화와 자택 주소가 있다. 청크에는 가려서 넣었다[^3]. 외부 제출본에서도 가린다.
3. **자료 반출:** 자료는 과정 밖으로 가져가거나 공유하지 않는다[^4]. 정합성 확인 앱에 올린 원본은 사용자 확인을 받았고, 위 두 문서는 올리지 않았다.
4. **블라인드 평가:** 공고에 따라 회사명이나 인력 실명을 가린 평가용 사본을 따로 낸다[^5].

## 적용 예

- lint는 entity·concept·synthesis 페이지에 휴대전화 형식이나 투자 조건 문자열이 있으면 실패한다.

## 관련 페이지

- [[sources/investment-terms]] · [[sources/cv-ha-yerin]] · [[entities/people/ha-yerin]] · [[sources/data-guide]]

## 참고 문서

<!-- refs:start -->
| 문서 | 원본 경로 | 근거 등급 | 쓴 청크 |
|---|---|---|---|
| [[sources/cv-ha-yerin]] | `교육생배포/자료/03_회사자료/인력/이력서_하예린_최종.hwpx` | 3 | #001 |
| [[sources/data-guide]] | `교육생배포/01_자료설명서.pdf` | 9 | #003 |
| [[sources/gov-guide]] | `교육생배포/02_정부사업안내서.pdf` | 9 | #014 |
| [[sources/investment-terms]] | `교육생배포/자료/03_회사자료/기타/투자계약_주요조건_요약.pdf` | 9 | #001 |
<!-- refs:end -->

[^1]: `investment-terms#001` (p1) · "대외비 · 경영진 내부 검토용"
[^2]: `investment-terms#001` (p1) · "외부 공유를 금합니다"
[^3]: `cv-ha-yerin#001` (문단1) · "[휴대전화 가림]"
[^4]: `data-guide#003` (p2) · "자료는 이 과정 밖으로 가져가거나 공유하지 않습니다"
[^5]: `gov-guide#014` (p2) · "회사명이나 인력 실명을 가린 평가용"