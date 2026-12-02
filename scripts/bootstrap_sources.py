"""wiki/sources/<slug>.md 초기 생성(1회용). 이미 있는 파일은 덮어쓰지 않는다.

요약 문장마다 (문장, 원문 인용)을 두고 각주 `@slug "인용"` 으로 쓴다. 그다음 cite.py 가 청크 ID를 채운다.
"""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
WIKI = BASE / "wiki" / "sources"
TODAY = "2026-11-27"
GRADE = {1: "1 발주처·외부 발급", 2: "2 인증·증빙 원본", 3: "3 이력서·커리큘럼", 4: "4 내부 정리본",
         5: "5 지난 제안서", 6: "6 작성 참고", 9: "9 과제 안내·대외비"}

S = {}  # slug: dict(title, summary=[(문장, 인용)], related=[...], caution=[...], facts=[...])

S["problem-sheet"] = dict(title="문제지: 문제 03 러닝메이트랩", summary=[
    ("과제는 흩어진 회사 자료를 사업운영팀이 제안서 작성에 바로 쓸 수 있게 정리하는 것이다.", "제안서에 쓸 회사 자료가 흩어져 있고, 최신 내용으로 정리되지 않았습니다"),
    ("제안서는 사업운영팀 1~2명이 주로 쓴다.", "제안서는 사업운영팀의 1~2명이 주로"),
    ("경영지원팀장은 같은 사업의 금액·기간이 문서마다 다르다고 말한다.", "같은 사업의 금액·기간이 문서마다 다릅니다"),
    ("교육기획팀장은 커리큘럼의 최신판이 헷갈린다고 말한다.", "어느 판이 최신인지 헷갈립니다"),
], related=["overview", "syntheses/missing-evidence", "entities/curriculum/worker-ai-course"],
   caution=["과제 설명 문서다. 회사 사실의 근거로 쓰지 않는다."])

S["data-guide"] = dict(title="자료 설명서", summary=[
    ("예시 공고는 실제 공개 공고이고, 나머지 회사·인물·수치는 가상이다.", "예시 공고(01 폴더)는 실제 공개 공고입니다"),
    ("수정본은 서하늘 매니저가 AI 초안을 고쳐 제출한 본이다.", "같은 절을 서하늘 매니저가 고쳐 제출한 본"),
    ("자료는 과정 밖으로 가져가거나 공유하지 않는다.", "자료는 이 과정 밖으로 가져가거나 공유하지 않습니다"),
], related=["overview", "concepts/confidentiality", "sources/draft-revised"],
   caution=["폴더 구성 설명이다. 파일 이름과 형식이 제각각이라고 밝힌다."])

S["gov-guide"] = dict(title="정부사업 안내서: 서류와 흐름", summary=[
    ("정부사업은 조달 입찰(용역 계약)과 지원사업 공모(보조·출연) 두 갈래다.", "조달 입찰(용역 계약) 지원사업 공모(보조·출연)"),
    ("제안서의 실적·인력·숫자가 증빙과 다르면 감점이나 실격으로 이어진다.", "제안서에 적은 실적, 인력, 숫자가 증빙과 다르면 감점이나 실격으로 이어지고"),
    ("기술 점수가 흔히 배점의 85%에 못 미치면 협상 대상에서 빠진다.", "흔히 배점의 85%"),
], related=["concepts/evaluation-criteria", "concepts/performance-recognition", "overview"],
   caution=["일반 안내다. 실제 판단은 공고마다 공고문과 제안요청서를 기준으로 한다."])

