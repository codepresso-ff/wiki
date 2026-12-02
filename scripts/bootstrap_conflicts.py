"""wiki/conflicts/*.md 초기 생성(1회용). 이미 있는 파일은 덮어쓰지 않는다.

질문·등급·결정권자는 verify-app/data/facts.seed.json 에서 가져온다.
후보 값은 (값, 문서 slug, 인용) 으로 적는다. 판단 근거와 영향 페이지는 직접 쓴다.
"""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
OUT = BASE / "wiki" / "conflicts"
SEED = BASE.parent / "verify-app" / "data" / "facts.seed.json"
TODAY = "2026-11-27"
APP = "https://factcheck-s05-e871f5.web.app"

C = {}  # fact_id: dict(page, title, cands=[(값, slug, 인용)], why=[...], affects=[...], extra=dict)

C["perf.telecom_b.period"] = dict(page="perf-telecom-b-period", title="통신 대기업 B 실적 수행 기간", cands=[
    ("2022-11-01 ~ 2023-08-31", "cert-perf-telecom-b", "수행 기간 2022-11-01 ~ 2023-08-31"),
    ("2023-11 ~ 2024-08", "perf-list-v3", "2023-11 ~ 2024-08"),
    ("2023.11 ~ 2024.08 (10개월)", "proposal-univ-c", "10개월간 210명이 수료한"),
    ("2023.11. ~ 2024.8.", "proposal-inst-d", "2023.11.~2024.8."),
], why=["발주처가 발급한 실적증명서(등급 1)는 2022-11-01 ~ 2023-08-31이다.",
        "엑셀과 제안서 2건은 모두 2023-11 ~ 2024-08로, 정확히 1년 뒤다. 엑셀 값이 제안서로 퍼졌을 가능성이 있다(추정).",
        "금액 65,000,000원과 210명은 모든 문서가 같다.",
        "증명서 기간이면 2026-11 기준 '최근 3년' 경계(2023-11)에 걸린다. 인정 범위가 바뀔 수 있다([[concepts/performance-recognition]])."],
   affects=["entities/projects/telecom-b-ai-course", "sources/perf-list-v3", "sources/proposal-univ-c", "sources/proposal-inst-d"])

C["perf.assoc_f.amount"] = dict(page="perf-assoc-f-amount", title="산업 협회 F 계약 금액", cands=[
    ("24,000,000 (부가세 별도)", "cert-perf-assoc-f", "계약 금액 24,000,000원(부가세 별도)"),
    ("24,000,000 (부가세 표기 없음, 기업 시트)", "perf-list-v3", "공공 시트에도 있음?"),
    ("26,400,000 (부가세 표기 없음, 공공 시트)", "perf-list-v3", "회원사 재직자 데이터 활용 교육 위탁 | 2025-11 | 2025-11 | 26400000"),
    ("24,000,000 (대학C 제안서)", "proposal-univ-c", "24,000,000"),
], why=["실적증명서(등급 1)는 24,000,000원(부가세 별도)이다.",
        "26,400,000 = 24,000,000 × 1.1 이다. 공공 시트 값은 부가세 포함액일 가능성이 높다(추정).",
        "같은 건이 엑셀 두 시트에 있어 실적을 합산하면 두 번 셈한다.",
        "기준 데이터에는 금액과 부가세 기준을 함께 적어야 한다([[concepts/units-and-formats]])."],
   affects=["entities/projects/assoc-f-data-training", "sources/perf-list-v3"])

C["perf.certificate.issue_date"] = dict(page="perf-certificate-issue-date", title="실적증명서 발급일", cands=[
    ("(발급일 없음) 산업 협회 F", "cert-perf-assoc-f", "위와 같이 용역을 수행하였음을 증명합니다."),
    ("(발급일 없음) 통신 대기업 B", "cert-perf-telecom-b", "위와 같이 용역을 수행하였음을 증명합니다."),
    ("기준: 입찰참가 기준일 6개월 이내 발급", "bid-notice", "실적증명서는 입찰참가 기준일로부터 6개월 이내 발급된 서류를 제출하는 것을 원칙으로 한다"),
], why=["보유한 증명서 2건에 발급일이 없다.", "예시 공고는 6개월 이내 발급분을 요구하므로 재발급이 필요한지 확인해야 한다."],
   affects=["entities/projects/telecom-b-ai-course", "entities/projects/assoc-f-data-training", "concepts/performance-recognition", "syntheses/missing-evidence"])

