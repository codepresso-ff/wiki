# 러닝메이트랩 제안 자료 LLM Wiki (STEP 00 기업 공통 데이터 DB)

제안 Agent가 읽는 회사 자료 DB입니다. 원본 문서를 청크로 나누고, 회사 · 사람 · 실적 · 인증 · 커리큘럼을 위키 페이지로 정리합니다. 모든 값에는 원문 청크 각주가 붙습니다. 정보는 성격(고정 · 누적 · 갱신)에 맞는 모양으로 저장합니다.

관리 규칙은 [CLAUDE.md](CLAUDE.md)에 있습니다. 이 저장소에서 일하는 사람과 Agent 모두 그 규칙을 따릅니다.

> **비공개 저장소입니다.** `chunks/`에는 대외비 문서의 원문 조각이 들어 있습니다(휴대전화 번호 등 개인 연락처는 가려져 있음). 공개로 바꾸거나 밖으로 복사하지 마세요. 외부 공개용 구조도는 `scripts/build_html.py --public`이 대외비 원문을 빼고 따로 만듭니다.

## 구성

| 경로 | 내용 |
|---|---|
| `CLAUDE.md` | 위키 스키마(층 구조, 페이지 형식, 근거 등급, 작업 흐름, 형상관리) |
| `wiki/` | 위키 페이지(source · entity · concept · conflict · synthesis), `index.md`, `log.md`(작업 기록, 추가만) |
| `chunks/` | 청크 저장소(`chunks.jsonl`)와 문서 목록(`manifest.json`, `extra_docs.json`) |
| `scripts/` | 청크 · 각주 · 색인 · 검사 · 구조도 스크립트, 커밋 도우미(`commit.py`), 커밋 전 검사(`precommit.py`, `git-hooks/`) |
| `inbox/` | 새로 들어온 원본 문서를 두는 곳. **저장소에 올리지 않습니다** |

원본(`../교육생배포`, `../자료_추가`)과 원문 캐시(`../_cache`)는 이 저장소 밖에 둡니다. 위키는 원본을 청크 ID(`<문서>#<번호>`)로 가리킵니다.

## 받기

스크립트가 위키 옆 폴더(`../_cache`, `../verify-app`)와 backend(`../../backend`)를 쓰므로 `ff/llm-wiki` 자리에 받습니다.

```bash
mkdir -p ff && git clone https://github.com/codepresso-ff/wiki.git ff/llm-wiki
cd ff/llm-wiki
git config core.hooksPath scripts/git-hooks      # 커밋 전 검사 켜기(commit.py 도 자동으로 켬)
python3 scripts/lint.py                          # 문제 0 확인
```

정합성 확인 앱의 기준 데이터 후보(`../verify-app/data/facts.seed.json`)가 없는 곳(서버 등)에서는 lint가 conflict의 `fact_id` 검사만 건너뜁니다. 다른 위치에 있으면 `FACTS_SEED=<경로>`로 알려 줍니다.

## 바꾸고 올리기

작업 한 번 = `wiki/log.md` 항목 하나 = 커밋 하나입니다.

**새 문서 자동 반영(권장)**: backend의 `agent/wiki_ingest.py`가 Claude API로 반영 제안을 만들고, 사람이 diff를 검토해 `apply`하면 검사 → 커밋 → 올리기까지 합니다.

```bash
python agent/wiki_ingest.py run              # inbox/ 의 새 문서 → 제안(diff)
python agent/wiki_ingest.py apply <run_id>   # 적용 → lint → 커밋(메시지 = 로그 머리글) → push
```

**손으로 고쳤을 때**:

```bash
python3 scripts/cite.py && python3 scripts/build_index.py && python3 scripts/lint.py
# wiki/log.md 에 한 항목 추가:  ## [2026-12-02] resolve | 임직원 수 지금 값 변경
python3 scripts/commit.py --push
```

`commit.py`는 `log.md`에 새로 더한 마지막 머리글을 커밋 메시지로 씁니다. 커밋 전 검사가 막는 것:

- `inbox/`의 파일, 원본 형식(PDF · HWP · HWPX · DOCX · XLSX · PPTX · ZIP), 비밀 파일(`.env`, 서비스 계정 키)
- 새로 더한 줄의 휴대전화 번호
- `wiki/` · `chunks/`를 바꾸면서 `log.md` 항목이 없는 커밋, `log.md`의 옛 기록을 고친 커밋
- `lint.py` 문제

## 이력 보기 · 되돌리기

```bash
git log --oneline -- wiki/entities/company/learningmate-lab.md   # 한 페이지의 변경 이력
git log -p -S "38명" -- wiki/                                     # 특정 값이 언제 들어오고 빠졌는지
git revert <커밋>                                                 # 잘못 반영한 작업 되돌리기(이력은 남음)
```

이미 올린 커밋은 고쳐 쓰지 않습니다(force push · amend 금지). 되돌린 것도 `log.md`에 한 항목 남깁니다.
