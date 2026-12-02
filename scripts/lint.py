"""위키 검사. CLAUDE.md 5.4 의 항목을 확인한다. 문제가 있으면 종료 코드 1."""
import json
import os
import re
import sys
import unicodedata
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
WIKI = BASE / "wiki"
# 기준 데이터 후보. 위키 저장소 밖(정합성 확인 앱)에 있으므로, 위키만 받은 곳(서버 등)에서는 없을 수 있다.
# 경로를 바꾸려면 환경 변수 FACTS_SEED. 없으면 conflict 의 fact_id 검사만 건너뛰고 알린다.
SEED = Path(os.environ.get("FACTS_SEED") or BASE.parent / "verify-app" / "data" / "facts.seed.json")

REQUIRED_FM = ["title", "type", "sources", "facts", "confidence", "visibility", "created", "updated"]
SECTIONS = {
    "source": ["문서 정보", "요약", "이 문서가 근거가 되는 페이지", "주의", "참고 문서"],
    "entity": ["개요", "핵심 값", "관련 페이지", "참고 문서"],
    "concept": ["정의", "규칙", "적용 예", "관련 페이지", "참고 문서"],
    "conflict": ["질문", "후보 값", "판단 근거", "결정", "영향 받는 페이지", "참고 문서"],
    "synthesis": ["질문", "분석", "결론", "관련 페이지", "참고 문서"],
    "overview": ["참고 문서"],
}
SPECIAL = {"index.md", "log.md"}
FOOT = re.compile(r'^\[\^([\w-]+)\]: `([\w-]+#\d{3})` \(([^)]*)\) · "(.+)"\s*$', re.M)
PENDING = re.compile(r'^\[\^([\w-]+)\]: @', re.M)
LINK = re.compile(r"\[\[([^\]|#]+)(?:[|#][^\]]*)?\]\]")
SECRET = [re.compile(r"01[0-9]-\d{3,4}-\d{4}"), re.compile(r"30억|180억|상환전환우선주")]


def norm(s):
    return re.sub(r"[\s|]+", "", unicodedata.normalize("NFC", s))


def frontmatter(s):
    m = re.match(r"^---\n(.*?)\n---\n", s, re.S)
    if not m:
        return None
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            v = v.strip()
            if v.startswith("[") and v.endswith("]"):
                v = [x.strip() for x in v[1:-1].split(",") if x.strip()]
            fm[k.strip()] = v
    return fm


NATURES = ("고정", "누적", "갱신")


def section_rows(s, heading):
    """'## heading' 아래 첫 표의 데이터 행(머리글·구분선 제외)."""
    m = re.search(rf"^## {re.escape(heading)}\s*$", s, re.M)
    if not m:
        return []
    rows, started = [], False
    for line in s[m.end():].splitlines()[1:]:
        if line.startswith("|"):
            started = True
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
                rows.append(cells)
        elif started or line.startswith("## "):
            break
    return rows[1:]


def row_label(cells):
    return re.sub(r"\s+", " ", re.sub(r"`?\{\{fact:[\w.]+\}\}`?", "", cells[0])).strip()