S["bid-notice"] = dict(title="예시 공고: 입찰공고문(유의서 포함)", summary=[
    ("입찰명은 시민체감형 지역문제 탐사·AI 활용기획 리빙랩 프로젝트 운영이다.", "입찰명 : 시민체감형 지역문제 탐사·AI 활용기획 리빙랩 프로젝트 운영"),
    ("사업금액은 47,200,000원(부가세 포함)이다.", "사업금액 : 47,200,000원(부가세 포함)"),
    ("공동수급체(컨소시엄) 참여는 불허한다.", "공동수급체(컨소시움) 형태의 참여는 불허"),
    ("제안서 접수 마감은 2026-11-02 11:00이다.", "2026.11.02.(월) 11:00 까지"),
    ("신용평가등급 확인서를 참가자격·정량평가 증빙으로 낸다.", "신용평가등급 확인서 1부"),
    ("실적증명서는 입찰참가 기준일로부터 6개월 이내 발급분이 원칙이다.", "실적증명서는 입찰참가 기준일로부터 6개월 이내 발급된 서류를 제출하는 것을 원칙으로 한다"),
    ("기술평가 80%, 가격평가 20%로 합산한다.", "기술평가(80%)와 가격평가(20%)를 합산하여 반영한다"),
    ("기술평가 점수가 68점(80점 만점) 미만이면 협상 대상에서 제외한다.", "기술평가 점수가 68점(80점 만점) 미만인 경우 협상 대상에서 제외한다"),
], related=["entities/bids/dku-livinglab-2026", "concepts/evaluation-criteria", "concepts/performance-recognition", "entities/certs/credit-rating"],
   caution=["실제 공개 공고다. 접수 마감(2026-11-02)이 지났으므로 시연용이라고 밝힌다."])

S["rfp"] = dict(title="예시 공고: 제안요청서", summary=[
    ("주요 과업에 AI 활용 역량과 문제정의 역량의 사전·사후 진단이 들어 있다.", "AI 활용 역량과 문제정의 역량에 대한 사전·사후 진단"),
    ("총 30시간 이상 프로그램을 기획·운영한다.", "총 30시간 이상 프로그램 기획 및 운영"),
    ("참여 규모는 총 40명 이상이다.", "총 40명 이상"),
    ("사전·사후 역량진단은 동일 영역·동일 척도로 설계한다.", "사전·사후 역량진단은 동일 영역·동일 척도로 설계하고"),
    ("제안업체 일반에는 최근 3년 관련 사업실적을 제시한다.", "해당 사업과 관련이 있는 사업실적(최근 3년)을 제시"),
    ("영문·영문약어는 풀어서 함께 쓴다.", "영문 또는 영문약어의 경우 풀어서 함께 기술하여야 한다"),
    ("모호한 표현을 쓰지 말라고 정한다.", "“제공할 수 있다”, “가능하다”, “고려하고 있다”, “~할 예정이다” 등과 같은 모호한 표현은"),
    ("정량평가는 경영상태(신용평가등급) 10점이다.", "경영상태(신용평가등급)"),
], related=["entities/bids/dku-livinglab-2026", "concepts/writing-rules", "concepts/evaluation-criteria", "concepts/differentiators"],
   caution=["평가 배점과 제안서 목차의 기준 문서다. 해석이 애매하면 발주처 해석이 우선한다."])

S["submit-forms"] = dict(title="예시 공고: 제출서식", summary=[
    ("청렴계약 이행 서약서 서식이 들어 있다.", "청렴계약 이행 서약서"),
    ("개인정보 수집 및 활용 동의서 서식이 들어 있다.", "개인정보 수집 및 활용 동의서"),
    ("가격입찰서에는 견적서(산출내역서)를 붙인다.", "붙임서류 : 견적서(산출내역서) 1부."),
], related=["entities/bids/dku-livinglab-2026", "sources/bid-notice"],
   caution=["발주처 서식은 모양을 바꾸지 않고 값만 채운다."])

