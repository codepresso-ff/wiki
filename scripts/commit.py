"""위키 변경을 커밋하고(선택) GitHub 에 올린다. 사람이 손으로 고쳤을 때도, backend 자동 반영도 이 스크립트를 쓴다.

    python scripts/commit.py                 # wiki/log.md 에 새로 더한 마지막 머리글을 커밋 메시지로
    python scripts/commit.py -m "메시지"      # 메시지 직접 지정
    python scripts/commit.py --push          # 커밋 뒤 원격 변경을 받아(rebase) 올림
    python scripts/commit.py --pull          # 커밋 없이 원격 변경만 받음(fast-forward)

규칙(CLAUDE.md 10장)
    - 작업 한 번 = log.md 항목 하나 = 커밋 하나. 메시지는 로그 머리글 `[날짜] 작업 | 제목`.
    - 커밋 전 검사(scripts/precommit.py)를 통과해야 한다. 우회(--no-verify)하지 않는다.
    - 이력을 고쳐 쓰지 않는다(force push · rebase 로 이미 올린 커밋 바꾸기 금지). 되돌릴 때는 git revert.
종료 코드: 0 성공(바뀐 것 없음 포함), 1 실패.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
HEAD_RE = re.compile(r"^\+## (\[\d{4}-\d{2}-\d{2}\] \w+ \| .+)$")


def git(*args, check=True) -> subprocess.CompletedProcess:
    r = subprocess.run(["git", *args], cwd=BASE, capture_output=True, text=True, encoding="utf-8")
    if check and r.returncode:
        raise SystemExit(f"git {' '.join(args)} 실패: {(r.stderr or r.stdout).strip()[-1500:]}")
    return r


def branch() -> str:
    return git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()


def has_remote() -> bool:
    return bool(git("remote", check=False).stdout.strip())


def log_message() -> str:
    heads = [m.group(1) for ln in git("diff", "--cached", "-U0", "--", "wiki/log.md").stdout.splitlines() if (m := HEAD_RE.match(ln))]
    return heads[-1] if heads else ""


def pull() -> None:
    if has_remote():
        r = git("pull", "--ff-only", "-q", "origin", branch(), check=False)
        if r.returncode:
            raise SystemExit("원격 변경을 fast-forward 로 받지 못했습니다(로컬에 올리지 않은 커밋이 있으면 --push 로 합치세요): "
                             + (r.stderr or r.stdout).strip()[-800:])


def push() -> None:
    if not has_remote():
        print("원격(origin)이 없어 올리지 않음")
        return
    b = branch()
    r = git("pull", "--rebase", "-q", "origin", b, check=False)
    if r.returncode and "couldn't find remote ref" not in (r.stderr + r.stdout):
        git("rebase", "--abort", check=False)
        raise SystemExit("원격 변경과 충돌합니다. git status 로 확인하고 직접 합치세요: " + (r.stderr or r.stdout).strip()[-800:])
    git("push", "-q", "-u", "origin", b)
    print(f"올림: origin/{b}")


def commit(message: str = "") -> str:
    """바뀐 것을 모두 스테이지하고 커밋. 커밋 해시(바뀐 것이 없으면 '')."""
    git("config", "core.hooksPath", "scripts/git-hooks")
    git("add", "-A")
    if git("diff", "--cached", "--quiet", check=False).returncode == 0:
        return ""
    message = message or log_message()
    if not message:
        git("reset", "-q", check=False)
        raise SystemExit("커밋 메시지가 없습니다. wiki/log.md 에 작업 기록을 추가하거나 -m 으로 메시지를 주세요.")
    r = git("commit", "-q", "-m", message, check=False)
    if r.returncode:
        git("reset", "-q", check=False)
        raise SystemExit((r.stdout + r.stderr).strip()[-3000:])
    return git("rev-parse", "HEAD").stdout.strip()


def main(argv=None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="위키 변경 커밋 · 올리기")
    ap.add_argument("-m", "--message", default="")
    ap.add_argument("--push", action="store_true", help="커밋 뒤 원격에 올림")
    ap.add_argument("--pull", action="store_true", help="커밋 없이 원격 변경만 받음")
    a = ap.parse_args(argv)
    try:
        if a.pull:
            pull()
            print("받음:", git("rev-parse", "--short", "HEAD").stdout.strip())
            return 0
        h = commit(a.message)
        print(f"커밋: {h[:7]}" if h else "바뀐 것 없음")
        if a.push:
            push()
        return 0
    except SystemExit as e:
        print("오류:", e)
        return 1


if __name__ == "__main__":
    sys.exit(main())
