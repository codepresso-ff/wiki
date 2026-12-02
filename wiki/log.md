# 작업 기록

추가만 한다. 형식은 CLAUDE.md 6장.

## [2026-11-27] schema | CLAUDE.md 작성
- 참고: Karpathy "LLM Wiki" gist, weij/llm-wiki CLAUDE.md, ScrapingArt/Karpathy-LLM-Wiki-Stack
- 덧붙인 규칙: 청크 단위 각주, 근거 등급, 충돌은 사람이 결정, `{{fact:ID}}` 토큰
- 만든 파일: `CLAUDE.md`, `scripts/chunk.py`, `scripts/cite.py`, `scripts/lint.py`, `scripts/build_index.py`

## [2026-11-27] ingest | 교육생배포 전체 38개 문서 (첫 구축)
- 원본: `교육생배포/` 38개 → 청크 623개 (`chunks/chunks.jsonl`)
- 개인정보 가림: 하예린 이력서 휴대전화·자택 주소 2건
- 만든 페이지: sources 38, entities 30, concepts 7, conflicts 17, syntheses 2, overview 1
- 충돌: 기준 데이터 14건을 conflict 페이지로 옮김(모두 미해결, 앱 버전 0)
- 새로 찾은 충돌(기준 데이터 미등록) 3건: [[conflicts/perf-univ-h-hackathon-period]], [[conflicts/company-enterprise-client-count]], [[conflicts/company-revenue-2025]]
- 기존 충돌에 후보 추가: 임직원 수(D 제안서 42명), 누적 수강생(D 제안서 25,000명), ISO 사후심사(D 제안서)
- 남은 일: 새 충돌 3건을 `facts.seed.json`에 추가할지 사람 확인. 담당자 결정 뒤 resolve.

## [2026-11-27] schema | 구조 HTML 생성
- 만든 파일: `../LLM_Wiki_구조.html` (`scripts/build_html.py`)
- 내용: 층 구조·작업 흐름, 폴더, 페이지 유형, 연결 그래프, 페이지 보기(각주 → 청크 원문), 충돌 표, 원본 문서 표, CLAUDE.md 전문
- lint: 페이지 97 · 각주 395 · 문제 0

## [2026-11-27] resolve | 새 충돌 3건 기준 데이터 등록
- 사람 승인: "앱에 추가해줘"
- `verify-app/scripts/build_seed.py`에 3건 추가 → `facts.seed.json` 17건, `check_quotes.py` 28건 일치, `build_docs.py` 15파일(연구기관D 제안서 원본 추가), Firestore 추가 3건, hosting 배포
- 바뀐 페이지: [[conflicts/perf-univ-h-hackathon-period]](충돌), [[conflicts/company-enterprise-client-count]](충돌), [[conflicts/company-revenue-2025]](미확인) — 상태 기준데이터미등록 → 미해결
- CLAUDE.md 5.1 6번에 등록 순서 추가

## [2026-11-28] schema | 구조 HTML 연결 그래프를 계층 그래프로 변경
- 바꾼 파일: `scripts/build_html.py` (4장 그래프)
- 층: 개요·색인 → 분석·개념 → 엔티티 → 충돌·미확인 → 원본 문서. 층 안 순서는 이웃 평균 위치로 정렬해 선 엇갈림을 줄임
- 끌기 기능 뺌. 마우스 올림 = 연결 강조·이름 표시, 누름 = 5장 페이지 열기

## [2026-11-28] schema | 구조 HTML 공개본 Firebase 배포
- `scripts/build_html.py --public` 추가: 대외비 문서(investment-terms) 청크 원문을 빼고 `verify-app/public/wiki/index.html`로 출력, 대외비 문자열이 있으면 멈춤
- 배포 주소: https://factcheck-s05-e871f5.web.app/wiki/

## [2026-11-28] schema | 자동 반영(Claude API) 준비
- `scripts/chunk.py`: 처음 구축 뒤 들어온 문서를 `chunks/extra_docs.json`에서 읽음(원본은 `ff/자료_추가/`). 기존 청크 623개는 그대로
- `inbox/` 폴더 추가. backend `agent/wiki_ingest.py`가 5.1 Ingest를 위키 복사본에서 돌려 제안을 만들고, 사람이 검토해 적용
- CLAUDE.md 5.1 1번에 위 내용 추가