S["proposal-univ-c"] = dict(title="지난 제안서: 대학C 재학생 AI 역량강화 교육 용역", summary=[
    ("2026-10-16자 C대학교 재학생 AI 역량강화 교육 용역 위탁운영 제안서다.", "『재학생 AI 역량강화 교육 용역』"),
    ("1회 50분, 총 60회차를 2026-12-16까지 운영한다고 썼다.", "1회 50분 기준 총 60회차를 계약일부터 2026.12.16.까지 운영함"),
    ("임직원을 39명으로 적었다.", "러닝메이트랩의 임직원은 39명이며"),
    ("신용평가등급을 B0로 적었다.", "B0(신용평가등급 확인서 별첨)"),
    ("통신 대기업 B 실적 기간을 2023.11~2024.08로 적었다.", "통신 대기업 B 임직원 AI 실무 역량 과정 운영"),
    ("산업 협회 F 실적을 24,000,000원, 만족도 8.7/10으로 적었다.", "종사자 30명 대상 Python 데이터 분석 실습 교육(5일 40시간), 만족도 8.7/10"),
    ("강사 7명(정규 2명, 외부 5명)을 투입한다고 썼다.", "강사 7명(정규 2명, 외부 5명)"),
], related=["entities/bids/univ-c-2026-proposal", "conflicts/company-headcount", "conflicts/company-credit-rating", "conflicts/perf-telecom-b-period", "conflicts/perf-univ-h-hackathon-period"],
   caution=["이미 제출한 문서라 틀린 값이 퍼진 곳일 수 있다(근거 등급 5).", "그림이 빠져 있다. 발주처 이름은 가려져 있다."],
   facts=["company.headcount", "company.credit_rating", "perf.telecom_b.period"])

S["proposal-inst-d"] = dict(title="지난 제안서: 연구기관D 제조 분야 AI 전문인력 양성·기술 컨설팅", summary=[
    ("2026-10-19자 D연구원 제조 분야 AI 전문인력 양성 및 기술 컨설팅 용역 제안서다.", "『제조 분야 AI 전문인력 양성 및 기술 컨설팅 용역』"),
    ("성과기준은 전문인력 18명 이상 수료와 컨설팅 6개사다.", "성과기준인 전문인력 18명 이상 수료와 컨설팅 6개사를"),
    ("용역 책임자·PM은 연서진 책임연구원이다.", "연서진 책임연구원이 용역 책임자로서 과업을 총괄하고 PM을 겸함"),
    ("누적 수강생을 25,000명으로 적었다.", "누적 수강생은 25,000명임"),
    ("총종업원수를 42명으로 적었다.", "42명"),
    ("전년도 매출액을 31억 원(2025년)으로 적었다.", "31억 원(2025년)"),
    ("연혁에 H대학교 SW 해커톤 운영을 2024.10으로 적었다.", "2024. 10."),
    ("AI 교육 경진대회 수상을 최우수상(2위)으로 적었다.", "AI 교육 경진대회 최우수상(2위)"),
], related=["entities/bids/inst-d-2026-proposal", "conflicts/company-students-total", "conflicts/company-revenue-2025", "conflicts/perf-univ-h-hackathon-period", "entities/people/yeon-seojin"],
   caution=["이미 제출한 문서다(근거 등급 5). 파일명의 '_최종_수정2'는 여러 번 고친 판이라는 뜻이다."],
   facts=["company.students_total", "company.headcount"])

S["investment-terms"] = dict(title="투자계약 주요조건 요약 (대외비)", summary=[
    ("경영진 내부 검토용 대외비 문서다.", "대외비 · 경영진 내부 검토용"),
    ("외부 공유를 금한다고 적혀 있다.", "외부 공유를 금합니다"),
], related=["concepts/confidentiality", "overview"],
   caution=["**제안서 근거로 쓰지 않는다.** 투자 조건 값은 다른 위키 페이지로 옮기지 않는다.", "공유 폴더 '기타'에 섞여 있던 문서다."])

S["perf-list-v3"] = dict(title="수행실적 정리 v3 (엑셀)", summary=[
    ("기업·공공·대학 3개 시트로 나뉘고 시트마다 열 구성과 단위가 다르다.", "금액(천원)"),
    ("산업 협회 F 건이 기업 시트(24,000,000)와 공공 시트(26,400,000)에 함께 있다.", "공공 시트에도 있음?"),
    ("공공 시트의 산업 협회 F 계약금액은 26,400,000원이다.", "회원사 재직자 데이터 활용 교육 위탁 | 2025-11 | 2025-11 | 26400000"),
    ("공공기관 E 계약금액이 185000으로 적혀 있다.", "185000"),
    ("통신 대기업 B 기간을 2023-11 ~ 2024-08로 적었다.", "2023-11 ~ 2024-08"),
    ("실적증명서가 있다고 표시한 건은 통신 대기업 B다.", "실적증명 있음"),
], related=["entities/projects/other-performance", "conflicts/perf-assoc-f-amount", "conflicts/perf-public-e-amount", "conflicts/perf-telecom-b-period", "concepts/units-and-formats"],
   caution=["경영지원팀 내부 정리본이다(근거 등급 4). 증빙이 있는 건은 통신 대기업 B와 산업 협회 F 2건뿐이다.", "2025-07 선정된 공공기관 신규 직원 AI 활용 교육 건이 없다."],
   facts=["perf.assoc_f.amount", "perf.public_e.amount", "perf.telecom_b.period"])