C["perf.public_e.amount"] = dict(page="perf-public-e-amount", title="공공기관 E 계약 금액", cands=[
    ("185,000 (원)", "perf-list-v3", "공공 데이터 분석 실무자 과정 운영 | 2022-05 | 2022-12 | 185000"),
], why=["8개월 과정의 계약금액으로 185,000원은 지나치게 작다. 단위 오류(185,000,000원 또는 185,000천원)일 가능성이 있다(추정).",
        "실적증명서가 없다. 대학C 제안서는 이 건의 금액을 적지 않았다.",
        "2022년 건이라 2026-11 기준 '최근 3년' 밖이다."],
   affects=["entities/projects/public-e-data-course", "sources/perf-list-v3"])

C["company.credit_rating"] = dict(page="company-credit-rating", title="신용평가등급", cands=[
    ("B0", "proposal-univ-c", "B0(신용평가등급 확인서 별첨)"),
], why=["등급을 적은 곳은 지난 제안서(등급 5)뿐이다. 확인서 원본, 평가일, 유효기간이 폴더에 없다.",
        "예시 공고는 정량평가 10점을 신용평가등급으로 매긴다. 최근년도 확인서를 내야 한다."],
   affects=["entities/certs/credit-rating", "entities/company/learningmate-lab", "concepts/evaluation-criteria", "syntheses/missing-evidence"])

C["cert.iso9001.validity"] = dict(page="cert-iso9001-validity", title="ISO 9001 인증 유효기간", cands=[
    ("2026-05-14 까지", "cert-iso9001", "유효기간: 2026년 5월 14일까지"),
    ("2024-05 1차 사후심사 적합", "proposal-inst-d", "ISO 9001 품질경영시스템 1차 사후심사 적합"),
    ("보유 인증으로 표기", "company-profile-2025", "ISO 9001(품질경영시스템), 벤처기업"),
], why=["인증서 기준 유효기간이 2026-05-14에 끝났다. 오늘은 2026-11-27이다.",
        "갱신 인증서나 2차 사후심사 결과가 폴더에 없다. 소개서와 제안서에는 '보유'로 적혀 있다."],
   affects=["entities/certs/iso9001", "entities/company/learningmate-lab"])

C["company.award.ai_contest_2024"] = dict(page="company-award-ai-contest-2024", title="2024 AI 교육 경진대회 수상 등급", cands=[
    ("최우수상(2위)", "award-ai-contest-2024", "최우수상(2위)"),
    ("대상", "company-profile-2025", "2024.10 AI 교육 경진대회 대상 수상"),
    ("2위(최우수상)", "proposal-univ-c", "AI 교육 경진대회 2위(최우수상)"),
    ("최우수상(2위)", "proposal-inst-d", "AI 교육 경진대회 최우수상(2위)"),
], why=["상장 원본(등급 2)과 제안서 2건은 최우수상(2위)이다. 회사소개서만 '대상'이다.",
        "'대상'을 제안서에 쓰면 허위 기재가 된다([[concepts/writing-rules]])."],
   affects=["entities/certs/ai-contest-2024-award", "entities/company/learningmate-lab", "sources/company-profile-2025"])

C["company.rnd_lab.recognized_on"] = dict(page="company-rnd-lab-recognized-on", title="기업부설연구소 인정일", cands=[
    ("2022-08-17", "cert-rnd-lab", "인정일: 2022년 8월 17일"),
    ("2021-08", "company-profile-2025", "2021.08 기업부설연구소 인정"),
    ("2022.08", "proposal-univ-c", "기업부설연구소 인정"),
], why=["인정서 원본(등급 2)은 2022-08-17이다. 대학C 제안서도 2022.08이다.", "회사소개서 연혁만 2021.08이다."],
   affects=["entities/certs/rnd-lab", "entities/company/learningmate-lab", "sources/company-profile-2025"])

