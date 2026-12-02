"""wiki/index.md 를 페이지 frontmatter 로 다시 만든다. ingest·resolve 뒤에 돌린다."""
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
WIKI = BASE / "wiki"
GROUPS = [
    ("개요", "overview", None),
    ("회사", "entity", "company"), ("사람", "entity", "person"), ("실적(사업)", "entity", "project"),
    ("인증·수상·등급", "entity", "cert"), ("입찰·제안", "entity", "bid"), ("커리큘럼", "entity", "curriculum"),
    ("충돌·미확인", "conflict", None), ("개념·규칙", "concept", None), ("분석", "synthesis", None),
    ("원본 문서", "source", None),
]


def fm(s):
    m = re.match(r"^---\n(.*?)\n---\n", s, re.S)
    out = {}
    for line in (m.group(1).splitlines() if m else []):
        if ":" in line:
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip()
    return out


def main():
    pages = []
    for p in sorted(WIKI.rglob("*.md")):
        if p.name in ("index.md", "log.md"):
            continue
        pages.append((str(p.relative_to(WIKI))[:-3], fm(p.read_text(encoding="utf-8"))))
    manifest = {m["doc"]: m for m in json.load(open(BASE / "chunks" / "manifest.json", encoding="utf-8"))}
    n_chunks = sum(m["chunks"] for m in manifest.values())
    lines = ["# 색인", "",
             f"페이지 {len(pages)}개 · 원본 문서 {len(manifest)}개 · 청크 {n_chunks}개. 질문을 받으면 이 파일부터 읽는다.", ""]
    for label, t, et in GROUPS:
        sel = [(k, f) for k, f in pages if f.get("type") == t and (et is None or f.get("entity_type") == et)]
        if not sel:
            continue
        lines += [f"## {label} ({len(sel)})", ""]
        if t == "conflict":
            lines += ["| 페이지 | 등급 | 상태 | 결정권자 |", "|---|---|---|---|"]
            for k, f in sel:
                lines.append(f"| [[{k}]] {f['title']} | {f.get('grade')} | {f.get('status')} | {f.get('decider')} |")
        elif t == "source":
            lines += ["| 페이지 | 묶음 | 근거 등급 | 청크 |", "|---|---|---|---|"]
            for k, f in sorted(sel, key=lambda x: (manifest[x[0].split('/')[-1]]["group"], x[0])):
                m = manifest[k.split("/")[-1]]
                lines.append(f"| [[{k}]] {f['title']} | {m['group']} | {m['authority']} | {m['chunks']} |")
        else:
            for k, f in sel:
                lines.append(f"- [[{k}]] — {f['title']}")
        lines.append("")
    lines += ["## 기록", "", "- [[log]] — 작업 기록(추가만 함)", ""]
    (WIKI / "index.md").write_text("\n".join(lines), encoding="utf-8")
    print("index pages", len(pages))


if __name__ == "__main__":
    main()
