"""위키 구성을 보여 주는 HTML(../LLM_Wiki_구조.html)을 만든다. 위키를 고친 뒤 다시 돌린다.

페이지 원문(markdown), 청크, manifest, CLAUDE.md 를 HTML 안에 넣는다. 외부 파일·네트워크를 쓰지 않는다.
"""
import json
import sys
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
WIKI = BASE / "wiki"
OUT = BASE.parent / "LLM_Wiki_구조.html"
LINK = re.compile(r"\[\[([^\]|#]+)(?:[|#][^\]]*)?\]\]")


def fm(s):
    m = re.match(r"^---\n(.*?)\n---\n", s, re.S)
    out = {}
    for line in (m.group(1).splitlines() if m else []):
        if ":" in line:
            k, v = line.split(":", 1)
            v = v.strip()
            out[k.strip()] = [x.strip() for x in v[1:-1].split(",") if x.strip()] if v.startswith("[") else v
    return out


PUBLIC = "--public" in sys.argv  # Firebase hosting 용: 대외비 문서 청크 원문을 뺀다
PUBLIC_OUT = BASE.parent / "verify-app" / "public" / "wiki" / "index.html"


def main():
    pages = {}
    for p in sorted(WIKI.rglob("*.md")):
        key = str(p.relative_to(WIKI))[:-3]
        s = p.read_text(encoding="utf-8")
        f = fm(s)
        pages[key] = {"md": s, "fm": f, "links": sorted({l.strip() for l in LINK.findall(s)} - {key}),
                      "cites": sorted(set(re.findall(r"`([\w-]+#\d{3})`", s)))}
    chunks = [json.loads(l) for l in open(BASE / "chunks" / "chunks.jsonl", encoding="utf-8")]
    used = {c for p in pages.values() for c in p["cites"]}
    manifest = json.load(open(BASE / "chunks" / "manifest.json", encoding="utf-8"))
    vis = {m["doc"]: m["visibility"] for m in manifest}
    data = {
        "pages": pages,
        "chunks": {c["id"]: {"doc": c["doc"], "loc": c["loc"],
                             "text": "[대외비 문서라 공개본에서 원문을 뺐어요]" if PUBLIC and vis[c["doc"]] == "대외비" else c["text"]}
                   for c in chunks if c["id"] in used},
        "manifest": manifest,
        "nchunks": len(chunks),
        "claude": (BASE / "CLAUDE.md").read_text(encoding="utf-8"),
    }
    html = TEMPLATE.replace("/*DATA*/", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
    out = PUBLIC_OUT if PUBLIC else OUT
    out.parent.mkdir(parents=True, exist_ok=True)
    if PUBLIC:
        for bad in ("30억", "180억", "상환전환"):
            assert bad not in html, f"공개본에 대외비 문자열: {bad}"
    out.write_text(html, encoding="utf-8")
    print(out, f"{len(html)//1024}KB", "pages", len(pages), "cited chunks", len(used))


TEMPLATE = r"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>LLM Wiki 구조 — 러닝메이트랩 제안 자료</title>
<style>
:root{--bg:#f7f6f2;--card:#fff;--ink:#1f2328;--mute:#5f6b7a;--line:#dedcd4;--soft:#f0eee7;--blue:#2f6fdb;--red:#d92d20;--amber:#b54708;--green:#067647;--violet:#6941c6;--teal:#0e7490;--gray:#667085}
@media (prefers-color-scheme:dark){:root{--bg:#15171a;--card:#1e2125;--ink:#e8e8e6;--mute:#9aa1ab;--line:#383c42;--soft:#25292e;--blue:#6f9cf0;--red:#f97066;--amber:#f79009;--green:#47cd89;--violet:#a48afb;--teal:#22d3ee;--gray:#98a2b3}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.65 -apple-system,"Apple SD Gothic Neo","Noto Sans KR",sans-serif;word-break:keep-all;overflow-wrap:anywhere}
main{max-width:1180px;margin:0 auto;padding:28px 20px 80px}
h1{font-size:26px;margin:0 0 4px;letter-spacing:-.01em}
h2{font-size:19px;margin:44px 0 10px;padding-top:6px}
h3{font-size:16px;margin:18px 0 6px}
p{margin:6px 0}
.mute{color:var(--mute);font-size:13px}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 18px}
.grid{display:grid;gap:12px}
.stats{grid-template-columns:repeat(auto-fit,minmax(150px,1fr));margin-top:18px}
.stat b{display:block;font-size:26px;font-variant-numeric:tabular-nums;line-height:1.2}
.stat span{color:var(--mute);font-size:13px}
nav.toc{display:flex;gap:6px;flex-wrap:wrap;margin-top:14px}
nav.toc a{font-size:13px;border:1px solid var(--line);border-radius:99px;padding:2px 11px;color:var(--ink);text-decoration:none;background:var(--card)}
table{border-collapse:collapse;width:100%;font-size:14px}
th,td{border-bottom:1px solid var(--line);padding:7px 8px;text-align:left;vertical-align:top}
th{font-size:12.5px;color:var(--mute);font-weight:600}
td.num,th.num{text-align:right;font-variant-numeric:tabular-nums}
code{font:12.5px/1.4 ui-monospace,Menlo,monospace;background:var(--soft);padding:1px 5px;border-radius:5px}
.tag{display:inline-block;font-size:12px;border:1px solid var(--line);border-radius:99px;padding:0 8px;white-space:nowrap;line-height:1.6}
.dot{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:5px;vertical-align:0}
.flow svg{width:100%;height:auto;display:block}
.two{grid-template-columns:1fr 1fr}
@media (max-width:820px){.two{grid-template-columns:1fr}}
pre.tree{font:13px/1.55 ui-monospace,Menlo,monospace;margin:0;white-space:pre;overflow:auto}
#graph{width:100%;height:700px;display:block;background:var(--card);border:1px solid var(--line);border-radius:12px;touch-action:none}
.legend{display:flex;gap:14px;flex-wrap:wrap;font-size:13px;margin:8px 0}
.browser{display:grid;grid-template-columns:300px 1fr;gap:12px;min-height:640px}
@media (max-width:820px){.browser{grid-template-columns:1fr}}
#plist{max-height:760px;overflow:auto;padding:8px}
#plist input{width:100%;font:inherit;padding:7px 10px;border:1px solid var(--line);border-radius:8px;background:var(--card);color:var(--ink);margin-bottom:8px}
#plist .grp{font-size:12px;color:var(--mute);font-weight:600;margin:10px 4px 2px}
#plist button{display:block;width:100%;text-align:left;border:0;background:none;color:var(--ink);font:inherit;font-size:13.5px;padding:4px 8px;border-radius:6px;cursor:pointer}
#plist button:hover{background:var(--soft)}
#plist button.on{background:var(--blue);color:#fff}
#view{max-height:760px;overflow:auto;padding:18px 22px}
#view h1{font-size:21px;margin:0 0 6px}
#view h2{font-size:16px;margin:22px 0 6px;padding:0}
#view table{margin:6px 0}
#view ul,#view ol{padding-left:22px;margin:6px 0}
#view a.wl{color:var(--blue);cursor:pointer;text-decoration:none;border-bottom:1px dashed var(--blue)}
#view a.wl.dead{color:var(--red);border-color:var(--red)}
.fact{font:12px ui-monospace,Menlo,monospace;background:color-mix(in srgb,var(--violet) 14%,transparent);color:var(--violet);border-radius:5px;padding:0 5px}
.fm{display:flex;gap:6px;flex-wrap:wrap;margin:0 0 12px}
.foot{font-size:13px;border-top:1px solid var(--line);margin-top:10px;padding-top:6px}
.foot li{margin:4px 0}
.cid{font:12px ui-monospace,Menlo,monospace;color:var(--teal);cursor:pointer;border-bottom:1px dashed var(--teal)}
sup a{color:var(--teal);text-decoration:none;cursor:pointer;font-size:11px}
#chunk{position:fixed;right:18px;bottom:18px;width:min(460px,92vw);max-height:60vh;overflow:auto;display:none;z-index:20;box-shadow:0 10px 30px rgba(0,0,0,.18)}
#chunk pre{white-space:pre-wrap;font:13px/1.55 -apple-system,"Apple SD Gothic Neo",sans-serif;margin:8px 0 0;background:var(--soft);padding:10px;border-radius:8px}
#chunk mark{background:#fde68a;color:#1f2328;border-radius:3px}
#chunk .x{float:right;border:1px solid var(--line);background:var(--card);color:var(--ink);border-radius:6px;cursor:pointer}
details.claude pre{white-space:pre-wrap;font:12.5px/1.55 ui-monospace,Menlo,monospace;max-height:520px;overflow:auto;background:var(--soft);padding:12px;border-radius:8px}
.st-미해결{color:var(--red);border-color:var(--red)}
.st-기준데이터미등록{color:var(--amber);border-color:var(--amber)}
.st-해결{color:var(--green);border-color:var(--green)}
#conflicts td:nth-child(n+3),#conflicts th:nth-child(n+3),#docs td:nth-child(n+2),#docs th:nth-child(n+2){white-space:nowrap}
a{color:var(--blue)}
</style>
</head>
<body>
<main>
<h1>LLM Wiki 구조 — 러닝메이트랩 제안 자료</h1>
<p class="mute">공유 폴더 문서를 청크로 나누고, 그 청크를 근거로 위키 페이지를 만들었어요. 모든 사실에 청크 단위 각주가 달려 있어요. 충돌 값은 위키가 정하지 않고, 정합성 확인 앱에서 사람이 결정한 값을 받아 적어요. 생성 시각 <span id="built"></span></p>
<div class="grid stats" id="stats"></div>
<nav class="toc">
 <a href="#s1">1. 층 구조와 흐름</a><a href="#s2">2. 폴더</a><a href="#s3">3. 페이지 유형</a><a href="#s4">4. 연결 그래프</a><a href="#s5">5. 페이지 보기</a><a href="#s6">6. 충돌 기록</a><a href="#s7">7. 원본 문서와 청크</a><a href="#s8">8. CLAUDE.md</a>
</nav>

<h2 id="s1">1. 층 구조와 작업 흐름</h2>
<p class="mute">위키는 정보를 <b>성격</b>(고정 · 누적 · 갱신)에 맞는 모양으로 저장해요. 화면은 저장 모양을 몰라요. 백엔드가 성격별 정보를 화면이 읽던 모양 그대로 <b>조립</b>해서 보내요(CLAUDE.md 3.6 · 9장).</p>
<div class="card flow">
<svg viewBox="0 0 1100 392" role="img" aria-label="원본에서 청크, 성격별로 저장한 위키, 조립, 화면으로 이어지는 흐름">
 <defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0L10,5L0,10z" fill="currentColor"/></marker></defs>
 <g font-size="13" fill="currentColor" style="color:var(--ink)">
  <g><rect x="8" y="62" width="138" height="96" rx="10" fill="var(--soft)" stroke="var(--line)"/><text x="77" y="88" text-anchor="middle" font-weight="700">원본 (raw)</text><text x="77" y="110" text-anchor="middle" fill="var(--mute)" id="svgDocs">문서</text><text x="77" y="128" text-anchor="middle" fill="var(--mute)">pdf·hwp·xlsx 등</text><text x="77" y="146" text-anchor="middle" fill="var(--red)">고치지 않음</text></g>
  <g><rect x="176" y="62" width="138" height="96" rx="10" fill="var(--card)" stroke="var(--teal)" stroke-width="1.6"/><text x="245" y="88" text-anchor="middle" font-weight="700">텍스트 · 청크</text><text x="245" y="110" text-anchor="middle" fill="var(--mute)" id="svgChunks">chunks.jsonl</text><text x="245" y="128" text-anchor="middle" fill="var(--mute)">ID = slug#001</text><text x="245" y="146" text-anchor="middle" fill="var(--mute)">개인정보 가림</text></g>
  <g><rect x="344" y="8" width="388" height="218" rx="12" fill="var(--card)" stroke="var(--blue)" stroke-width="1.6"/><text x="538" y="32" text-anchor="middle" font-weight="700">위키 (wiki/) · 성격별 저장</text>
   <g><rect x="356" y="44" width="118" height="78" rx="8" fill="color-mix(in srgb,var(--blue) 10%,transparent)" stroke="var(--blue)"/><text x="415" y="64" text-anchor="middle" font-weight="700" fill="var(--blue)">고정 <tspan id="nat고정"></tspan></text><text x="415" y="84" text-anchor="middle" font-size="11.5" fill="var(--mute)">지금 값 하나</text><text x="415" y="100" text-anchor="middle" font-size="11.5" fill="var(--mute)">+ 시점별 기록</text><text x="415" y="115" text-anchor="middle" font-size="11" fill="var(--mute)">직원 수·매출</text></g>
   <g><rect x="479" y="44" width="118" height="78" rx="8" fill="color-mix(in srgb,var(--green) 10%,transparent)" stroke="var(--green)"/><text x="538" y="64" text-anchor="middle" font-weight="700" fill="var(--green)">누적 <tspan id="nat누적"></tspan></text><text x="538" y="84" text-anchor="middle" font-size="11.5" fill="var(--mute)">기록 1건 = 1쪽</text><text x="538" y="100" text-anchor="middle" font-size="11.5" fill="var(--mute)">키: 발주처·사업·기간</text><text x="538" y="115" text-anchor="middle" font-size="11" fill="var(--mute)">실적·입찰·수상</text></g>
   <g><rect x="602" y="44" width="118" height="78" rx="8" fill="color-mix(in srgb,var(--amber) 10%,transparent)" stroke="var(--amber)"/><text x="661" y="64" text-anchor="middle" font-weight="700" fill="var(--amber)">갱신 <tspan id="nat갱신"></tspan></text><text x="661" y="84" text-anchor="middle" font-size="11.5" fill="var(--mute)">지금 값</text><text x="661" y="100" text-anchor="middle" font-size="11.5" fill="var(--mute)">+ 이력</text><text x="661" y="115" text-anchor="middle" font-size="11" fill="var(--mute)">강사·인증·커리큘럼</text></g>
   <g><rect x="356" y="132" width="364" height="40" rx="8" fill="none" stroke="var(--red)" stroke-dasharray="4 3"/><text x="538" y="150" text-anchor="middle" font-weight="700" fill="var(--red)">conflicts · 같은 대상·같은 시점일 때만 충돌</text><text x="538" y="166" text-anchor="middle" font-size="11" fill="var(--mute)">시점이 다르면 기록 · 키가 다르면 새 기록 · 새 판이면 이력</text></g>
   <text x="538" y="198" text-anchor="middle" font-size="12" fill="var(--mute)">sources (문서 1개 = 1쪽) · concepts (규칙) · syntheses (분석)</text><text x="538" y="216" text-anchor="middle" font-size="12" fill="var(--mute)">index · log · overview</text></g>
  <g><rect x="762" y="62" width="150" height="96" rx="10" fill="var(--card)" stroke="var(--teal)" stroke-width="1.6"/><text x="837" y="88" text-anchor="middle" font-weight="700">조립</text><text x="837" y="108" text-anchor="middle" fill="var(--mute)" font-size="12">company_export.py</text><text x="837" y="126" text-anchor="middle" fill="var(--mute)" font-size="12">지금 값 + 기록 n건</text><text x="837" y="144" text-anchor="middle" fill="var(--mute)" font-size="12">누적 기록은 세어서</text></g>
  <g><rect x="942" y="62" width="150" height="96" rx="10" fill="var(--soft)" stroke="var(--line)"/><text x="1017" y="88" text-anchor="middle" font-weight="700">화면 (그대로)</text><text x="1017" y="108" text-anchor="middle" fill="var(--mute)" font-size="12">공고 사이트</text><text x="1017" y="126" text-anchor="middle" fill="var(--mute)" font-size="12">회사 정보 · 자료 DB</text><text x="1017" y="144" text-anchor="middle" fill="var(--mute)" font-size="12">proposal_site/company</text></g>
  <g><rect x="762" y="182" width="150" height="56" rx="10" fill="var(--card)" stroke="var(--violet)" stroke-width="1.6"/><text x="837" y="205" text-anchor="middle" font-weight="700">기준 데이터</text><text x="837" y="225" text-anchor="middle" fill="var(--mute)" font-size="12">충돌 후보 → 사람 결정</text></g>
  <g><rect x="942" y="182" width="150" height="56" rx="10" fill="var(--soft)" stroke="var(--line)"/><text x="1017" y="205" text-anchor="middle" font-weight="700">Step 5 제안서</text><text x="1017" y="225" text-anchor="middle" fill="var(--mute)" font-size="12">{{fact:ID}} → 확정 값</text></g>
  <g stroke="var(--mute)" stroke-width="1.5" fill="none" style="color:var(--mute)">
   <path d="M146 110H173" marker-end="url(#ar)"/><path d="M314 110H341" marker-end="url(#ar)"/><path d="M732 110H759" marker-end="url(#ar)"/><path d="M912 110H939" marker-end="url(#ar)"/>
   <path d="M720 160C745 160 740 196 759 200" marker-end="url(#ar)"/><path d="M759 222C738 222 730 176 722 174" marker-end="url(#ar)" stroke="var(--violet)" style="color:var(--violet)"/>
   <path d="M912 196C928 190 960 172 990 161" marker-end="url(#ar)" stroke="var(--violet)" style="color:var(--violet)"/><path d="M912 222H939" marker-end="url(#ar)"/>
  </g>
  <text x="160" y="102" text-anchor="middle" font-size="11" fill="var(--mute)">추출</text><text x="328" y="102" text-anchor="middle" font-size="11" fill="var(--mute)">ingest</text>
  <text x="998" y="176" font-size="10.5" fill="var(--violet)">결정 값 덮어 보기</text>
 </g>
 <g font-size="13" style="color:var(--ink)" fill="currentColor">
  <text x="8" y="270" font-weight="700">작업 4가지 (CLAUDE.md 5장)</text>
  <g transform="translate(8,282)"><rect width="264" height="104" rx="10" fill="var(--card)" stroke="var(--line)"/><text x="14" y="24" font-weight="700" fill="var(--blue)">Ingest</text><text x="14" y="46" fill="var(--mute)">새 문서 → 청크 → source 페이지</text><text x="14" y="66" fill="var(--mute)">→ 성격 판정: 기록 행 · 새 기록 · 이력</text><text x="14" y="86" fill="var(--mute)">→ 남는 것만 충돌 후보 → lint · log</text></g>
  <g transform="translate(280,282)"><rect width="264" height="104" rx="10" fill="var(--card)" stroke="var(--line)"/><text x="14" y="24" font-weight="700" fill="var(--violet)">Resolve</text><text x="14" y="46" fill="var(--mute)">앱 결정 → conflict 페이지 '결정'</text><text x="14" y="66" fill="var(--mute)">채택 → 지금 값 · 옛 값은 기록/이력</text><text x="14" y="86" fill="var(--mute)">둘 다 맞음 → 페이지·행 분리</text></g>
  <g transform="translate(552,282)"><rect width="264" height="104" rx="10" fill="var(--card)" stroke="var(--line)"/><text x="14" y="24" font-weight="700" fill="var(--green)">Query</text><text x="14" y="46" fill="var(--mute)">index → 관련 페이지 → 각주 청크</text><text x="14" y="66" fill="var(--mute)">"언제 기준" 값인지 함께 답함</text><text x="14" y="86" fill="var(--mute)">쓸 만한 답은 synthesis로</text></g>
  <g transform="translate(824,282)"><rect width="268" height="104" rx="10" fill="var(--card)" stroke="var(--line)"/><text x="14" y="24" font-weight="700" fill="var(--amber)">Lint</text><text x="14" y="46" fill="var(--mute)">인용이 청크에 실제로 있는지</text><text x="14" y="66" fill="var(--mute)">성격별 모양(기록·이력·record_key)</text><text x="14" y="86" fill="var(--mute)">링크 · 필수 섹션 · 대외비 유출</text></g>
 </g>
</svg>
</div>
<h3>정보의 성격별 저장과 화면 조립</h3>
<div class="card"><table id="natures"></table></div>

<h2 id="s2">2. 폴더 구성</h2>
<div class="grid two">
<div class="card"><pre class="tree" id="tree"></pre></div>
<div class="card">
 <h3 style="margin-top:0">각주 하나가 근거를 가리키는 방식</h3>
 <p>본문의 사실마다 <code>[^n]</code>을 달아요. 각주에는 청크 ID, 위치, 원문 인용이 들어가요.</p>
 <pre class="tree" style="white-space:pre-wrap">계약 금액은 24,000,000원(부가세 별도)이다[^1].

[^1]: `cert-perf-assoc-f#001` (p1) · "계약 금액 24,000,000원(부가세 별도)"</pre>
 <p class="mute">새 페이지에는 <code>@slug "인용"</code>만 적어요. 청크 ID는 <code>cite.py</code>가 채워요. <code>lint.py</code>는 인용이 그 청크에 정말 있는지 다시 확인해요. 페이지 끝 <b>참고 문서</b> 표(문서 · 원본 경로 · 근거 등급 · 쓴 청크)도 각주에서 자동으로 만들어요.</p>
 <h3>값 표기</h3>
 <p><span class="fact">{{fact:perf.assoc_f.amount}}</span> 토큰은 정합성 확인 앱의 기준 데이터를 가리켜요. 충돌이 열려 있으면 값을 하나로 쓰지 않고 ⚠ 표시와 conflict 페이지 링크를 달아요.</p>
</div>
</div>

<h2 id="s3">3. 페이지 유형</h2>
<div class="card"><table id="types"></table></div>

<h2 id="s4">4. 연결 그래프</h2>
<p class="mute">점 하나가 위키 페이지 하나예요. 선은 <code>[[링크]]</code>예요. 위에서 아래로 개요 → 분석·개념 → 엔티티(고정 · 누적 · 갱신) → 충돌 → 원본 문서 순서로 층을 나눴어요. 점에 마우스를 올리면 연결된 페이지와 이름이 보이고, 누르면 아래 5장에서 그 페이지가 열려요.</p>
<div class="legend" id="legend"></div>
<canvas id="graph"></canvas>

<h2 id="s5">5. 페이지 보기</h2>
<p class="mute">왼쪽에서 페이지를 고르세요. 각주의 청크 ID(<span class="cid" style="cursor:default">slug#001</span>)를 누르면 원문 청크가 열리고, 인용 부분이 강조돼요.</p>
<div class="browser">
 <div class="card" id="plist"><input id="q" placeholder="페이지 검색 (제목·경로)"><div id="plistInner"></div></div>
 <div class="card" id="view"></div>
</div>

<h2 id="s6">6. 충돌 기록 <span class="mute" id="confCount" style="font-size:15px;font-weight:400"></span></h2>
<p class="mute">위키는 값을 확정하지 않아요. 담당자가 정합성 확인 앱에서 결정하면, 그 결과를 알려 주세요. 그러면 CLAUDE.md 5.2(Resolve) 순서로 반영해요.</p>
<div class="card"><table id="conflicts"></table></div>

<h2 id="s7">7. 원본 문서와 청크</h2>
<div class="card"><table id="docs"></table></div>

<h2 id="s8">8. CLAUDE.md (위키 관리 규칙)</h2>
<div class="card">
 <p>Karpathy의 <a href="https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f">LLM Wiki</a> 아이디어 파일이 바탕이에요. 원본·위키·스키마 3층, index·log, ingest·query·lint 흐름을 가져왔어요. 페이지 유형별 frontmatter와 필수 섹션은 <a href="https://github.com/weij/llm-wiki">weij/llm-wiki</a>를 참고했어요. 로그 머리글 형식, 충돌 표시, 페이지 삭제 금지는 <a href="https://github.com/ScrapingArt/Karpathy-LLM-Wiki-Stack">Karpathy-LLM-Wiki-Stack</a>에서 가져왔어요. 이 위키는 여기에 청크 각주, 근거 등급, 사람 결정, <code>{{fact:ID}}</code> 규칙을 더했어요.</p>
 <details class="claude"><summary>CLAUDE.md 전문 보기</summary><pre id="claude"></pre></details>
</div>
</main>
<div class="card" id="chunk"></div>

<script>
const D=/*DATA*/;
const P=D.pages, CH=D.chunks, MF=Object.fromEntries(D.manifest.map(m=>[m.doc,m]));
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const TYPE={overview:['개요','var(--ink)'],source:['원본 문서','var(--gray)'],entity:['엔티티','var(--blue)'],concept:['개념·규칙','var(--green)'],conflict:['충돌 기록','var(--red)'],synthesis:['분석','var(--violet)'],special:['색인·기록','var(--amber)']};
const typeOf=k=>(P[k].fm.type)||'special';
const keys=Object.keys(P);
document.getElementById('built').textContent=new Date().toLocaleString('ko-KR');

/* stats */
const nFoot=keys.reduce((a,k)=>a+(P[k].md.match(/^\[\^[\w-]+\]: `/gm)||[]).length,0);
const conf=keys.filter(k=>typeOf(k)==='conflict');
const open=conf.filter(k=>P[k].fm.status!=='해결').length;
document.getElementById('stats').innerHTML=[
 [D.manifest.length,'원본 문서'],[D.nchunks,'청크'],[keys.length,'위키 페이지'],[nFoot,'각주(청크 근거)'],[open+' / '+conf.length,'열린 충돌 / 전체'],[Object.keys(CH).length,'근거로 쓰인 청크']
].map(([b,s])=>`<div class="card stat"><b>${b}</b><span>${s}</span></div>`).join('');
document.getElementById('svgChunks').textContent=`chunks.jsonl · ${D.nchunks}개`;

/* tree */
const cnt=t=>keys.filter(k=>k.startsWith(t)).length;
document.getElementById('tree').textContent=`ff/
├─ 교육생배포/              원본 ${D.manifest.length}개 (읽기만)
├─ _cache/                 추출 텍스트 (읽기만)
├─ verify-app/             정합성 확인 앱 · 기준 데이터
└─ llm-wiki/
   ├─ CLAUDE.md            관리 규칙(스키마)
   ├─ chunks/
   │  ├─ chunks.jsonl      청크 ${D.nchunks}개
   │  └─ manifest.json     문서 목록·근거 등급·공개 범위
   ├─ scripts/
   │  ├─ chunk.py          원문 → 청크
   │  ├─ cite.py           @slug "인용" → 청크 ID, 참고 문서 표
   │  ├─ lint.py           검사
   │  ├─ build_index.py    index.md 생성
   │  └─ build_html.py     이 HTML 생성
   └─ wiki/
      ├─ index.md · log.md · overview.md
      ├─ sources/          ${cnt('sources/')}
      ├─ entities/         ${cnt('entities/')}  고정 ${keys.filter(k=>P[k].fm.nature==='고정'&&k.startsWith('entities/')).length} · 누적 ${keys.filter(k=>P[k].fm.nature==='누적'&&k.startsWith('entities/')).length} · 갱신 ${keys.filter(k=>P[k].fm.nature==='갱신'&&k.startsWith('entities/')).length}
      ├─ concepts/         ${cnt('concepts/')}
      ├─ conflicts/        ${cnt('conflicts/')}
      └─ syntheses/        ${cnt('syntheses/')}`;

/* types */
const SEC={source:'문서 정보 · 요약 · 이 문서가 근거가 되는 페이지 · 주의 · 참고 문서',entity:'개요 · 핵심 값 · (고정) 시점별 기록 · (갱신) 이력 · 관련 페이지 · 참고 문서',concept:'정의 · 규칙 · 적용 예 · 관련 페이지 · 참고 문서',conflict:'질문 · 같은 대상 확인 · 후보 값 · 판단 근거 · 결정 · 영향 받는 페이지 · 참고 문서',synthesis:'질문 · 분석 · 결론 · 관련 페이지 · 참고 문서',overview:'자유 · 참고 문서'};
const ROLE={source:'원본 문서 1개 = 1쪽. 경로·형식·근거 등급·청크 범위',entity:'회사·사람·실적·인증·입찰·커리큘럼. 성격(고정·누적·갱신)마다 저장 모양이 다름',concept:'판단 규칙(근거 등급, 실적 인정, 문체, 평가, 단위, 대외비, 차별화)',conflict:'같은 대상·같은 시점인데 값이 다른 사실 1개 = 1쪽. 종류: 값 충돌 · 동일성 확인 · 갱신 확인',synthesis:'여러 쪽을 엮은 분석',overview:'위키 전체 요약'};
document.getElementById('types').innerHTML='<tr><th>유형</th><th class="num">쪽</th><th>역할</th><th>필수 섹션</th></tr>'+
 ['source','entity','concept','conflict','synthesis','overview'].map(t=>`<tr><td><span class="dot" style="background:${TYPE[t][1]}"></span>${TYPE[t][0]} <code>${t}</code></td><td class="num">${keys.filter(k=>typeOf(k)===t).length}</td><td>${ROLE[t]}</td><td class="mute">${SEC[t]}</td></tr>`).join('')+
 '<tr><td colspan="4" class="mute">공통 frontmatter: title · type · sources · facts · confidence · visibility · created · updated. entity에는 nature(+누적은 record_key), conflict에는 fact_id · status · grade · decider · kind · nature를 더함.</td></tr>';

/* natures */
const NATC={'고정':'var(--blue)','누적':'var(--green)','갱신':'var(--amber)'};
const natOf=k=>P[k].fm.nature||'';
const NROW={
 '고정':['회사에 값이 하나. 시점에 따라 바뀜','지금 값(기준 시점 괄호) + <b>시점별 기록</b> 표(추가만)','기준 시점이 다르면 기록 한 행. 같은 시점에 값이 다를 때만 충돌','지금 값 + 상태에 "시점별 기록 n건"'],
 '누적':['기록이 계속 쌓임. 옛 기록도 사실','기록 1건 = 1쪽, <code>record_key</code> = 발주처 / 사업명 / 기간','키가 다르면 새 기록(새 쪽). 키를 판정 못 하면 동일성 확인','기록마다 한 쪽. 회사 쪽에 "누적 기록에서 센 값"'],
 '갱신':['지금 값이 있고 바뀌면 옛 값은 이력','지금 값 + <b>이력</b> 표(추가만)','더 늦은 문서면 옛 값을 이력으로. 늦은 쪽을 모르면 갱신 확인','지금 값 + 상태에 "이전 값 n건"']};
document.getElementById('natures').innerHTML='<tr><th>성격</th><th class="num">쪽</th><th>뜻</th><th>저장 모양</th><th>값이 다를 때</th><th>화면 조립</th></tr>'+
 Object.keys(NROW).map(n=>{const ks=keys.filter(k=>typeOf(k)==='entity'&&natOf(k)===n),cs=keys.filter(k=>typeOf(k)==='conflict'&&natOf(k)===n);
  const nm=document.getElementById('nat'+n);if(nm)nm.textContent=ks.length+'쪽';
  return `<tr><td><span class="dot" style="background:${NATC[n]}"></span><b>${n}</b></td><td class="num">${ks.length}<div class="mute">충돌 ${cs.length}</div></td>${NROW[n].map(x=>`<td>${x}</td>`).join('')}</tr>`}).join('');
document.getElementById('svgDocs').textContent=`교육생배포/ ${D.manifest.length}개`;

/* markdown */
function inline(s){
 s=esc(s);
 s=s.replace(/`([^`]+)`/g,(m,c)=>/^[\w-]+#\d{3}$/.test(c)?`<span class="cid" data-c="${c}">${c}</span>`:`<code>${c}</code>`);
 s=s.replace(/\{\{fact:([\w.]+)\}\}/g,'<span class="fact">{{fact:$1}}</span>');
 s=s.replace(/\[\[([^\]|#]+)\]\]/g,(m,k)=>`<a class="wl${P[k.trim()]?'':' dead'}" data-k="${k.trim()}">${esc(P[k.trim()]?.fm.title||k)}</a>`);
 s=s.replace(/\[([^\]]+)\]\((https?:[^)]+)\)/g,'<a href="$2" target="_blank" rel="noopener">$1</a>');
 s=s.replace(/\*\*([^*]+)\*\*/g,'<b>$1</b>');
 s=s.replace(/\[\^([\w-]+)\](?!:)/g,'<sup><a data-f="$1">[$1]</a></sup>');
 return s;
}
function md(src){
 src=src.replace(/^---\n[\s\S]*?\n---\n/,'').replace(/<!--[\s\S]*?-->/g,'');
 const L=src.split('\n'), out=[], foot=[];
 let i=0;
 while(i<L.length){
  const l=L[i];
  const fm=l.match(/^\[\^([\w-]+)\]: (.*)$/); if(fm){foot.push(`<li id="fn-${fm[1]}"><b>[${fm[1]}]</b> ${inline(fm[2])}</li>`);i++;continue}
  if(/^\s*$/.test(l)){i++;continue}
  const h=l.match(/^(#{1,3}) (.*)/); if(h){out.push(`<h${h[1].length}>${inline(h[2])}</h${h[1].length}>`);i++;continue}
  if(l.startsWith('```')){const b=[];i++;while(i<L.length&&!L[i].startsWith('```'))b.push(L[i++]);i++;out.push(`<pre class="tree" style="white-space:pre-wrap">${esc(b.join('\n'))}</pre>`);continue}
  if(l.startsWith('|')){const rows=[];while(i<L.length&&L[i].startsWith('|'))rows.push(L[i++]);
   const cells=r=>r.replace(/^\||\|$/g,'').split(/(?<!\\)\|/).map(c=>c.trim());
   let t='<table><tr>'+cells(rows[0]).map(c=>`<th>${inline(c)}</th>`).join('')+'</tr>';
   rows.slice(2).forEach(r=>t+='<tr>'+cells(r).map(c=>`<td>${inline(c)}</td>`).join('')+'</tr>');out.push(t+'</table>');continue}
  if(/^\s*[-*] /.test(l)){const it=[];while(i<L.length&&/^\s*[-*] /.test(L[i]))it.push(L[i++].replace(/^\s*[-*] /,''));out.push('<ul>'+it.map(x=>`<li>${inline(x)}</li>`).join('')+'</ul>');continue}
  if(/^\d+\. /.test(l)){const it=[];while(i<L.length&&/^\d+\. /.test(L[i]))it.push(L[i++].replace(/^\d+\. /,''));out.push('<ol>'+it.map(x=>`<li>${inline(x)}</li>`).join('')+'</ol>');continue}
  const para=[];while(i<L.length&&L[i].trim()&&!/^(#|\||[-*] |\d+\. |\[\^|```)/.test(L[i]))para.push(L[i++]);
  out.push(`<p>${inline(para.join(' '))}</p>`);
 }
 if(foot.length)out.push(`<ol class="foot" style="list-style:none;padding-left:0">${foot.join('')}</ol>`);
 return out.join('\n');
}

/* page list + viewer */
const GROUPS=[['개요·색인',k=>['overview','special'].includes(typeOf(k))],['회사',k=>P[k].fm.entity_type==='company'],['사람',k=>P[k].fm.entity_type==='person'],['실적(사업)',k=>P[k].fm.entity_type==='project'],['인증·수상',k=>P[k].fm.entity_type==='cert'],['입찰·제안',k=>P[k].fm.entity_type==='bid'],['커리큘럼',k=>P[k].fm.entity_type==='curriculum'],['충돌 기록',k=>typeOf(k)==='conflict'],['개념·규칙',k=>typeOf(k)==='concept'],['분석',k=>typeOf(k)==='synthesis'],['원본 문서',k=>typeOf(k)==='source']];
let cur=null;
function list(){
 const q=document.getElementById('q').value.trim().toLowerCase();
 document.getElementById('plistInner').innerHTML=GROUPS.map(([g,f])=>{
  const ks=keys.filter(f).filter(k=>!q||k.toLowerCase().includes(q)||(P[k].fm.title||'').toLowerCase().includes(q));
  if(!ks.length)return'';
  return `<div class="grp">${g} (${ks.length})</div>`+ks.map(k=>`<button data-k="${k}" class="${k===cur?'on':''}">${typeOf(k)==='conflict'?'⚠ ':''}${esc(P[k].fm.title||k)}</button>`).join('');
 }).join('');
}
function openPage(k,scroll){
 if(!P[k])return; cur=k; list(); window._redrawGraph&&window._redrawGraph();
 const f=P[k].fm, t=typeOf(k);
 const tags=[`<span class="tag" style="color:${TYPE[t][1]};border-color:${TYPE[t][1]}">${TYPE[t][0]}</span>`,`<code>wiki/${k}.md</code>`];
 if(f.status)tags.push(`<span class="tag st-${f.status}">${f.status}</span>`);
 if(f.grade)tags.push(`<span class="tag">등급 ${f.grade}</span>`);
 if(f.confidence)tags.push(`<span class="tag">신뢰도 ${f.confidence}</span>`);
 if(f.nature)tags.push(`<span class="tag" style="color:${NATC[f.nature]};border-color:${NATC[f.nature]}">성격 ${f.nature}</span>`);
 if(f.record_key)tags.push(`<span class="tag">기록 키 ${esc(f.record_key)}</span>`);
 if(f.visibility)tags.push(`<span class="tag">${f.visibility}</span>`);
 const back=keys.filter(x=>P[x].links.includes(k));
 document.getElementById('view').innerHTML=`<div class="fm">${tags.join('')}</div>`+md(P[k].md)+
  `<p class="mute" style="margin-top:14px">이 페이지를 링크하는 페이지 ${back.length}개: ${back.slice(0,30).map(x=>`<a class="wl" data-k="${x}">${esc(P[x].fm.title||x)}</a>`).join(' · ')}</p>`;
 document.getElementById('view').scrollTop=0;
 if(scroll)document.getElementById('s5').scrollIntoView({behavior:'smooth'});
}
document.getElementById('q').addEventListener('input',list);
document.addEventListener('click',e=>{
 const k=e.target.closest('[data-k]'); if(k){e.preventDefault();openPage(k.dataset.k,!e.target.closest('#view,#plist'));return}
 const c=e.target.closest('[data-c]'); if(c){showChunk(c.dataset.c,c.closest('li')?.textContent||'');return}
 const fn=e.target.closest('[data-f]'); if(fn){document.getElementById('fn-'+fn.dataset.f)?.scrollIntoView({behavior:'smooth',block:'center'});return}
 if(e.target.closest('#chunk .x'))document.getElementById('chunk').style.display='none';
});
function showChunk(id,ctx){
 const c=CH[id], box=document.getElementById('chunk'); if(!c)return;
 const m=MF[c.doc]; const q=(ctx.match(/"(.+)"\s*$/)||[])[1]||'';
 let body=esc(c.text);
 if(q){const pat=[...q].filter(ch=>!/\s|\|/.test(ch)).map(ch=>esc(ch).replace(/[.*+?^${}()|[\]\\]/g,'\\$&')).join('[\\s|]*');try{body=body.replace(new RegExp(pat),x=>`<mark>${x}</mark>`)}catch(_){}}
 box.innerHTML=`<button class="x">닫기</button><b>${id}</b> <span class="mute">${c.loc}</span><div class="mute">${esc(m.path)} · 근거 등급 ${m.authority} · ${m.visibility}</div><pre>${body}</pre><a class="wl" data-k="sources/${c.doc}" style="font-size:13px">원본 문서 페이지 열기</a>`;
 box.style.display='block';
}

/* conflicts */
document.getElementById('confCount').textContent=`열림 ${open}건 · 해결 ${conf.length-open}건 (전체 ${conf.length}쪽)`;
document.getElementById('conflicts').innerHTML='<tr><th>항목</th><th>fact_id</th><th>등급</th><th>상태</th><th>결정권자</th><th class="num">후보</th></tr>'+
 conf.sort((a,b)=>(P[a].fm.status>P[b].fm.status?1:-1)).map(k=>{const f=P[k].fm;const n=(P[k].md.split('## 후보 값')[1]||'').split('## ')[0].split('\n').filter(l=>l.startsWith('|')).length-2;
 return `<tr><td><a class="wl" data-k="${k}" style="cursor:pointer;color:var(--blue)">${esc(f.title)}</a></td><td><code>${f.fact_id}</code></td><td>${f.grade}</td><td><span class="tag st-${f.status}">${f.status}${f.resolution?'('+f.resolution+')':''}</span></td><td>${f.decider}</td><td class="num">${n}</td></tr>`}).join('');

/* docs */
const usedBy=d=>keys.filter(k=>P[k].cites.some(c=>c.startsWith(d+'#'))).length;
document.getElementById('docs').innerHTML='<tr><th>원본 경로</th><th>묶음</th><th>형식</th><th class="num">근거 등급</th><th>공개 범위</th><th class="num">청크</th><th class="num">인용한 페이지</th></tr>'+
 D.manifest.map(m=>`<tr><td><a class="wl" data-k="sources/${m.doc}" style="cursor:pointer;color:var(--blue)">${esc(m.path.replace('교육생배포/',''))}</a></td><td>${m.group}</td><td>${m.format}</td><td class="num">${m.authority}</td><td>${m.visibility}</td><td class="num">${m.chunks}</td><td class="num">${usedBy(m.doc)}</td></tr>`).join('');
document.getElementById('claude').textContent=D.claude;

/* graph: 계층 그래프 (위 → 아래: 개요 → 분석·개념 → 엔티티 → 충돌 → 원본 문서) */
(function(){
 const cv=document.getElementById('graph'),ctx=cv.getContext('2d');
 const col=t=>getComputedStyle(document.documentElement).getPropertyValue(TYPE[t][1].slice(4,-1)).trim()||'#888';
 document.getElementById('legend').innerHTML=Object.keys(TYPE).map(t=>`<span><span class="dot" style="background:${TYPE[t][1]}"></span>${TYPE[t][0]} ${keys.filter(k=>typeOf(k)===t).length}</span>`).join('');
 const ROWS=[['개요·색인',['overview','special']],['분석·개념',['synthesis','concept']],['엔티티·고정',['entity'],'고정'],['엔티티·누적',['entity'],'누적'],['엔티티·갱신',['entity'],'갱신'],['충돌 기록',['conflict']],['원본 문서',['source']]];
 const rowOf=(t,k)=>ROWS.findIndex(r=>r[1].includes(t)&&(!r[2]||r[2]===(P[k].fm.nature||'갱신')));
 const N=keys.map(k=>({k,t:typeOf(k),deg:0,x:0,y:0,o:0})).map(n=>(n.r=rowOf(n.t,n.k),n));
 const idx=Object.fromEntries(N.map((n,i)=>[n.k,i]));
 const E=[],nb=N.map(()=>[]);
 keys.forEach(k=>P[k].links.forEach(t=>{if(idx[t]!==undefined&&k!=='index'&&t!=='index'&&k!==t){const i=idx[k],j=idx[t];E.push([i,j]);N[i].deg++;N[j].deg++;nb[i].push(j);nb[j].push(i)}}));
 const rows=ROWS.map((_,r)=>N.filter(n=>n.r===r).sort((a,b)=>a.t===b.t?(a.k<b.k?-1:1):(ROWS[r][1].indexOf(a.t)-ROWS[r][1].indexOf(b.t))));
 const setO=()=>rows.forEach(row=>row.forEach((n,i)=>n.o=(i+0.5)/row.length));setO();
 // 선이 덜 엇갈리게: 이웃(다른 층) 평균 위치로 정렬, 위·아래로 몇 번 반복
 for(let it=0;it<6;it++){const order=it%2?[...rows.keys()].reverse():[...rows.keys()];
  order.forEach(r=>{rows[r].forEach(n=>{const o=nb[idx[n.k]].map(j=>N[j]).filter(m=>m.r!==n.r);n.b=o.length?o.reduce((s,m)=>s+m.o,0)/o.length:n.o});
   if(r>1)rows[r].sort((a,b)=>a.b-b.b);setO()})}
 const R=n=>n.r===0?7:3.5+Math.min(6,Math.sqrt(n.deg)*1.1);
 let W,H;const L=96,PAD=24;
 function layout(){const gap=(H-PAD*2-30)/(ROWS.length-1);rows.forEach((row,r)=>row.forEach(n=>{n.x=L+(W-L-PAD)*n.o;n.y=PAD+10+r*gap}))}
 function size(){const r=cv.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*devicePixelRatio;cv.height=H*devicePixelRatio;ctx.setTransform(devicePixelRatio,0,0,devicePixelRatio,0,0);layout();draw()}
 let hover=null;
 const ink=()=>getComputedStyle(document.body).color;
 function edge(a,b){ctx.beginPath();ctx.moveTo(a.x,a.y);
  if(a.r===b.r){const h=Math.min(40,Math.abs(a.x-b.x)*0.25)+8;ctx.bezierCurveTo(a.x,a.y-h,b.x,b.y-h,b.x,b.y)}
  else{const m=(a.y+b.y)/2;ctx.bezierCurveTo(a.x,m,b.x,m,b.x,b.y)}ctx.stroke()}
 function draw(){
  if(!W)return;ctx.clearRect(0,0,W,H);
  ROWS.forEach((rw,r)=>{const y=rows[r][0]?rows[r][0].y:0;ctx.fillStyle='rgba(128,128,128,.07)';ctx.fillRect(L-14,y-16,W-L-PAD+28,32);
   ctx.fillStyle=ink();ctx.font='600 12px -apple-system,"Apple SD Gothic Neo",sans-serif';ctx.fillText(rw[0],8,y+4);
   ctx.font='11px -apple-system,sans-serif';ctx.globalAlpha=.55;ctx.fillText(rows[r].length+'쪽',8,y+18);ctx.globalAlpha=1});
  const hl=hover?new Set([hover.k,...nb[idx[hover.k]].map(j=>N[j].k)]):null;
  ctx.lineWidth=1;
  E.forEach(([i,j])=>{const a=N[i],b=N[j],on=hl&&(a===hover||b===hover);if(hl&&!on)return;ctx.strokeStyle=on?col(hover.t):'rgba(128,128,128,.13)';edge(a,b)});
  N.forEach(n=>{ctx.globalAlpha=hl&&!hl.has(n.k)?0.2:1;ctx.fillStyle=col(n.t);ctx.beginPath();ctx.arc(n.x,n.y,R(n),0,7);ctx.fill();
   if(n.k===cur){ctx.strokeStyle=col(n.t);ctx.lineWidth=2;ctx.beginPath();ctx.arc(n.x,n.y,R(n)+3,0,7);ctx.stroke();ctx.lineWidth=1}});
  ctx.globalAlpha=1;ctx.fillStyle=ink();ctx.font='11px -apple-system,"Apple SD Gothic Neo",sans-serif';
  const label=hover?[...hl].map(k=>N[idx[k]]):N.filter(n=>n.r<=1);
  label.forEach(n=>{const t=(P[n.k].fm.title||n.k).slice(0,hover?22:9);ctx.save();ctx.translate(n.x+3,n.y-R(n)-3);ctx.rotate(-0.5);ctx.fillText(t,0,0);ctx.restore()});
 }
 function pick(e){const r=cv.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;let best=null,bd=100;N.forEach(n=>{const d=(n.x-x)**2+(n.y-y)**2;if(d<bd){bd=d;best=n}});return best}
 cv.addEventListener('pointermove',e=>{const h=pick(e);if(h!==hover){hover=h;cv.style.cursor=h?'pointer':'default';draw()}});
 cv.addEventListener('click',e=>{const n=pick(e);if(n){openPage(n.k,true);draw()}});
 cv.addEventListener('pointerleave',()=>{hover=null;draw()});
 addEventListener('resize',size);window._redrawGraph=draw;size();
})();
list();openPage('overview');
</script>
</body>
</html>
"""

if __name__ == "__main__":
    main()
