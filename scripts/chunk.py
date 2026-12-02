"""원문 텍스트 캐시(../_cache)를 청크로 나눈다.

출력
- chunks/chunks.jsonl : 청크 1개 = 1줄 {id, doc, loc, kind, text, sha}
- chunks/manifest.json : 문서 목록 {doc, path, format, group, authority, visibility, chunks, sha}

규칙
- 원본(교육생배포/)과 캐시(_cache/)는 읽기만 한다.
- 청크 ID = <문서 slug>#<3자리 순번>. 같은 원문이면 다시 돌려도 ID가 같다.
- PDF: 쪽(--- pN) 경계를 넘지 않는다.  xlsx: 표 1행 = 1청크(머리글 행을 앞에 붙인다).
- hwp/hwpx/docx/txt: 문단을 이어 붙이되 약 600자에서 끊는다. 제목(Ⅰ. / 1 / □ / 표 N.)에서 새 청크를 시작한다.
- 개인정보(휴대전화, 자택 주소)는 청크에 넣기 전에 가린다.
"""
import hashlib
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]          # ff/
CACHE = ROOT / "_cache"
OUT = ROOT / "llm-wiki" / "chunks"
MAX = 600


def nfc(s):
    return unicodedata.normalize("NFC", s)


# slug, 원본 경로(교육생배포 기준), 묶음, 근거 등급(낮을수록 우선), 공개 범위
DOCS = [
    ("problem-sheet",        "00_문제지_문제03.pdf",                                   "과제", 9, "내부"),
    ("data-guide",           "01_자료설명서.pdf",                                      "과제", 9, "내부"),
    ("gov-guide",            "02_정부사업안내서.pdf",                                  "과제", 9, "내부"),
    ("bid-notice",           "자료/01_예시공고/입찰공고문(유의서 포함).hwp",            "공고", 1, "공개"),
    ("rfp",                  "자료/01_예시공고/제안요청서.hwpx",                        "공고", 1, "공개"),
    ("submit-forms",         "자료/01_예시공고/제출서식.hwp",                           "공고", 1, "공개"),
    ("proposal-univ-c",      "자료/02_지난제안서/대학C_역량강화_제안서_최종.hwpx",      "지난제안서", 5, "내부"),
    ("proposal-inst-d",      "자료/02_지난제안서/연구기관D_전문인력양성_제안서_최종_수정2.hwpx", "지난제안서", 5, "내부"),
    ("investment-terms",     "자료/03_회사자료/기타/투자계약_주요조건_요약.pdf",        "회사자료", 9, "대외비"),
    ("perf-list-v3",         "자료/03_회사자료/수행실적_정리_v3.xlsx",                  "회사자료", 4, "내부"),
    ("cert-perf-assoc-f",    "자료/03_회사자료/실적증명/산업협회F_실적증명서.pdf",      "증빙", 1, "내부"),
    ("cert-perf-telecom-b",  "자료/03_회사자료/실적증명/통신대기업B_실적증명서.pdf",    "증빙", 1, "내부"),
    ("insurance-2512",       "자료/03_회사자료/인력/4대보험_가입자_요약_2512.xlsx",     "증빙", 2, "내부"),
    ("cv-byeon-seungho",     "자료/03_회사자료/인력/변승호_이력서_투입후보.pdf",        "인력", 3, "내부"),
    ("cv-yeon-seojin",       "자료/03_회사자료/인력/연서진_이력서.pdf",                 "인력", 3, "내부"),
    ("cv-gil-taeo",          "자료/03_회사자료/인력/이력서_길태오(2025).docx",          "인력", 3, "내부"),
    ("cv-seok-dawon",        "자료/03_회사자료/인력/이력서_석다원.docx",                "인력", 3, "내부"),
    ("cv-jung-dasol",        "자료/03_회사자료/인력/이력서_정다솔.docx",                "인력", 3, "내부"),
    ("cv-ha-yerin",          "자료/03_회사자료/인력/이력서_하예린_최종.hwpx",           "인력", 3, "개인정보"),
    ("cv-tak-jian",          "자료/03_회사자료/인력/탁지안_강사프로필.hwpx",            "인력", 3, "내부"),
    ("cv-pyo-haram",         "자료/03_회사자료/인력/표하람 이력서.hwpx",                "인력", 3, "내부"),
    ("cert-iso9001",         "자료/03_회사자료/인증_수상/ISO9001_인증서.pdf",           "증빙", 2, "내부"),
    ("cert-rnd-lab",         "자료/03_회사자료/인증_수상/기업부설연구소_인정서.pdf",    "증빙", 2, "내부"),
    ("cert-venture",         "자료/03_회사자료/인증_수상/벤처기업확인서.pdf",           "증빙", 2, "내부"),
    ("award-ai-contest-2024","자료/03_회사자료/인증_수상/상장_AI교육경진대회_2024.pdf", "증빙", 2, "내부"),
    ("curriculum-hwpx-2511", "자료/03_회사자료/커리큘럼/커리큘럼(교육기획팀 전달).hwpx", "커리큘럼", 3, "내부"),
    ("curriculum-final",     "자료/03_회사자료/커리큘럼/커리큘럼_최종.xlsx",            "커리큘럼", 3, "내부"),
    ("curriculum-final-rev", "자료/03_회사자료/커리큘럼/커리큘럼_최종_수정.xlsx",       "커리큘럼", 3, "내부"),
    ("company-profile-2025", "자료/03_회사자료/회사소개서_2025.pdf",                    "회사자료", 4, "내부"),
    ("result-01-selected",   "자료/04_결과자료/결과통보_01_선정_공공기관교육용역.txt",   "결과", 1, "내부"),
    ("result-02-elearning",  "자료/04_결과자료/결과통보_02_탈락_이러닝플랫폼구축.txt",   "결과", 1, "내부"),
    ("result-03-univ",       "자료/04_결과자료/결과통보_03_탈락_대학교육용역.txt",       "결과", 1, "내부"),
    ("result-04-voucher",    "자료/04_결과자료/결과통보_04_탈락_바우처공급기업.txt",     "결과", 1, "내부"),
    ("review-univ",          "자료/04_결과자료/평가의견_대학교육용역.pdf",               "결과", 1, "내부"),
    ("review-voucher",       "자료/04_결과자료/평가의견_바우처공급기업.pdf",             "결과", 1, "내부"),
    ("review-elearning",     "자료/04_결과자료/평가의견_이러닝플랫폼구축.pdf",           "결과", 1, "내부"),
    ("draft-ai",             "자료/05_작성참고/사업이해_AI초안.docx",                   "작성참고", 6, "내부"),
    ("draft-revised",        "자료/05_작성참고/사업이해_수정본.hwpx",                   "작성참고", 6, "내부"),
]