S["cert-perf-assoc-f"] = dict(title="실적증명서: 산업 협회 F", summary=[
    ("용역명은 회원사 재직자 데이터 활용 교육 위탁이다.", "용역명 회원사 재직자 데이터 활용 교육 위탁"),
    ("수행 기간은 2025-11-03 ~ 2025-11-07이다.", "수행 기간 2025-11-03 ~ 2025-11-07"),
    ("교육은 5일 40시간, 수강 인원은 30명이다.", "수강 인원 30명"),
    ("계약 금액은 24,000,000원(부가세 별도)이다.", "계약 금액 24,000,000원(부가세 별도)"),
], related=["entities/projects/assoc-f-data-training", "conflicts/perf-assoc-f-amount", "conflicts/perf-certificate-issue-date"],
   caution=["발급일이 적혀 있지 않다. 예시 공고는 6개월 이내 발급분을 요구한다."], facts=["perf.assoc_f.amount", "perf.certificate.issue_date"])

S["cert-perf-telecom-b"] = dict(title="실적증명서: 통신 대기업 B", summary=[
    ("용역명은 임직원 AI 실무 역량 과정이다.", "용역명 임직원 AI 실무 역량 과정"),
    ("수행 기간은 2022-11-01 ~ 2023-08-31이다.", "수행 기간 2022-11-01 ~ 2023-08-31"),
    ("수료 인원은 210명이다.", "수료 인원 210명"),
    ("계약 금액은 65,000,000원(부가세 별도)이다.", "계약 금액 65,000,000원(부가세 별도)"),
], related=["entities/projects/telecom-b-ai-course", "conflicts/perf-telecom-b-period", "conflicts/perf-certificate-issue-date"],
   caution=["발급일이 적혀 있지 않다.", "엑셀·제안서의 기간(2023-11 ~ 2024-08)과 1년 차이 난다."], facts=["perf.telecom_b.period", "perf.certificate.issue_date"])

S["insurance-2512"] = dict(title="4대보험 가입자 요약 (2025-12)", summary=[
    ("2025-12 기준 정규직(4대보험 가입)은 38명이다.", "정규직(4대보험 가입) | 38"),
    ("인턴 2명은 단기로 별도 관리한다.", "단기, 별도 관리"),
    ("파트타임은 2명이다.", "파트타임 | 2"),
], related=["entities/company/learningmate-lab", "conflicts/company-headcount"],
   caution=["'임직원'을 정규직만으로 볼지, 인턴·파트타임까지 볼지에 따라 38명 또는 42명이 된다."], facts=["company.headcount"])

S["cv-byeon-seungho"] = dict(title="이력서: 변승호 (투입 후보)", summary=[
    ("러닝메이트랩 교육운영팀 선임이다.", "러닝메이트랩 교육운영팀 선임"),
    ("투입 가능 과정은 데이터 리터러시, 엑셀 자동화다.", "투입 가능 과정 데이터 리터러시, 엑셀 자동화"),
], related=["entities/people/byeon-seungho"], caution=["지난 제안서 2건 어디에도 투입되지 않았다."])

S["cv-yeon-seojin"] = dict(title="이력서: 연서진", summary=[
    ("교육연구소 책임연구원이다.", "러닝메이트랩 교육연구소 책임연구원"),
    ("G대학교 교육학 석사다.", "G대학교 교육학 석사"),
    ("(재)다온교육연구원 연구원(2014~2019)을 거쳐 2020년부터 러닝메이트랩에 있다.", "(재)다온교육연구원 연구원(2014~2019), 러닝메이트랩(2020~)"),
], related=["entities/people/yeon-seojin"], caution=[])

