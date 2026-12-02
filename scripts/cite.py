"""각주 `[^n]: @slug "인용"` 을 `[^n]: `slug#NNN` (위치) · "인용"` 으로 바꾼다.

인용 문구가 그 문서의 어느 청크에 있는지 찾아 청크 ID를 채운다(공백과 | 는 무시하고 비교).
찾지 못하면 고치지 않고 오류를 출력한다.
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
WIKI = BASE / "wiki"
PENDING = re.compile(r'^\[\^([\w-]+)\]: @([\w-]+) "(.+)"\s*$', re.M)


def norm(s):
    return re.sub(r"[\s|]+", "", unicodedata.normalize("NFC", s))


def load_chunks():
    by_doc = {}
    for line in open(BASE / "chunks" / "chunks.jsonl", encoding="utf-8"):
        c = json.loads(line)
        by_doc.setdefault(c["doc"], []).append(c)
    return by_doc


def find(by_doc, slug, quote):
    q = norm(quote)
    hits = [c for c in by_doc.get(slug, []) if q in norm(c["text"])]
    if not hits:                       # 청크 경계에 걸친 인용: 이웃 청크를 이어 붙여 본다
        cs = by_doc.get(slug, [])
        for a, b in zip(cs, cs[1:]):
            if q in norm(a["text"] + b["text"]):
                return a
    return hits[0] if hits else None


MANIFEST = {m["doc"]: m for m in json.load(open(BASE / "chunks" / "manifest.json", encoding="utf-8"))}
RESOLVED = re.compile(r'^\[\^[\w-]+\]: `([\w-]+)#(\d{3})`', re.M)
REFS = re.compile(r"<!-- refs:start -->.*?<!-- refs:end -->", re.S)


def fill_refs(s):
    """`<!-- refs:start -->…<!-- refs:end -->` 자리에 각주에서 쓴 문서 표를 채우고, frontmatter sources 를 맞춘다."""
    used = {}
    for doc, n in RESOLVED.findall(s):
        used.setdefault(doc, []).append(f"#{n}")
    if not used:
        return s
    if REFS.search(s):
        rows = ["<!-- refs:start -->", "| 문서 | 원본 경로 | 근거 등급 | 쓴 청크 |", "|---|---|---|---|"]
        for doc, ids in sorted(used.items(), key=lambda kv: (MANIFEST[kv[0]]["authority"], kv[0])):
            m = MANIFEST[doc]
            rows.append(f"| [[sources/{doc}]] | `{m['path']}` | {m['authority']} | {', '.join(sorted(set(ids)))} |")
        rows.append("<!-- refs:end -->")
        s = REFS.sub(lambda _: "\n".join(rows), s)
    m = re.search(r"^sources: \[(.*?)\]$", s, re.M)
    if m:
        cur = [x.strip() for x in m.group(1).split(",") if x.strip()]
        merged = cur + [d for d in sorted(used) if d not in cur]
        s = s[:m.start()] + f"sources: [{', '.join(merged)}]" + s[m.end():]
    return s


def main():
    by_doc = load_chunks()
    errors = changed = 0
    for p in sorted(WIKI.rglob("*.md")):
        s = p.read_text(encoding="utf-8")

        def rep(m):
            nonlocal errors
            key, slug, quote = m.groups()
            c = find(by_doc, slug, quote)
            if not c:
                errors += 1
                print(f"[없음] {p.relative_to(WIKI)} [^{key}] @{slug} \"{quote}\"")
                return m.group(0)
            return f'[^{key}]: `{c["id"]}` ({c["loc"]}) · "{quote}"'

        new = PENDING.sub(rep, s)
        new = fill_refs(new)
        if new != s:
            p.write_text(new, encoding="utf-8")
            changed += 1
    print(f"고친 파일 {changed}, 찾지 못한 인용 {errors}")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