## [2026-11-30] resolve | 정합성 확인 앱 결정 14건 반영 (2026-11-29 오은재 경영지원팀장)
- 확정 10건 → 상태 해결: [[conflicts/company-headcount]] 39명, [[conflicts/company-students-total]] 21,000명, [[conflicts/company-credit-rating]] B0, [[conflicts/company-award-ai-contest-2024]] 최우수상(2위), [[conflicts/company-rnd-lab-recognized-on]] 2022-08-17, [[conflicts/company-revenue-2025]] 31억 원, [[conflicts/perf-assoc-f-amount]] 24,000,000(부가세 별도), [[conflicts/person-jung-dasol-degree]] 산업공학 석사, [[conflicts/person-jung-dasol-lecture-years]] 5년, [[conflicts/bid-public-new-staff-2025-contract]] 우선협상대상자 선정(2025-07-11)
- 분리필요 2건(둘 다 맞음, 미해결): [[conflicts/perf-telecom-b-period]], [[conflicts/company-enterprise-client-count]]
- 보류 1건: [[conflicts/perf-certificate-issue-date]] · 의견 1건: [[conflicts/perf-public-e-amount]] "확인 필요. 실적에서 제외해주세요"
- 결정 없음 3건: cert-iso9001-validity, curriculum-worker-ai-version, perf-univ-h-hackathon-period
- 고친 페이지: conflict 14, entity 11(⚠ → 확정 값, 제안서 기재값은 그대로 두고 확정 값 병기), syntheses/missing-evidence, concepts/differentiators, source 4쪽 `## 주의`(확정 값과 다른 원본 값: company-profile-2025, insurance-2512, perf-list-v3, cv-jung-dasol)
- 새 fact ID 후보(분리필요): `perf.telecom_b_2022.period`(실적증명서 2022-11-01 ~ 2023-08-31) · `perf.telecom_b_2023.period`(엑셀·대학C 제안서 2023-11 ~ 2024-08) / `company.enterprise_clients.total`(대학C "30개사 이상") · `company.ai_training_clients_2020_2025`(연구기관D "12개 기업·기관, 39회")
- 사람이 판단할 것(제안): 신용평가등급 B0·매출 31억 원은 확정됐지만 근거가 지난 제안서뿐이고 확인서·재무 자료 원본이 폴더에 없다(매출 이유는 "재무제표"). 공공기관 E 금액은 의견대로 실적에서 빼려면 정합성 앱에서 '보류' 등으로 상태를 정해야 한다.

## [2026-11-30] resolve | 분리필요 2건 분리 (통신 대기업 B 기간, 기업교육 고객사 수)
- 근거: 정합성 확인 앱 "둘 다 맞음" 결정(2026-11-29 오은재 경영지원팀장)
- 만든 페이지: [[entities/projects/telecom-b-ai-course-2023]] (2023-11 ~ 2024-08, 엑셀·제안서 기재, 증명서 없음)
- 고친 페이지: [[entities/projects/telecom-b-ai-course]] (2022-11 ~ 2023-08 증명서 건으로 좁힘), [[entities/company/learningmate-lab]] (고객사 수 1행 → 누적 30개사 이상 / 2020~2025 12개 기업·기관 2행), [[entities/bids/univ-c-2026-proposal]], [[concepts/performance-recognition]], [[syntheses/missing-evidence]], [[sources/perf-list-v3]], [[sources/proposal-univ-c]], [[sources/proposal-inst-d]], [[sources/cert-perf-telecom-b]]
- 충돌: [[conflicts/perf-telecom-b-period]], [[conflicts/company-enterprise-client-count]] → status 해결, resolution 분리
- 남은 일: 새 fact ID 4개(`perf.telecom_b_2022.period`, `perf.telecom_b_2023.period`, `company.enterprise_clients.total`, `company.ai_training_clients_2020_2025`) 기준 데이터 등록 여부, 통신 대기업 B 2023-11 ~ 2024-08 실적증명서 확보

## [2026-11-30] schema | 충돌 전에 같은 대상인지 판정(5.0)
- 계기: 위 2건은 다른 실적·다른 지표를 같은 대상의 값 충돌로 만든 사례
- CLAUDE.md: 규칙 4 추가, 5.0(대상 키 표·판정·`## 같은 대상 확인`), conflict frontmatter `kind`·`resolution`·`split_into`, 5.1의 6과 5.2의 4-1(분리 절차), 3.5 지표 표기, 7·8장
- lint.py: `kind` 필수, 동일성 확인·2026-11-30 이후 conflict에 `## 같은 대상 확인` 필수, `resolution: 분리`면 `split_into` 확인
- 기존 conflict 17건에 `kind` 붙임. [[conflicts/perf-univ-h-hackathon-period]]는 2024.10과 2025.06~07이 겹치지 않아 `동일성 확인`으로 바꾸고 질문을 "같은 실적인가?"부터로 고침
- backend `wiki_ingest.py` 순서 5에 5.0 판정을 넣음