S["cv-gil-taeo"] = dict(title="이력서: 길태오 (2025)", summary=[
    ("교육사업본부장, 이사다.", "러닝메이트랩 교육사업본부장, 이사"),
    ("H대학교 통계학 학사다.", "H대학교 통계학 학사"),
    ("외부 강의는 연 10회 이내라는 메모가 있다.", "외부 강의는 연 10회 이내"),
], related=["entities/people/gil-taeo"], caution=["외부 강의 횟수 제한은 강사 배정 때 확인한다."])

S["cv-seok-dawon"] = dict(title="이력서: 석다원", summary=[
    ("이사(플랫폼사업부)다.", "러닝메이트랩 이사(플랫폼사업부)"),
    ("K대학교 정보통계학 석사다.", "K대학교 정보통계학 석사"),
], related=["entities/people/seok-dawon"], caution=[])

S["cv-jung-dasol"] = dict(title="이력서: 정다솔", summary=[
    ("외부 강사다.", "소속 | 외부 강사"),
    ("경력 기술에는 경영공학 석사라고 적혀 있다.", "경영공학 석사 학위를 받은 뒤"),
    ("표에는 산업공학 석사라고 적혀 있다.", "○○대학교 산업공학 석사"),
    ("강의 경력을 5년으로 적었다.", "공공기관·기업 생성형 AI 활용 강의 5년"),
], related=["entities/people/jung-dasol", "conflicts/person-jung-dasol-degree", "conflicts/person-jung-dasol-lecture-years"],
   caution=["같은 문서 안에서 학위가 다르다.", "프리랜서 강사 2016~ 인데 강의 경력은 5년으로 적혀 있다."], facts=["person.jung_dasol.degree", "person.jung_dasol.lecture_years"])

S["cv-ha-yerin"] = dict(title="이력서: 하예린 (개인정보 포함)", summary=[
    ("외부 강사다.", "외부 강사"),
    ("U대학교 교육공학 석사다.", "U대학교 교육공학 석사"),
    ("휴대전화와 자택 주소가 들어 있다(청크에서는 가림).", "[휴대전화 가림]"),
], related=["entities/people/ha-yerin", "concepts/confidentiality"],
   caution=["원본에 휴대전화·자택 주소가 있다. 외부 제출 전에 가린다."])

S["cv-tak-jian"] = dict(title="강사 프로필: 탁지안", summary=[
    ("외부 강사다.", "외부 강사"),
    ("R대학교 정보교육 석사다.", "R대학교 정보교육 석사"),
    ("가람중학교 정보 교사(2008~2016), 한울교원연수원 위촉 강사(2017~) 경력이 있다.", "가람중학교 정보 교사(2008~2016), 한울교원연수원 위촉 강사(2017~)"),
], related=["entities/people/tak-jian"], caution=["이력서가 아니라 강사 프로필 양식이다."])

S["cv-pyo-haram"] = dict(title="이력서: 표하람", summary=[
    ("교육운영팀 책임매니저다.", "러닝메이트랩 교육운영팀 책임매니저"),
    ("교육 운영 총괄과 보조강사를 맡는다.", "교육 운영 총괄, 보조강사"),
], related=["entities/people/pyo-haram"], caution=[])

S["cert-iso9001"] = dict(title="인증서: ISO 9001:2015", summary=[
    ("인증 범위는 교육 프로그램 기획·운영이다.", "인증 범위: 교육 프로그램 기획·운영"),
    ("최초 인증일은 2023-05-15이다.", "최초 인증일: 2023년 5월 15일"),
    ("유효기간은 2026-05-14까지다.", "유효기간: 2026년 5월 14일까지"),
], related=["entities/certs/iso9001", "conflicts/cert-iso9001-validity"],
   caution=["오늘(2026-11-27) 기준 유효기간이 지났다. 갱신 인증서가 폴더에 없다."], facts=["cert.iso9001.validity"])