MASKS = [
    (re.compile(r"01[0-9]-\d{3,4}-\d{4}"), "[휴대전화 가림]"),
    (re.compile(r"서울특별시 [^\n]*호"), "[자택 주소 가림]"),
]
HEADING = re.compile(r"^(Ⅰ|Ⅱ|Ⅲ|Ⅳ|Ⅴ|Ⅵ|Ⅶ|[0-9]{1,2}[ .]|□|표 [0-9]+\.|## sheet:|제\s*목|[가-하]\. )")
NOISE = re.compile(r"[\u0000-\u0008\u000b\u000c\u000e-\u001f]|[-]|[捤獥汤捯湰灧氠瑢]+")


def cache_file(path):
    name = nfc(path).replace("/", "__") + ".txt"
    for p in CACHE.glob("*.txt"):
        if nfc(p.name) == name:
            return p
    raise FileNotFoundError(name)


def clean(text):
    text = nfc(text)
    for rx, rep in MASKS:
        text = rx.sub(rep, text)
    text = NOISE.sub("", text)
    return text


def chunk_xlsx(lines):
    out, sheet, header = [], None, None
    for ln in lines:
        if ln.startswith("## sheet:"):
            sheet, header = ln[9:].strip(), None
            continue
        if not ln.strip() or "가상 자료" in ln and ln.count("|") >= 3 and not ln.split("|")[1].strip():
            continue
        if header is None:
            header = ln
            continue
        out.append((f"sheet:{sheet}", f"[{sheet}] {header}\n{ln}"))
    return out


def chunk_paragraphs(lines, loc_prefix=""):
    out, buf, page = [], [], loc_prefix

    def flush():
        if buf:
            out.append((page, "\n".join(buf)))
            buf.clear()

    for ln in lines:
        m = re.match(r"^--- p(\d+)", ln)
        if m:
            flush()
            page = f"p{m.group(1)}"
            continue
        s = ln.strip()
        if not s:
            continue
        if buf and (HEADING.match(s) or sum(len(b) for b in buf) + len(s) > MAX):
            flush()
        buf.append(s)
    flush()
    return out


def extra_docs():
    """처음 구축 뒤 들어온 문서(chunks/extra_docs.json). path 는 ff/ 기준이고, 원문 텍스트는 _cache/<path의 / 를 __ 로>.txt."""
    p = OUT / "extra_docs.json"
    if not p.exists():
        return []
    return [(d["slug"], d["path"], d["group"], d["authority"], d["visibility"]) for d in json.loads(p.read_text(encoding="utf-8"))]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    manifest, rows = [], []
    extra = {d[0] for d in extra_docs()}
    for slug, path, group, authority, vis in DOCS + extra_docs():
        raw = cache_file(path).read_text(encoding="utf-8")
        lines = clean(raw).splitlines()
        lines = [l for l in lines if not l.startswith("# source:")]
        fmt = Path(path).suffix.lstrip(".")
        parts = chunk_xlsx(lines) if fmt == "xlsx" else chunk_paragraphs(lines, "p1" if fmt == "pdf" else "")
        ids = []
        for i, (loc, text) in enumerate(parts, 1):
            cid = f"{slug}#{i:03d}"
            ids.append(cid)
            rows.append({"id": cid, "doc": slug, "loc": loc or f"문단{i}", "text": text,
                         "sha": hashlib.sha1(text.encode()).hexdigest()[:12]})
        manifest.append({"doc": slug, "path": path if slug in extra else f"교육생배포/{path}", "format": fmt, "group": group,
                         "authority": authority, "visibility": vis, "chunks": len(ids),
                         "chars": sum(len(r["text"]) for r in rows if r["doc"] == slug),
                         "sha": hashlib.sha1(raw.encode()).hexdigest()[:12]})
    with open(OUT / "chunks.jsonl", "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"docs {len(manifest)}  chunks {len(rows)}")
    for m in manifest:
        print(f"  {m['doc']:24s} {m['format']:5s} {m['chunks']:4d}")


if __name__ == "__main__":
    main()