## [2026-12-01] schema | 정보 성격(고정·누적·갱신)별 저장과 화면 조립
- 계기: 직원 수·매출(값 하나), 실적·입찰(계속 쌓임), 강사·인증·커리큘럼(바뀌면 이력)을 같은 '핵심 값 + 충돌' 틀로 다뤄, 시점 차이·별개 기록·새 판을 충돌로 만들었음
- CLAUDE.md: 규칙 5, 3.1 `nature`·`record_key`, 3.2 성격별 섹션, 3.6 성격 표, 5.0 성격별 판정, 7장, 9장(조립 규칙 — 화면 모양은 그대로, 필드만 더함)
- 엔티티 31쪽에 `nature`: 고정 1 [[entities/company/learningmate-lab]](`## 시점별 기록` 11행: 임직원 수 4 · 누적 수강생 2 등) · 누적 16(실적 8 · 입찰 7 · 수상 1, `record_key`) · 갱신 14(사람 9 · 인증 4 · 커리큘럼 1, `## 이력`)
- [[entities/curriculum/worker-ai-course]]: 판본 3개를 `## 이력`으로 옮기고 지금 판본은 미정으로 둠
- conflict 17쪽에 `nature`. [[conflicts/curriculum-worker-ai-version]]·[[conflicts/cert-iso9001-validity]] kind → `갱신 확인`
- lint.py: `nature`, 고정 `## 시점별 기록`, 갱신 `## 이력`, 누적 `record_key`, 기록·이력 항목 이름이 핵심 값과 같은지
- backend `company_export.py`: 성격별 조립(지금 값 + 상태에 '시점별 기록 n건'/'이전 값 n건', `history`·`nature`·`record_key` 필드, 회사 쪽에 '누적 기록에서 센 값'). 화면이 읽는 필드는 그대로. `wiki_ingest.py` 순서 4에 성격 규칙
- 구조 HTML: 흐름도(성격별 저장 → 조립 → 화면), 성격 표, 그래프 엔티티 층을 고정·누적·갱신 3층으로
- 제안(사람 판단): 고정 규칙으로 보면 임직원 수는 확정 39명(대학C 제안서, 기준 시점 미기재)보다 기준 시점이 적힌 최근 값이 4대보험 2025-12(정규직 38명)다. 지금 값을 바꿀지는 경영지원팀장이 정한다

## [2026-12-02] lint | HWP · HWPX · DOCX 원문 캐시를 Markdown 변환으로 다시 만듦
- 계기: 처음 캐시는 평문 추출이라 표가 칸마다 한 줄로 흩어짐(예: 사업명·발주처·기간이 따로따로)
- scripts/cache_md.py: backend 문서 변환기(step02_doc_converter, 위키 자동 반영과 같은 변환)로 14개 문서 캐시를 다시 만듦 — 지난 제안서 2종 표 행 245 · 261줄, 공고문 · 제안요청서 · 제출서식 · 이력서 6종 · 커리큘럼 · 작성참고 2종
- 내용 대조: 빠진 낱말 없음(예전 캐시의 '&amp;' '&lt;' 같은 HTML 표기만 실제 문자로 바뀜)
- chunk.py 다시 실행(청크 623 → 628), 각주 141개의 청크 ID · 위치를 인용 문구로 다시 맞춤, 인용 1개 'R&amp;D' → 'R&D'
- lint 0, 정합성 앱 근거 문구 28건 모두 새 캐시에서 찾음

## [2026-12-02] schema | 위키 git 형상관리 시작 (codepresso-ff/wiki)
- 저장소: `llm-wiki/`를 git 저장소 뿌리로. 원본 · `_cache` · `inbox/`는 넣지 않음(`.gitignore`)
- CLAUDE.md: 1장 구성, 6장(로그 항목 하나 = 커밋 하나, 메시지 = 로그 머리글), 7장(로그 없는 커밋 · 이력 고쳐 쓰기 · 원본 커밋 금지), 10장 형상관리 신설
- scripts: `commit.py`(커밋 · 올리기 · 받기), `precommit.py` + `git-hooks/pre-commit`(원본 · 비밀 파일, 휴대전화, log.md 추가만, lint)
- lint.py: `facts.seed.json`이 없는 곳(서버)에서는 conflict `fact_id` 검사만 건너뜀(`FACTS_SEED`로 경로 지정 가능)
- backend `wiki_ingest.py apply`: 적용 뒤 커밋 · 올리기, 커밋 안 된 변경이 있으면 적용 거부. 정기 실행 전에 위키 받기