S["cert-rnd-lab"] = dict(title="인정서: 기업부설연구소", summary=[
    ("연구소명은 러닝메이트랩 교육연구소다.", "연구소명: 러닝메이트랩 교육연구소"),
    ("인정일은 2022-08-17이다.", "인정일: 2022년 8월 17일"),
], related=["entities/certs/rnd-lab", "conflicts/company-rnd-lab-recognized-on"], caution=["회사소개서 연혁(2021.08)과 다르다."], facts=["company.rnd_lab.recognized_on"])

S["cert-venture"] = dict(title="벤처기업확인서", summary=[
    ("유효기간은 2025-09-22 ~ 2028-09-21이다.", "유효기간: 2025년 9월 22일 ~ 2028년 9월 21일"),
], related=["entities/certs/venture"], caution=[])

S["award-ai-contest-2024"] = dict(title="상장: 2024 AI 교육 경진대회", summary=[
    ("등급은 최우수상(2위)이다.", "최우수상(2위)"),
    ("수여일은 2024-10-18이다.", "2024년 10월 18일"),
], related=["entities/certs/ai-contest-2024-award", "conflicts/company-award-ai-contest-2024"], caution=["회사소개서는 '대상'으로 적었다."], facts=["company.award.ai_contest_2024"])

S["curriculum-hwpx-2511"] = dict(title="커리큘럼 (교육기획팀 전달, hwpx)", summary=[
    ("재직자 AI 실무 과정 커리큘럼이다.", "재직자 AI 실무 과정 커리큘럼"),
    ("4회차에 AI 에이전트 실습이 들어 있다.", "AI 에이전트 실습"),
    ("교육기획팀 문가람이 2025-11에 개정했다고 적혀 있다.", "교육기획팀 문가람, 2025-11 개정"),
], related=["entities/curriculum/worker-ai-course", "conflicts/curriculum-worker-ai-version"],
   caution=["6회차 18시간판. 개정 날짜가 적힌 유일한 판이다."], facts=["curriculum.worker_ai.version"])

S["curriculum-final"] = dict(title="커리큘럼_최종 (xlsx)", summary=[
    ("데이터 분석 회차는 4시간이다.", "3 | 데이터 분석 | 엑셀·Python으로 업무 데이터 분석 | 4"),
    ("프로젝트 회차는 2시간이다.", "5 | 프로젝트 | 부서 과제 해결 발표 | 2"),
], related=["entities/curriculum/worker-ai-course", "conflicts/curriculum-worker-ai-version"],
   caution=["5회차 16시간판. 날짜 표기가 없다."], facts=["curriculum.worker_ai.version"])

S["curriculum-final-rev"] = dict(title="커리큘럼_최종_수정 (xlsx)", summary=[
    ("데이터 분석 회차는 3시간이다.", "3 | 데이터 분석 | 엑셀·Python으로 업무 데이터 분석 | 3"),
    ("프로젝트 회차는 3시간이다.", "5 | 프로젝트 | 부서 과제 해결 발표 | 3"),
], related=["entities/curriculum/worker-ai-course", "conflicts/curriculum-worker-ai-version"],
   caution=["5회차 16시간판. 날짜 표기가 없다. 파일명이 '최종_수정'이라도 최신이라는 보장은 없다."], facts=["curriculum.worker_ai.version"])

S["company-profile-2025"] = dict(title="회사소개서 2025 (2026년 1월 판)", summary=[
    ("파일명은 2025지만 표지는 2026년 1월 판이다.", "2026년 1월 판"),
    ("대표는 권도윤, 설립은 2018년 4월이다.", "대표 권도윤"),
    ("임직원을 42명(2025년 11월)으로 적었다.", "임직원 42명(2025년 11월)"),
    ("누적 수강생을 21,000명(2025년 12월)으로 적었다.", "누적 수강생 21,000명 2025년 12월"),
    ("역량진단 고객사는 90여 개사, 누적 역량진단은 11,000건 이상이다.", "누적 역량진단 11,000건 이상"),
    ("연혁에 기업부설연구소 인정을 2021.08로 적었다.", "2021.08 기업부설연구소 인정"),
    ("연혁에 AI 교육 경진대회 대상 수상(2024.10)을 적었다.", "2024.10 AI 교육 경진대회 대상 수상"),
], related=["entities/company/learningmate-lab", "conflicts/company-award-ai-contest-2024", "conflicts/company-rnd-lab-recognized-on", "conflicts/company-students-total", "concepts/differentiators"],
   caution=["내부 홍보 문서다(근거 등급 4). 상장·인정서 원본과 다른 값이 2건 있다."],
   facts=["company.headcount", "company.students_total", "company.award.ai_contest_2024", "company.rnd_lab.recognized_on"])