def main():
    chunks = {}
    for line in open(BASE / "chunks" / "chunks.jsonl", encoding="utf-8"):
        c = json.loads(line)
        chunks[c["id"]] = c
    docs = {m["doc"] for m in json.load(open(BASE / "chunks" / "manifest.json", encoding="utf-8"))}
    fact_ids = {f["fact_id"] for f in json.load(open(SEED, encoding="utf-8"))["facts"]} if SEED.exists() else None

    pages = {str(p.relative_to(WIKI))[:-3]: p for p in WIKI.rglob("*.md")}
    texts = {k: p.read_text(encoding="utf-8") for k, p in pages.items()}
    inbound = {k: 0 for k in pages}
    problems = []

    def bad(page, msg):
        problems.append(f"{page}: {msg}")

    index_links = set(LINK.findall(texts.get("index", "")))
    n_foot = 0
    for key, s in texts.items():
        for target in LINK.findall(s):
            target = target.strip()
            if target not in pages:
                bad(key, f"깨진 링크 [[{target}]]")
            elif target != key:
                inbound[target] += 1
        if pages[key].name in SPECIAL:
            continue
        fm = frontmatter(s)
        if fm is None:
            bad(key, "frontmatter 없음")
            continue
        for f in REQUIRED_FM:
            if f not in fm:
                bad(key, f"frontmatter '{f}' 없음")
        t = fm.get("type")
        for sec in SECTIONS.get(t, []):
            if not re.search(rf"^## {re.escape(sec)}\s*$", s, re.M):
                bad(key, f"섹션 '## {sec}' 없음")
        for d in fm.get("sources", []) or []:
            if d not in docs:
                bad(key, f"sources 의 '{d}' 는 manifest 에 없는 문서")
        if t == "conflict":
            for f in ("fact_id", "status", "grade", "decider"):
                if f not in fm:
                    bad(key, f"conflict frontmatter '{f}' 없음")
            if fact_ids is not None and fm.get("status") != "기준데이터미등록" and fm.get("fact_id") not in fact_ids:
                bad(key, f"fact_id '{fm.get('fact_id')}' 가 facts.seed.json 에 없음")
            # CLAUDE.md 5.0: 같은 대상인지 먼저 판정
            if fm.get("kind") not in ("값 충돌", "동일성 확인", "갱신 확인"):
                bad(key, "conflict frontmatter 'kind' 는 '값 충돌' · '동일성 확인' · '갱신 확인'")
            if (fm.get("kind") == "동일성 확인" or str(fm.get("created", "")) >= "2026-11-30") \
                    and not re.search(r"^## 같은 대상 확인\s*$", s, re.M):
                bad(key, "섹션 '## 같은 대상 확인' 없음(CLAUDE.md 5.0)")
            if fm.get("resolution") == "분리":
                split = fm.get("split_into") or []
                if fm.get("status") != "해결" or not split:
                    bad(key, "resolution: 분리 는 status: 해결 과 split_into 가 필요")
                for p in split:
                    if p not in pages:
                        bad(key, f"split_into 의 '{p}' 페이지 없음")
        # CLAUDE.md 3.6: 정보의 성격별 저장 모양
        if t in ("entity", "conflict") and fm.get("nature") not in NATURES:
            bad(key, "frontmatter 'nature' 는 고정 · 누적 · 갱신")
        if t == "entity":
            nat = fm.get("nature")
            if nat == "누적" and not fm.get("record_key"):
                bad(key, "누적 페이지에 record_key 없음")
            hist = {"고정": "시점별 기록", "갱신": "이력"}.get(nat)
            if hist:
                if not re.search(rf"^## {hist}\s*$", s, re.M):
                    bad(key, f"{nat} 페이지에 '## {hist}' 없음")
                labels = {row_label(r) for r in section_rows(s, "핵심 값")}
                for r in section_rows(s, hist):
                    if row_label(r) not in labels:
                        bad(key, f"'{hist}' 항목 '{row_label(r)}' 이 핵심 값 항목 이름과 다름")
        if PENDING.search(s):
            bad(key, "cite.py 를 돌리지 않은 각주가 있음")
        refs = set(re.findall(r"\[\^([\w-]+)\](?!:)", s))
        defs = {}
        for m in FOOT.finditer(s):
            n_foot += 1
            fid, cid, loc, quote = m.groups()
            defs[fid] = cid
            c = chunks.get(cid)
            if not c:
                bad(key, f"[^{fid}] 청크 {cid} 없음")
                continue
            nxt = chunks.get(f"{c['doc']}#{int(cid[-3:]) + 1:03d}", {"text": ""})
            if norm(quote) not in norm(c["text"]) and norm(quote) not in norm(c["text"] + nxt["text"]):
                bad(key, f"[^{fid}] 인용이 {cid} 에 없음: \"{quote}\"")
        for r in refs - set(defs):
            bad(key, f"[^{r}] 정의 없음")
        for d in set(defs) - refs:
            bad(key, f"[^{d}] 본문에서 쓰지 않음")
        if t not in ("source",) and fm.get("visibility") not in ("대외비",):
            for rx in SECRET:
                if rx.search(s):
                    bad(key, f"대외비·개인정보 의심 문자열: {rx.pattern}")
        if key not in index_links:
            bad(key, "index.md 에 없음")

    for k, n in inbound.items():
        if n == 0 and pages[k].name not in SPECIAL and k != "overview":
            bad(k, "고아 페이지(들어오는 링크 0)")

    print(f"페이지 {len(pages)} · 각주 {n_foot} · 청크 {len(chunks)} · 문제 {len(problems)}")
    if fact_ids is None:
        print(f"  (참고) {SEED} 없음 - conflict fact_id 검사를 건너뜀")
    for p in problems:
        print("  -", p)
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