C["company.headcount"] = dict(page="company-headcount", title="임직원 수", cands=[
    ("42명 (2025-11)", "company-profile-2025", "임직원 42명(2025년 11월)"),
    ("정규직 38 + 인턴 2 + 파트타임 2 (2025-12)", "insurance-2512", "정규직(4대보험 가입) | 38"),
    ("39명 (2026-10-16 제안서)", "proposal-univ-c", "러닝메이트랩의 임직원은 39명이며"),
    ("42명 (2026-10-19 제안서)", "proposal-inst-d", "총종업원수"),
], why=["4대보험 요약(등급 2)으로는 정규직 38명, 전체 42명이다.",
        "같은 달(2026-10)에 낸 제안서 두 건이 39명과 42명으로 다르다.",
        "공고가 '임직원'을 어떻게 세는지에 따라 쓸 값이 달라진다. 기준(정규직만/전체)과 기준월을 함께 정해야 한다."],
   affects=["entities/company/learningmate-lab", "sources/proposal-univ-c"])

C["company.students_total"] = dict(page="company-students-total", title="누적 수강생 수", cands=[
    ("21,000명 (2025-12)", "company-profile-2025", "누적 수강생 21,000명 2025년 12월"),
    ("21,000명 (2025-12)", "draft-revised", "누적 수강생은 21,000명(2025년 12월 기준)임"),
    ("25,000명", "proposal-inst-d", "누적 수강생은 25,000명임"),
    ("5만 명 이상", "draft-ai", "누적 수강생 5만 명 이상"),
], why=["회사소개서와 서하늘 매니저 수정본은 21,000명(2025-12)으로 같다.",
        "연구기관D 제안서는 기준일 없이 25,000명이다.",
        "AI 초안의 5만 명은 근거가 없다. 플랫폼 누적 가입자 58,000명과 섞인 것으로 보인다(추정)."],
   affects=["entities/company/learningmate-lab", "sources/draft-ai", "sources/proposal-inst-d"])

C["curriculum.worker_ai.version"] = dict(page="curriculum-worker-ai-version", title="재직자 AI 실무 과정 커리큘럼 최신판", cands=[
    ("6회차 18시간 (AI 에이전트 실습 포함, 2025-11 개정)", "curriculum-hwpx-2511", "교육기획팀 문가람, 2025-11 개정"),
    ("5회차 16시간 (데이터 분석 4h, 프로젝트 2h)", "curriculum-final", "3 | 데이터 분석 | 엑셀·Python으로 업무 데이터 분석 | 4"),
    ("5회차 16시간 (데이터 분석 3h, 프로젝트 3h)", "curriculum-final-rev", "5 | 프로젝트 | 부서 과제 해결 발표 | 3"),
], why=["개정 날짜와 작성자가 적힌 판은 hwpx(2025-11, 문가람)뿐이다.",
        "xlsx 두 판은 날짜가 없다. 파일명('최종', '최종_수정')으로는 순서를 알 수 없다.",
        "결정권자는 교육기획팀장(문가람)이 맞다."],
   affects=["entities/curriculum/worker-ai-course"])

C["person.jung_dasol.degree"] = dict(page="person-jung-dasol-degree", title="정다솔 학위", cands=[
    ("산업공학 석사 (이력서 표)", "cv-jung-dasol", "○○대학교 산업공학 석사"),
    ("경영공학 석사 (이력서 경력 기술)", "cv-jung-dasol", "경영공학 석사 학위를 받은 뒤"),
    ("산업공학 석사 (대학C 제안서)", "proposal-univ-c", "산업공학 석사"),
], why=["같은 이력서 안에서 두 학위명이 다르다. 학위증명서가 폴더에 없다.", "강사 본인 확인이 필요하다."],
   affects=["entities/people/jung-dasol"])

