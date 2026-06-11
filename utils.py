from openai import OpenAI
import streamlit as st

GLOBAL_CSS = """
<style>
.hero {
    background: linear-gradient(135deg, #1E1B4B 0%, #534AB7 100%);
    border-radius: 16px; padding: 2rem 1.75rem;
    color: white; margin-bottom: 1.5rem;
}
.hero h1 { font-size: 26px; font-weight: 700; color: white !important; margin-bottom: 6px; }
.hero p  { font-size: 14px; color: rgba(255,255,255,0.85); line-height: 1.7; margin: 0; }
.nc-card { background:#FFFFFF; border:1px solid #E8E8E4; border-radius:14px; padding:1.25rem 1.5rem; margin-bottom:1rem; }
.nc-purple { background:#EEEDFE; border:1px solid #C4C0F5; border-radius:14px; padding:1.25rem 1.5rem; margin-bottom:1rem; }
.nc-teal   { background:#E1F5EE; border:1px solid #9FE1CB; border-radius:14px; padding:1.25rem 1.5rem; margin-bottom:1rem; }
.nc-amber  { background:#FAEEDA; border:1px solid #FAC775; border-radius:14px; padding:1.25rem 1.5rem; margin-bottom:1rem; }
.badge { display:inline-block; padding:3px 12px; border-radius:20px; font-size:12px; font-weight:700; }
.b-purple { background:#EEEDFE; color:#3C3489; }
.b-teal   { background:#E1F5EE; color:#085041; }
.b-amber  { background:#FAEEDA; color:#633806; }
.b-coral  { background:#FAECE7; color:#993C1D; }
.b-green  { background:#EAF3DE; color:#3B6D11; }
.sec-hd { font-size:11px; font-weight:700; letter-spacing:.1em; text-transform:uppercase; color:#888; margin:1.2rem 0 .5rem; }
.bar-bg   { background:#E8E8E4; border-radius:20px; height:10px; overflow:hidden; margin:4px 0; }
.bar-fill { height:10px; border-radius:20px; }
.stButton > button { border-radius:10px !important; font-weight:600 !important; }
</style>
"""

SIDEBAR_CSS = """
<style>
[data-testid="stSidebar"] { background: #1E1B4B !important; }
[data-testid="stSidebar"] * { color: #C4C0F5 !important; }
[data-testid="stSidebarNav"] a { color: #C4C0F5 !important; }
[data-testid="stSidebarNav"] a:hover { background: rgba(255,255,255,0.1) !important; }
[data-testid="stSidebarNav"] a[aria-current="page"] { background: #534AB7 !important; color: white !important; }
</style>
"""

@st.cache_resource
def get_client():
    key = st.secrets.get("OPENAI_API_KEY", "")
    if not key:
        return None
    return OpenAI(api_key=key)

def stream_ai(prompt, system="당신은 친절하고 전문적인 교육 전문가입니다.", max_tokens=2000):
    client = get_client()
    if not client:
        st.error("API 키가 설정되지 않았습니다. Streamlit Secrets에서 OPENAI_API_KEY를 설정해 주세요.")
        return ""
    try:
        resp = client.chat.completions.create(
            model="gpt-4o-mini", max_tokens=max_tokens, stream=True,
            messages=[{"role":"system","content":system},{"role":"user","content":prompt}]
        )
        return st.write_stream(resp)
    except Exception as e:
        st.error(f"AI 오류: {e}")
        return ""

CURRICULUM = {
    "초등학교": {
        "1~2학년군": ["국어","수학","바른 생활","슬기로운 생활","즐거운 생활"],
        "3~4학년군": ["국어","수학","사회","과학","영어","체육","음악","미술","도덕"],
        "5~6학년군": ["국어","수학","사회","과학","영어","체육","음악","미술","도덕","실과"],
    },
    "중학교": {
        "1학년": ["국어","수학","사회","역사","도덕","과학","영어","체육","음악","미술","정보","기술·가정"],
        "2학년": ["국어","수학","사회","역사","도덕","과학","영어","체육","음악","미술","정보","기술·가정"],
        "3학년": ["국어","수학","사회","역사","도덕","과학","영어","체육","음악","미술","정보","기술·가정"],
    },
    "고등학교": {
        "공통 과목(1학년)": ["공통국어1","공통국어2","공통수학1","공통수학2","통합사회1","통합사회2","통합과학1","통합과학2","한국사1","한국사2","체육1","체육2","음악","미술","영어1","영어2","정보","기술·가정"],
        "일반 선택(2~3학년)": ["화법과 언어","독서와 작문","문학","대수","미적분I","확률과 통계","현대사회와 윤리","사회와 문화","세계시민과 지리","한국지리탐구","물리학","화학","생명과학","지구과학","체육과 건강","음악 연주와 창작","미술 창작","영어I","영어II","인공지능 기초","데이터 과학"],
        "진로 선택(2~3학년)": ["주제 탐구 독서","문학과 영상","심화 수학I","심화 수학II","윤리 문제 탐구","역사로 탐구하는 현대 세계","역학과 에너지","세포와 물질대사","지구시스템과학","스포츠 생활I","스포츠 생활II","음악과 미디어","미술과 매체","심화 영어","영어 발표와 토론","소프트웨어와 생활"],
    }
}

