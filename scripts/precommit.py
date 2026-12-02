"""위키 커밋 전 검사(pre-commit 훅이 부름). 문제가 있으면 종료 코드 1로 커밋을 막는다.

1. 올리면 안 되는 파일: inbox/ 의 원본, 원본 형식(PDF·HWP·HWPX·DOCX·XLSX 등), 비밀 파일
2. 개인 연락처: 새로 더하는 줄에 휴대전화 번호가 있으면 막는다(청크는 chunk.py 가 가림)
3. 작업 기록: wiki/ · chunks/ 를 바꾸면 같은 커밋에 wiki/log.md 항목이 있어야 한다(CLAUDE.md 6, 10장)
4. log.md 는 추가만: 이전 커밋의 내용이 그대로 앞에 남아 있어야 한다
5. lint.py 문제 0
"""
import re
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
BLOCK = re.compile(r"(^inbox/(?!\.gitkeep$))|\.(pdf|hwp|hwpx|docx|xlsx|xls|pptx|zip)$|(^|/)\.env($|\.)"
                   r"|firebase-adminsdk.*\.json$|(^|/)service-account.*\.json$|(^|/)secrets/", re.I)
PHONE = re.compile(r"01[0-9]-\d{3,4}-\d{4}")
LOG = "wiki/log.md"


def git(*args, check=True) -> str:
    r = subprocess.run(["git", *args], cwd=BASE, capture_output=True, text=True, encoding="utf-8")
    if check and r.returncode:
        raise RuntimeError(r.stderr.strip())
    return r.stdout


def has_head() -> bool:
    return subprocess.run(["git", "rev-parse", "--verify", "-q", "HEAD"], cwd=BASE, capture_output=True).returncode == 0


def main() -> int:
    problems = []
    staged = [f for f in git("diff", "--cached", "--name-only", "--diff-filter=ACMR").splitlines() if f]
    changed = [f for f in git("diff", "--cached", "--name-only").splitlines() if f]   # 지운 파일 포함

    bad = [f for f in staged if BLOCK.search(f)]
    if bad:
        problems.append("올리지 않는 파일(원본·inbox·비밀): " + ", ".join(bad[:10]) + "  → git restore --staged <파일>")

    added = [ln[1:] for ln in git("diff", "--cached", "-U0").splitlines() if ln.startswith("+") and not ln.startswith("+++")]
    if any(PHONE.search(ln) for ln in added):
        problems.append("새로 더한 줄에 휴대전화 번호가 있습니다. 가린 뒤 다시 커밋하세요.")

    if has_head():
        touches = [f for f in changed if f.startswith(("wiki/", "chunks/"))]
        if touches and LOG not in changed:
            problems.append(f"wiki/ · chunks/ 를 바꾸면서 {LOG} 에 작업 기록이 없습니다(CLAUDE.md 6장 형식으로 한 항목 추가).")
        if LOG in changed:
            before = git("show", f"HEAD:{LOG}", check=False).rstrip("\n")
            now = git("show", f":{LOG}", check=False)
            if before and not now.startswith(before):
                problems.append(f"{LOG} 는 추가만 합니다. 이전 기록이 바뀌거나 지워졌습니다.")

    r = subprocess.run([sys.executable, "scripts/lint.py"], cwd=BASE, capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        problems.append("lint.py 문제:\n" + "\n".join(r.stdout.splitlines()[:15]))

    if problems:
        print("[차단] 위키 커밋 전 검사")
        for p in problems:
            print("  -", p)
        return 1
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