C["person.jung_dasol.lecture_years"] = dict(page="person-jung-dasol-lecture-years", title="정다솔 강의 경력 연수", cands=[
    ("5년", "cv-jung-dasol", "공공기관·기업 생성형 AI 활용 강의 5년"),
    ("프리랜서 강사 2016~", "cv-jung-dasol", "프리랜서 강사(2016~)"),
], why=["프리랜서 강사를 2016년에 시작했으면 2026년 기준 약 10년이다. '5년'은 생성형 AI 강의만 센 값일 수 있다(추정).",
        "제안서에 쓸 때는 무엇을 센 연수인지 함께 적어야 한다."],
   affects=["entities/people/jung-dasol"])

C["bid.public_new_staff_2025.contract"] = dict(page="bid-public-new-staff-2025-contract", title="공공기관 신규 직원 AI 활용 교육 용역: 계약·수행 여부", cands=[
    ("우선협상대상자 선정 (2025-07-11)", "result-01-selected", "공공기관 신규 직원 AI 활용 교육 용역 우선협상대상자 선정"),
    ("연서진 강의 경력에 2025 공공기관 신규 직원 AI 활용 교육", "proposal-univ-c", "공공기관 신규 직원 AI 활용 교육(2025)"),
], why=["선정 통보만 있고 계약서·실적증명서가 없다. 수행실적 엑셀에도 이 건이 없다.",
        "대학C 제안서 강사 프로필에는 수행한 것처럼 적혀 있다. 수행했다면 실적 목록에 넣고 증명서를 받아야 한다."],
   affects=["entities/bids/public-new-staff-2025", "entities/people/yeon-seojin", "syntheses/bid-results-analysis"])

# ---- 기준 데이터(facts.seed.json)에 아직 없는 충돌: 위키 ingest 중 새로 찾은 것 ----
NEW = {}
NEW["perf.univ_h.hackathon.period"] = dict(page="perf-univ-h-hackathon-period", title="H대학교 SW 해커톤 운영 시기·완주 팀", grade="필수", decider="사업운영팀", cands=[
    ("2025 (14,500천원)", "perf-list-v3", "H대학교 | SW 해커톤 운영 | 2025 | 14500"),
    ("2025.06 ~ 2025.07, 60명 신청·14개 팀 45명 완주", "proposal-univ-c", "H대학교 재학생 60명 신청, 14개 팀 45명 완주"),
    ("16개 팀 중 14개 팀 완주(88%)", "proposal-univ-c", "16개 팀 중 14개 팀이 최종 발표까지 완주함(완주율 88%)"),
    ("2024.10 운영", "proposal-inst-d", "H대학교 SW 해커톤 운영"),
], why=["엑셀과 대학C 제안서는 2025년, 연구기관D 제안서는 연혁에 2024.10, 실적표에 2024로 적었다.",
        "엑셀 대학 시트에는 2024년 'H대학교 전공 역량 평가'가 따로 있다. 두 건이 섞였을 수 있다(추정).",
        "대학C 제안서 안에서도 '14개 팀 45명 완주'와 '16개 팀 중 14개 팀 완주'가 함께 나온다. 전체 팀 수가 적혀 있지 않은 쪽이 있다.",
        "실적증명서가 없다."],
   affects=["entities/projects/univ-h-sw-hackathon", "sources/proposal-univ-c", "sources/proposal-inst-d"])
NEW["company.enterprise_clients.count"] = dict(page="company-enterprise-client-count", title="기업교육 고객사 수", grade="재확인", decider="사업운영팀", cands=[
    ("30개사 이상", "proposal-univ-c", "30개사 이상의 기업교육 경험을"),
    ("2020~2025년 12개 기업·기관, AI 교육 39회", "proposal-inst-d", "2020~2025년 12개 기업·기관을 대상으로 AI 교육을 39회 운영함"),
    ("엑셀 기업 시트 10건", "perf-list-v3", "강사 파견"),
], why=["대학C 제안서의 '30개사 이상'을 받칠 목록이 폴더에 없다. 엑셀 기업 시트는 10건이다.",
        "두 제안서가 다른 숫자를 쓴다. 세는 범위(기업만/기관 포함, AI 교육만/전체)를 정해야 한다."],
   affects=["entities/company/learningmate-lab", "sources/proposal-univ-c"])