S["result-01-selected"] = dict(title="결과 통보 01: 공공기관 신규 직원 AI 활용 교육 용역 (선정)", summary=[
    ("2025-07-11 우선협상대상자 선정 통보다.", "보낸 날짜: 2025-07-11"),
    ("사업명은 공공기관 신규 직원 AI 활용 교육 용역이다.", "공공기관 신규 직원 AI 활용 교육 용역 우선협상대상자 선정"),
], related=["entities/bids/public-new-staff-2025", "conflicts/bid-public-new-staff-2025-contract", "syntheses/bid-results-analysis"],
   caution=["계약 체결·수행 여부를 보여 주는 자료가 없다. 수행실적 엑셀에도 없다."], facts=["bid.public_new_staff_2025.contract"])

S["result-02-elearning"] = dict(title="결과 통보 02: 이러닝 플랫폼 고도화 (탈락)", summary=[
    ("2025-09-02 통보다.", "보낸 날짜: 2025-09-02"),
    ("기술 평가 71.5점으로 협상 적격 기준 85점에 못 미쳤다.", "기술 평가 점수 71.5점으로 협상 적격 기준(85점)에 미달하였습니다"),
], related=["entities/bids/elearning-platform-2025", "sources/review-elearning", "syntheses/bid-results-analysis"], caution=[])

S["result-03-univ"] = dict(title="결과 통보 03: 2025 재학생 AI 역량강화 교육 용역 1차년도 (탈락)", summary=[
    ("2025-10-20 회신이다.", "보낸 날짜: 2025-10-20"),
    ("3개 참가 업체 가운데 2위였다.", "귀사는 3개 참가 업체 가운데 2위였습니다"),
], related=["entities/bids/univ-ai-2025", "sources/review-univ", "syntheses/bid-results-analysis"], caution=[])

S["result-04-voucher"] = dict(title="결과 통보 04: AI 바우처 공급기업 (탈락)", summary=[
    ("2025-12-05 통보다.", "보낸 날짜: 2025-12-05"),
    ("공급기업 선정에서 제외되었다.", "귀사는 이번 공급기업 선정에서 제외되었습니다"),
], related=["entities/bids/voucher-supplier-2025", "sources/review-voucher", "syntheses/bid-results-analysis"], caution=[])

S["review-univ"] = dict(title="평가 의견: 대학 교육 용역", summary=[
    ("수행 실적의 대상·인원·성과가 구체적이지 않다는 의견이다.", "유사 실적은 있으나 대상·인원·성과가 구체적이지 않음"),
    ("커리큘럼이 학과 특성을 반영하지 못했다는 의견이다.", "커리큘럼이 학과 특성을 반영하지 못함"),
    ("차별성이 드러나지 않았다는 의견이다.", "타 업체와 구별되는 강점이 드러나지 않음"),
], related=["entities/bids/univ-ai-2025", "syntheses/bid-results-analysis", "concepts/differentiators"], caution=[])

S["review-voucher"] = dict(title="평가 의견: AI 바우처 공급기업", summary=[
    ("도입 사례가 부족하다는 의견이다.", "도입 사례가 부족함"),
    ("유사 솔루션과 비교한 강점이 불분명하다는 의견이다.", "유사 솔루션과 비교한 강점이 불분명함"),
    ("수요기업 맞춤 방안이 일반적이라는 의견이다.", "수요기업 맞춤 방안이 일반적임"),
], related=["entities/bids/voucher-supplier-2025", "syntheses/bid-results-analysis"], caution=[])