COMPETENCIES = {
    "국어":     ["비판적·창의적 사고","디지털·미디어 역량","의사소통 역량","공동체·대인 관계 역량","문화 향유 역량","자기 성찰·계발 역량"],
    "수학":     ["수학적 문제 해결","수학적 추론","수학적 의사소통","수학적 연결","수학적 정보 처리"],
    "사회":     ["창의적 사고력","비판적 사고력","문제 해결력 및 의사결정력","의사소통 및 협업 능력","정보 활용 능력"],
    "과학":     ["과학적 사고력","과학적 탐구 능력","과학적 문제 해결력","과학적 의사소통 능력","과학적 참여와 평생 학습 능력"],
    "영어":     ["영어 의사소통 역량","자기 관리 역량","공동체 역량","지식정보처리 역량"],
    "역사":     ["역사 사실 이해","역사 자료 분석과 해석","역사 정보 활용 및 의사소통","역사적 판단력과 문제 해결 능력","정체성과 상호 존중"],
    "도덕":     ["자기 존중 및 관리 능력","도덕적 사고 능력","도덕적 대화 및 갈등 해결 능력","도덕적 정서 능력","도덕적 공동체 의식"],
    "체육":     ["건강 관리 역량","신체 수련 역량","경기 수행 역량","신체 표현 역량"],
    "음악":     ["음악적 감성 역량","음악적 창의·융합 사고 역량","음악적 소통 역량","문화적 공동체 역량","음악정보처리 역량"],
    "미술":     ["미적 감수성","시각적 소통 능력","창의·융합 능력","미술 문화 이해 능력","자기 주도적 미술 학습 능력"],
    "정보":     ["컴퓨팅 사고력","디지털 문화 소양","인공지능 소양"],
    "기술·가정": ["실천적 문제 해결 능력","생활 자립 능력","기술적 문제 해결 능력","기술 시스템 설계 능력","기술 활용 능력"],
}

SCALE_MID  = {"상":"성취기준 내용을 완전히 이해하고 다양한 상황에 적용할 수 있다.","중":"성취기준 내용을 대부분 이해하고 전형적인 상황에 적용할 수 있다.","하":"성취기준 내용을 부분적으로 이해하고 도움을 받아 적용할 수 있다."}
SCALE_HIGH = {"A (매우 우수)":"지식·이해, 과정·기능, 가치·태도를 매우 충실히 달성하였다.","B (우수)":"충실히 달성하였다.","C (보통)":"대체로 달성하였다.","D (노력 필요)":"일부 달성하였다.","E (많은 노력 필요)":"달성이 미흡하다."}

