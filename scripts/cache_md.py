"""원문 캐시(../_cache)를 Markdown 변환기로 다시 만든다 — HWP · HWPX · DOCX(워드).

처음 구축 때의 캐시는 평문 추출이라 표가 칸마다 한 줄로 흩어졌다(예: '사업명\\n발주처\\n기간…').
backend 의 문서 변환기(agent/step02_doc_converter.py: HWP5 레코드 · HWPX XML · DOCX → Markdown)로 다시 만들면
표가 'a | b | c' 행으로 남는다. 위키 자동 반영(wiki_ingest.py)이 새 문서에 쓰는 것과 같은 변환이다.

캐시가 바뀌면 청크 경계와 번호가 바뀐다. 그래서 순서대로 한다.
  1. 캐시 다시 만들기(바뀐 문서만 기록)
  2. python3 scripts/chunk.py
  3. 각주의 청크 ID 다시 맞추기: 바뀐 문서의 각주마다, 인용("…")이 들어 있는 새 청크를 찾아 ID · 위치를 고친다
     (공백 · '|' 를 무시하고 비교하므로 표 칸 사이 구분자가 달라도 같은 인용으로 찾는다). 못 찾으면 고치지 않고 보고한다.
  4. lint · cite · build_index · build_html

    python3 scripts/cache_md.py              # 1~3 (기본: hwp · hwpx · docx)
    python3 scripts/cache_md.py --dry-run    # 무엇이 바뀌는지만
backend 위치: 환경 변수 BACKEND_DIR, 없으면 ../../backend (ff 와 나란한 폴더).
"""
import argparse
import json
import os
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]          # llm-wiki/
FF = BASE.parent
CACHE = FF / "_cache"
SRC = FF / "교육생배포"
FORMATS = (".hwp", ".hwpx", ".docx")
FOOT = re.compile(r'^(\[\^[\w-]+\]: )`([\w-]+)#(\d{3})` \(([^)]*)\) · "(.+)"\s*$', re.M)


def nfc(s):
    return unicodedata.normalize("NFC", s)


def norm(s):
    return re.sub(r"[\s|]+", "", nfc(s))


def backend_agent() -> Path:
    b = Path(os.environ.get("BACKEND_DIR") or FF.parent / "backend").resolve()
    p = b / "agent"
    if not (p / "step02_doc_converter.py").exists():
        raise SystemExit(f"backend 문서 변환기를 찾지 못했습니다: {p} (BACKEND_DIR 로 지정)")
    return p


def rebuild(dry: bool) -> list[str]:
    sys.path.insert(0, str(BASE / "scripts"))
    sys.path.insert(0, str(backend_agent()))
    import chunk
    from wiki_ingest import to_cache_text       # backend: 변환기 → _cache 형식
    changed = []
    for slug, path, *_ in chunk.DOCS:
        if Path(path).suffix.lower() not in FORMATS:
            continue
        src = SRC / path
        cache = chunk.cache_file(path)
        new = to_cache_text(src, path) + "\n"
        old = cache.read_text(encoding="utf-8")
        if norm(new) == norm(old) and new.count("|") == old.count("|"):
            continue
        changed.append(slug)
        print(f"  {slug:24s} {len(old):7d}자 → {len(new):7d}자  표 행 {new.count(' | ') and sum(1 for l in new.splitlines() if ' | ' in l)}")
        if not dry:
            cache.write_text(new, encoding="utf-8")
    return changed


def remap(slugs: list[str]) -> tuple[int, list[str]]:
    chunks = {}
    for line in open(BASE / "chunks" / "chunks.jsonl", encoding="utf-8"):
        c = json.loads(line)
        chunks.setdefault(c["doc"], []).append(c)
    fixed, missing = 0, []
    for p in sorted((BASE / "wiki").rglob("*.md")):
        text = p.read_text(encoding="utf-8")

        def sub(m):
            nonlocal fixed
            head, slug, num, loc, quote = m.groups()
            if slug not in slugs:
                return m.group(0)
            q, cs = norm(quote), chunks.get(slug, [])
            for i, c in enumerate(cs):    # 인용이 이 청크에(또는 다음 청크와 이어서) 있으면
                nxt = cs[i + 1]["text"] if i + 1 < len(cs) else ""
                if q in norm(c["text"]) or (q in norm(c["text"] + nxt) and q not in norm(nxt)):
                    new = f'{head}`{c["id"]}` ({c["loc"]}) · "{quote}"'
                    if new != m.group(0):
                        fixed += 1
                    return new
            missing.append(f"{p.relative_to(BASE / 'wiki')}: {slug}#{num} \"{quote[:40]}\"")
            return m.group(0)

        out = FOOT.sub(sub, text)
        if out != text:
            p.write_text(out, encoding="utf-8")
    return fixed, missing


def main():
    try:
        import olefile  # noqa: F401  HWP 해석에 필요(backend 가상환경에 있음)
    except ImportError:
        py = backend_agent().parent / ".venv" / "bin" / "python"
        if py.exists() and Path(sys.executable).resolve() != py.resolve():
            os.execv(str(py), [str(py), *sys.argv])
        raise SystemExit("olefile 이 없습니다: backend 가상환경 python 으로 실행하세요")
    ap = argparse.ArgumentParser(description="HWP · HWPX · DOCX 원문 캐시를 Markdown 변환으로 다시 만들고 각주 청크 ID를 맞춤")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    changed = rebuild(a.dry_run)
    print(f"바뀐 캐시 {len(changed)}개" + (" (미리 보기)" if a.dry_run else ""))
    if a.dry_run or not changed:
        return
    subprocess.run([sys.executable, str(BASE / "scripts" / "chunk.py")], check=True, stdout=subprocess.DEVNULL)
    fixed, missing = remap(changed)
    print(f"각주 청크 ID 고침 {fixed}개 · 못 찾음 {len(missing)}개")
    for x in missing:
        print("  - " + x)


if __name__ == "__main__":
    main()