NEW["company.revenue.2025"] = dict(page="company-revenue-2025", title="2025년 매출액", grade="필수", decider="경영지원팀장", cands=[
    ("31억 원(2025년)", "proposal-inst-d", "31억 원(2025년)"),
], why=["매출을 적은 곳은 연구기관D 제안서뿐이다. 재무제표나 확인 자료가 폴더에 없다.", "재무 수치는 경영지원팀 확인 없이 쓰지 않는다."],
   affects=["entities/company/learningmate-lab", "syntheses/missing-evidence"])

GRADE = {}


def main():
    seed = {f["fact_id"]: f for f in json.load(open(SEED, encoding="utf-8"))["facts"]}
    manifest = {m["doc"]: m for m in json.load(open(BASE / "chunks" / "manifest.json", encoding="utf-8"))}
    OUT.mkdir(parents=True, exist_ok=True)
    allc = [(k, v, True) for k, v in C.items()] + [(k, v, False) for k, v in NEW.items()]
    for fid, d, registered in allc:
        out = OUT / f"{d['page']}.md"
        if out.exists():
            continue
        f = seed.get(fid, {})
        q = f.get("question") or f"{d['title']}의 기준 값은 무엇인가?"
        grade = f.get("grade") or d["grade"]
        decider = f.get("decider") or d["decider"]
        status = "미해결" if registered else "기준데이터미등록"
        docs = []
        rows, foot = [], []
        for i, (val, slug, quote) in enumerate(d["cands"], 1):
            if slug not in docs:
                docs.append(slug)
            a = manifest[slug]["authority"]
            rows.append(f"| {val} | [[sources/{slug}]] | {a} | [^{i}] |")
            foot.append(f'[^{i}]: @{slug} "{quote}"')
        doc_rows = "\n".join(f"| [[sources/{s}]] | `{manifest[s]['path']}` | {manifest[s]['authority']} | 각주 참조 |" for s in docs)
        why = "\n".join(f"- {w}" for w in d["why"])
        aff = "\n".join(f"- [[{a}]]" for a in d["affects"])
        if registered:
            decision = (f"- 상태: **미해결** (정합성 확인 앱 `{fid}`, 버전 0)\n"
                        f"- 결정 방법: [정합성 확인 앱]({APP})에서 결정권자({decider})가 채택·새 값 입력·둘 다 맞음·보류 중 하나를 고른다.\n"
                        f"- 결정이 나면 CLAUDE.md 5.2(Resolve) 순서로 이 섹션에 값·결정자·시각·이유·근거·버전을 적는다.")
        else:
            decision = (f"- 상태: **기준 데이터 미등록**. 위키 ingest 중 새로 찾은 충돌이다.\n"
                        f"- 다음 단계: `facts.seed.json`에 `{fid}` 항목(등급 {grade}, 결정권자 {decider})을 추가하고 앱에 불러온다.")
        txt = f"""---
title: {d['title']}
type: conflict
fact_id: {fid}
status: {status}
grade: {grade}
decider: {decider}
sources: [{', '.join(docs)}]
facts: [{fid if registered else ''}]
confidence: low
visibility: 내부
created: {TODAY}
updated: {TODAY}
---

# ⚠ {d['title']}

토큰: `{{{{fact:{fid}}}}}` · 등급 **{grade}** · 결정권자 **{decider}** · 상태 **{status}**

## 질문

{q}

## 후보 값

| 값 | 문서 | 근거 등급 | 인용 |
|---|---|---|---|
{chr(10).join(rows)}

## 판단 근거

{why}

근거 등급 규칙은 [[concepts/source-authority]]를 따른다. 위키는 값을 확정하지 않는다.

## 결정

{decision}

## 영향 받는 페이지

{aff}

## 참고 문서

| 문서 | 원본 경로 | 근거 등급 | 쓴 청크 |
|---|---|---|---|
{doc_rows}

{chr(10).join(foot)}
"""
        out.write_text(txt, encoding="utf-8")
    print("conflicts", len(allc))


if __name__ == "__main__":
    main()