POLICIES = [
    {"id":"p1","icon":"📘","title":"2022 개정 교육과정","sub":"2024년부터 순차 적용","badge":"b-purple","color":"#534AB7",
     "summary":"역량 중심, 깊이 있는 학습, 포용적 교육을 핵심으로 하는 국가 교육과정입니다.",
     "points":["핵심 아이디어 중심으로 내용 재구조화","학습목표: 지식·이해 / 과정·기능 / 가치·태도 3차원","디지털 소양, 생태전환교육 강화","학습량 적정화 (깊이↑ 양↓)"],
     "teacher":"수업 목표를 3차원(지식·이해/과정·기능/가치·태도)으로 서술해야 합니다. 단순 암기보다 탐구·적용·태도 형성에 초점을 맞춰야 해요."},
    {"id":"p2","icon":"🎓","title":"고교학점제","sub":"2025년 전면 시행","badge":"b-coral","color":"#993C1D",
     "summary":"학생이 진로·적성에 따라 과목을 선택하고 이수 기준을 충족하면 학점을 취득해 졸업하는 제도입니다.",
     "points":["3년간 192학점 이수 필요","선택 과목: 성취평가제(A~E) 적용","공통 과목: 석차등급 유지","최소 성취수준 보장지도 의무화"],
     "teacher":"고등학교 교사라면 성취평가제(A~E)에 맞는 루브릭 작성이 필수입니다. 최소 성취수준 미달 학생을 위한 보충 지도 계획도 준비해야 해요."},
    {"id":"p3","icon":"🌱","title":"자유학기제","sub":"2025년 전국 중학교 전면 전환","badge":"b-teal","color":"#085041",
     "summary":"중학교 1학년 1학기 동안 지필 시험 없이 진로 탐색, 체험 활동 중심으로 운영하는 제도입니다.",
     "points":["중1 1학기 운영 (자유학년제→자유학기제로 2025년 전환)","지필 평가 없음 — 수행평가로 대체","주제선택·진로탐색 활동 포함","참여형·체험형 수업 설계 필요"],
     "teacher":"강의식보다 프로젝트, 토의·토론, 체험 활동 중심으로 수업을 설계해야 합니다."},
    {"id":"p4","icon":"📊","title":"과정 중심 평가","sub":"전 학교급 적용","badge":"b-amber","color":"#633806",
     "summary":"결과(점수)보다 학습 과정을 평가하고, 즉각적인 피드백으로 학생 성장을 돕는 평가 방식입니다.",
     "points":["수행 과정 관찰·기록이 핵심","자기평가·동료평가 포함","피드백이 평가만큼 중요","수업과 평가의 일체화"],
     "teacher":"수업 중 관찰 체크리스트, 자기평가지, 동료평가를 준비하고 즉각 피드백을 줄 수 있는 수업을 설계해야 해요."},
    {"id":"p5","icon":"💻","title":"디지털 교육 강화","sub":"AI·디지털 소양 필수화","badge":"b-green","color":"#3B6D11",
     "summary":"2022 개정 교육과정은 모든 교과에서 디지털 소양을 기르도록 명시합니다.",
     "points":["정보 교과: 초·중 필수 확대","AI 기초, 데이터 과학 고등 과목 신설","모든 교과에서 디지털 도구 활용 권장","학생 디지털 윤리 교육 포함"],
     "teacher":"교과와 관계없이 디지털 도구를 수업에 통합하는 역량이 요구됩니다."},
]

EDUTECH = [
    ("Padlet","협업 보드·의견 수집"),("Mentimeter","실시간 퀴즈·투표"),
    ("생성형 AI(ChatGPT/Claude)","글쓰기·아이디어 보조"),("Canva","시각자료·발표 제작"),
    ("GeoGebra","수학·과학 시각화"),("Kahoot","게임형 퀴즈"),
    ("구글 클래스룸","과제·피드백 관리"),("Jamboard","디지털 화이트보드"),
    ("Nearpod","인터랙티브 수업"),("Quizlet","어휘·개념 학습"),
]

MODELS = ["직접 교수 모형","탐구 학습 모형","협동 학습 모형","프로젝트 기반 학습(PBL)","거꾸로 수업(플립러닝)","토의·토론 수업","문제 해결 학습"]

DIAG_QS = [
    {"id":"q1","comp":"설계","q":"수업지도안을 작성해 본 경험이 있나요?",
     "opts":["한 번도 없다","1~2번 작성해 봤다","3번 이상, 어느 정도 익숙하다","자신 있게 작성할 수 있다"],"scores":[0,1,2,3]},
    {"id":"q2","comp":"설계","q":"성취기준을 보고 학습목표(3차원)를 작성할 수 있나요?",
     "opts":["성취기준이 뭔지 모른다","성취기준은 알지만 목표 서술이 어렵다","어느 정도 작성할 수 있다","3차원 목표로 명확히 작성할 수 있다"],"scores":[0,1,2,3]},
    {"id":"q3","comp":"발문","q":"수업 중 발문을 미리 계획해 본 적 있나요?",
     "opts":["발문 계획을 해본 적 없다","즉흥적으로 질문하는 편이다","핵심 발문 1~2개는 미리 준비한다","도입·전개·정리별로 단계적으로 계획한다"],"scores":[0,1,2,3]},
    {"id":"q4","comp":"판서","q":"판서 계획을 수업 전에 설계해 본 적 있나요?",
     "opts":["판서 계획을 해본 적 없다","즉흥적으로 판서한다","중요 내용은 미리 구성해둔다","판서 레이아웃과 흐름까지 상세히 계획한다"],"scores":[0,1,2,3]},
    {"id":"q5","comp":"흐름","q":"도입-전개-정리 시간 배분을 자신 있게 할 수 있나요?",
     "opts":["시간 배분 개념이 없다","대략 3등분 정도로 생각한다","단계별 활동에 맞게 배분할 수 있다","학생 반응까지 고려해 유연하게 배분한다"],"scores":[0,1,2,3]},
]

COMP_COLOR = {"설계":"#534AB7","발문":"#085041","판서":"#993C1D","흐름":"#633806"}
MAX_SCORES = {"설계":6,"발문":3,"판서":3,"흐름":3}