S["review-elearning"] = dict(title="평가 의견: 이러닝 플랫폼 고도화", summary=[
    ("71.5점 / 100점을 받았다.", "71.5점 / 100점"),
    ("유사 SW 사업 실적의 규모와 역할이 구체적이지 않다는 의견이다.", "유사 SW 사업 실적의 규모와 역할이 구체적으로 제시되지 않음"),
    ("요구사항 대응표가 보안 요구 3건을 누락했다.", "요구사항 대응표가 일부 요구사항을 누락함(보안 요구 3건)"),
], related=["entities/bids/elearning-platform-2025", "syntheses/bid-results-analysis"], caution=[])

S["draft-ai"] = dict(title="작성 참고: 사업 이해 AI 초안", summary=[
    ("누적 수강생 5만 명 이상이라고 적었다.", "누적 수강생 5만 명 이상"),
    ("3차년도 후속 사업으로 확장된다고 적었다(근거 없음).", "3차년도 후속 사업으로 자연스럽게 확장되어"),
    ("'표 2' 캡션이 표가 아니라 문장에 붙어 있다.", "표 2. 본 사업은 학생 중심의 맞춤형 교육을 통해"),
], related=["sources/draft-revised", "concepts/writing-rules", "conflicts/company-students-total"],
   caution=["근거 없는 수치와 과장 표현이 있는 초안이다. 값의 근거로 쓰지 않는다."], facts=["company.students_total"])

S["draft-revised"] = dict(title="작성 참고: 사업 이해 수정본", summary=[
    ("과업지시서의 운영 규모(60회차, 1회 50분, 반별 25명 내외)를 옮겨 적었다.", "60회차, 1회 50분, 반별 25명 내외임"),
    ("누적 수강생을 기준일과 함께 21,000명으로 고쳤다.", "누적 수강생은 21,000명(2025년 12월 기준)임"),
], related=["sources/draft-ai", "concepts/writing-rules", "conflicts/company-students-total"],
   caution=["서하늘 매니저가 고쳐 제출한 본이다. 고친 방식이 문체 규칙의 예시가 된다."], facts=["company.students_total"])


def main():
    manifest = {m["doc"]: m for m in json.load(open(BASE / "chunks" / "manifest.json", encoding="utf-8"))}
    assert set(S) == set(manifest), set(manifest) ^ set(S)
    WIKI.mkdir(parents=True, exist_ok=True)
    for slug, d in S.items():
        out = WIKI / f"{slug}.md"
        if out.exists():
            continue
        m = manifest[slug]
        vis = m["visibility"]
        body = []
        foot = []
        for i, (sent, quote) in enumerate(d["summary"], 1):
            body.append(f"- {sent}[^{i}]")
            foot.append(f'[^{i}]: @{slug} "{quote}"')
        rel = "\n".join(f"- [[{r}]]" for r in d["related"])
        caut = "\n".join(f"- {c}" for c in d["caution"]) or "- 없음"
        txt = f"""---
title: {d['title']}
type: source
sources: [{slug}]
facts: [{', '.join(d.get('facts', []))}]
confidence: high
visibility: {vis}
created: {TODAY}
updated: {TODAY}
---

# {d['title']}

## 문서 정보

| 항목 | 값 |
|---|---|
| slug | `{slug}` |
| 원본 경로 | `{m['path']}` |
| 형식 | {m['format']} |
| 묶음 | {m['group']} |
| 근거 등급 | {GRADE[m['authority']]} |
| 공개 범위 | {vis} |
| 청크 | `{slug}#001` ~ `{slug}#{m['chunks']:03d}` ({m['chunks']}개, {m['chars']:,}자) |

## 요약

{chr(10).join(body)}

## 이 문서가 근거가 되는 페이지

{rel}

## 주의

{caut}

## 참고 문서

| 문서 | 원본 경로 | 근거 등급 | 쓴 청크 |
|---|---|---|---|
| {d['title']} | `{m['path']}` | {m['authority']} | 각주 참조 |

{chr(10).join(foot)}
"""
        out.write_text(txt, encoding="utf-8")
    print("sources", len(S))


if __name__ == "__main__":
    main()
