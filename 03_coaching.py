import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import (GLOBAL_CSS, CURRICULUM, SCALE_MID, SCALE_HIGH,
                   EDUTECH, MODELS, DIAG_QS, COMP_COLOR, MAX_SCORES, stream_ai)

st.set_page_config(page_title="수업 코칭", page_icon="🧭", layout="wide")
st.markdown(GLOBAL_CSS, unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🧭 수업나침반")
    st.markdown("2022 개정 교육과정 기반  \n예비교사 수업 설계 코치")

DEFAULTS = {
    "stage": "intro",
    "diag_ans": {},
    "scores": {},
    "order": [],
    "coach_idx": 0,
    "done_comps": [],
    "parts": {},
    "info": {},
}
for k, v in DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v

st.markdown("""
<div class="hero" style="background:linear-gradient(135deg,#1E1B4B 0%,#7C3AED 100%);">
  <h1>🧭 수업 코칭</h1>
  <p>AI가 답을 주는 게 아닙니다. 여러분이 <strong>스스로 생각하고 만들어가는 과정</strong>을 함께합니다.</p>
</div>
""", unsafe_allow_html=True)

# 진행 단계 표시
STAGES = [("intro","1. 수업 정보"), ("diagnosis","2. 역량 진단"), ("coaching","3. 맞춤 코칭"), ("build","4. 지도안 완성")]
cur = next((i for i,(k,_) in enumerate(STAGES) if k == st.session_state.stage), 0)
step_html = "<div style='display:flex;gap:6px;margin-bottom:1.5rem;flex-wrap:wrap;'>"
for i, (_, name) in enumerate(STAGES):
    if i == cur:
        step_html += f"<div style='background:#EEEDFE;border:1px solid #7F77DD;border-radius:20px;padding:6px 16px;font-size:13px;font-weight:700;color:#3C3489;'>{name}</div>"
    else:
        step_html += f"<div style='background:white;border:1px solid #E8E8E4;border-radius:20px;padding:6px 16px;font-size:13px;color:#888;'>{name}</div>"
step_html += "</div>"
st.markdown(step_html, unsafe_allow_html=True)

# ══════════════════════════════════════════════
# INTRO
# ══════════════════════════════════════════════
if st.session_state.stage == "intro":
    st.markdown("""
    <div class="nc-purple">
      <p style="font-size:15px;font-weight:700;color:#3C3489;margin:0 0 6px;">수업나침반 코칭을 시작합니다</p>
      <p style="font-size:13px;color:#534AB7;line-height:1.7;margin:0;">
        어떤 수업을 설계하고 싶은지 알려주세요.<br>
        간단한 진단을 통해 <strong>여러분에게 맞는 코칭 순서</strong>를 자동으로 정해드립니다.
      </p>
    </div>""", unsafe_allow_html=True)

    r1, r2, r3, r4 = st.columns(4)
    with r1: lv  = st.selectbox("학교급", list(CURRICULUM.keys()), key="il")
    with r2: gr  = st.selectbox("학년", list(CURRICULUM[lv].keys()), key="ig")
    with r3: sj  = st.selectbox("교과목", CURRICULUM[lv][gr], key="isubj")
    with r4: dur = st.selectbox("수업 시간", ["45분","50분","80분(블록)"], key="idur")

    tc1, tc2 = st.columns([2,1])
    with tc1: topic = st.text_input("수업 주제 / 단원명 *", placeholder="예: 일차방정식의 풀이, 광합성과 세포 호흡")
    with tc2: model = st.selectbox("수업 모형", MODELS, key="imodel")
    ctx = st.text_input("학급 특성 (선택)", placeholder="예: 기초학력 부족 학생 포함")

    st.markdown("**활용할 에듀테크 도구 (선택)**")
    tc = st.columns(5)
    sel_tools = []
    for i, (tn, td) in enumerate(EDUTECH):
        with tc[i % 5]:
            if st.checkbox(tn, key=f"tool{i}", help=td):
                sel_tools.append(tn)

    st.markdown("")
    _, bcol = st.columns([3,1])
    with bcol:
        if st.button("다음 — 역량 진단 →", use_container_width=True, type="primary"):
            if not topic.strip():
                st.error("수업 주제를 입력해 주세요!")
            else:
                st.session_state.info = {
                    "lv":lv, "gr":gr, "sj":sj, "dur":dur,
                    "topic":topic, "model":model, "ctx":ctx, "tools":sel_tools
                }
                st.session_state.stage = "diagnosis"
                st.rerun()

# ══════════════════════════════════════════════
# DIAGNOSIS
# ══════════════════════════════════════════════
elif st.session_state.stage == "diagnosis":
    info = st.session_state.info
    st.markdown(f"""
    <div class="nc-card" style="border-left:4px solid #534AB7;">
      <p style="font-size:12px;color:#888;margin:0;">설계 중인 수업</p>
      <p style="font-size:15px;font-weight:700;color:#1A1A18;margin:4px 0 0;">{info['lv']} {info['gr']} {info['sj']} — {info['topic']}</p>
    </div>""", unsafe_allow_html=True)

    st.markdown("""
    <div class="nc-purple">
      <p style="font-size:15px;font-weight:700;color:#3C3489;margin:0 0 5px;">역량 진단 (5문항)</p>
      <p style="font-size:13px;color:#534AB7;margin:0;">솔직하게 답할수록 더 정확한 코칭 순서가 만들어집니다. 정답은 없어요!</p>
    </div>""", unsafe_allow_html=True)

    new_ans = {}
    for q in DIAG_QS:
        with st.container():
            st.markdown(f"""
            <div class="nc-card" style="padding:1rem 1.25rem;">
              <p style="font-size:14px;font-weight:600;color:#1A1A18;margin:0 0 10px;">{q['q']}</p>
            """, unsafe_allow_html=True)
            prev = st.session_state.diag_ans.get(q["id"], 0)
            ans = st.radio("", q["opts"], key=f"dq_{q['id']}", index=prev, label_visibility="collapsed")
            new_ans[q["id"]] = q["opts"].index(ans)
            st.markdown("</div>", unsafe_allow_html=True)

    bc1, _, bc2 = st.columns([1,2,1])
    with bc1:
        if st.button("← 뒤로", use_container_width=True):
            st.session_state.stage = "intro"
            st.rerun()
    with bc2:
        if st.button("진단 완료 →", use_container_width=True, type="primary"):
            st.session_state.diag_ans = new_ans
            scores = {"설계":0,"발문":0,"판서":0,"흐름":0}
            cmap = {"q1":"설계","q2":"설계","q3":"발문","q4":"판서","q5":"흐름"}
            ids = [q["id"] for q in DIAG_QS]
            for qid, idx in new_ans.items():
                scores[cmap[qid]] += DIAG_QS[ids.index(qid)]["scores"][idx]
            st.session_state.scores = scores
            st.session_state.order = sorted(scores.keys(), key=lambda k: scores[k]/MAX_SCORES[k])
            st.session_state.coach_idx = 0
            st.session_state.done_comps = []
            st.session_state.stage = "coaching"
            st.rerun()

# ══════════════════════════════════════════════
# COACHING
# ══════════════════════════════════════════════
elif st.session_state.stage == "coaching":
    scores = st.session_state.scores
    order  = st.session_state.order
    info   = st.session_state.info
    idx    = st.session_state.coach_idx

    # 역량 현황
    st.markdown("#### 나의 역량 진단 결과")
    bcols = st.columns(4)
    for i, comp in enumerate(["설계","발문","판서","흐름"]):
        with bcols[i]:
            pct = int(scores[comp]/MAX_SCORES[comp]*100)
            done = "✅ " if comp in st.session_state.done_comps else ""
            st.markdown(f"""
            <div class="nc-card" style="text-align:center;padding:.9rem;">
              <p style="font-size:13px;font-weight:700;color:{COMP_COLOR[comp]};margin:0 0 6px;">{done}{comp}</p>
              <div class="bar-bg"><div class="bar-fill" style="width:{pct}%;background:{COMP_COLOR[comp]};"></div></div>
              <p style="font-size:11px;color:#888;margin:5px 0 0;">{pct}%</p>
            </div>""", unsafe_allow_html=True)

    if idx >= len(order):
        st.success("🎉 모든 역량 코칭 완료! 수업지도안을 완성하러 가볼까요?")
        if st.button("수업지도안 완성하기 →", use_container_width=True, type="primary"):
            st.session_state.stage = "build"
            st.rerun()
        st.stop()

    comp = order[idx]
    pct_f = scores[comp] / MAX_SCORES[comp]
    level = "입문" if pct_f < 0.4 else ("기초" if pct_f < 0.75 else "심화")
    lvl_colors = {"입문":("#E1F5EE","#085041"), "기초":("#FAEEDA","#633806"), "심화":("#EEEDFE","#3C3489")}
    lvl_bg, lvl_fg = lvl_colors[level]

    st.markdown("---")
    st.markdown(f"""
    <div class="nc-card" style="border-left:5px solid {COMP_COLOR[comp]};">
      <div style="display:flex;align-items:center;gap:10px;">
        <p style="font-size:17px;font-weight:700;color:#1A1A18;margin:0;">지금 코칭할 역량: {comp}</p>
        <span style="background:{lvl_bg};color:{lvl_fg};border-radius:20px;
                     padding:4px 14px;font-size:13px;font-weight:700;">{level} 수준</span>
      </div>
    </div>""", unsafe_allow_html=True)

    COACHING = {
        "설계": {
            "입문": {
                "guide": "수업 설계의 시작은 성취기준을 이해하는 것입니다. '이 수업을 마치면 학생이 할 수 있어야 하는 것'을 먼저 정해야 해요.",
                "qs": [f"이 수업({info['topic']})을 마친 학생이 알아야 할 지식은 무엇인가요?",
                       "학생이 할 수 있어야 하는 것(기능·탐구·적용)은 무엇인가요?",
                       "이 수업을 통해 학생이 갖게 되길 바라는 태도나 가치는 무엇인가요?"]},
            "기초": {
                "guide": "성취기준을 3차원 학습목표(지식·이해 / 과정·기능 / 가치·태도)로 변환하는 연습을 해봐요.",
                "qs": [f"[지식·이해] '{info['topic']}' 학습목표를 '~을 설명할 수 있다' 형식으로 써보세요.",
                       "[과정·기능] '~을 탐구/적용/분석할 수 있다' 형식으로 써보세요.",
                       "[가치·태도] '~에 대한 태도를 기를 수 있다' 형식으로 써보세요."]},
            "심화": {
                "guide": "학습목표와 평가, 수업 활동이 일직선으로 연결되는지 점검해봐요. (백워드 설계)",
                "qs": ["작성한 학습목표가 2022 개정 성취기준과 어떻게 연결되나요?",
                       "수업 활동이 각 목표를 달성하는 데 충분한가요?",
                       "평가 방법이 목표와 일치하나요?"]}},
        "발문": {
            "입문": {
                "guide": "좋은 발문은 학생이 생각하게 만드는 질문입니다. '예/아니오'보다 '왜', '어떻게'로 시작하는 질문이 더 좋아요.",
                "qs": ["[도입] 학생의 호기심을 자극하는 질문 1개를 만들어 보세요.",
                       "[전개] 핵심 개념을 탐구하게 하는 질문 2개를 만들어 보세요.",
                       "[정리] 오늘 배운 것을 확인하고 연결하는 질문 1개를 만들어 보세요."]},
            "기초": {
                "guide": "발문 수준을 블룸(Bloom)의 인지 단계로 생각해봐요: 기억→이해→적용→분석→평가→창조",
                "qs": ["[낮은 수준] 핵심 개념을 확인하는 발문(기억·이해)을 써보세요.",
                       "[중간 수준] 개념을 적용하거나 분석하게 하는 발문을 써보세요.",
                       "[높은 수준] 창의적·비판적으로 생각하게 하는 발문을 써보세요."]},
            "심화": {
                "guide": "발문의 타이밍과 학생 반응 예측, 후속 발문(발문 연쇄)을 설계해봐요.",
                "qs": ["핵심 발문에 학생이 예상 외의 답을 했을 때 어떻게 이어갈 건가요?",
                       "이 발문이 학생의 어떤 인지 과정을 활성화하나요?",
                       "모든 학생이 참여하게 하려면 발문 방식을 어떻게 바꿔야 할까요?"]}},
        "판서": {
            "입문": {
                "guide": "판서는 '수업의 지도'입니다. 학생이 노트에 받아쓸 핵심 내용을 구조화하는 것이에요.",
                "qs": ["이 수업에서 반드시 칠판에 써야 할 핵심 개념 3가지는 무엇인가요?",
                       "판서를 왼쪽(도입)→오른쪽(정리) 방향으로 구성한다면 어떤 순서로 쓸 건가요?",
                       "그림, 화살표, 표 등을 활용할 부분이 있다면 어디인가요?"]},
            "기초": {
                "guide": "판서 레이아웃을 미리 설계해봐요. 칠판을 3등분(도입/전개/정리)하는 것이 일반적입니다.",
                "qs": ["칠판을 어떻게 나눌 건가요? (예: 왼쪽=단원명·목표 / 중앙=핵심내용 / 오른쪽=예시)",
                       "학생들이 판서를 보면서 수업 흐름을 이해할 수 있나요?",
                       "수업이 끝났을 때 칠판에 남아있어야 할 핵심 내용은 무엇인가요?"]},
            "심화": {
                "guide": "판서가 수업 흐름 및 학습목표와 유기적으로 연결되는지 점검해봐요.",
                "qs": ["판서 내용이 학습목표 3차원(지식·과정·가치)을 모두 반영하나요?",
                       "학생이 판서를 보고 스스로 복습할 수 있을 정도로 구조화되어 있나요?",
                       "디지털 도구와 판서를 어떻게 병행할 건가요?"]}},
        "흐름": {
            "입문": {
                "guide": f"{info.get('dur','50분')} 수업에서 도입-전개-정리의 기본 비율은 10-35-5분 정도입니다.",
                "qs": ["도입에서 무엇을 할 건가요? 몇 분이 필요한가요?",
                       "전개의 주요 활동 2~3가지와 각각의 시간을 정해보세요.",
                       "정리에서 무엇을 할 건가요? (형성평가, 오늘 배운 것 정리 등)"]},
            "기초": {
                "guide": "학생 활동 시간이 최소 40% 이상이 되도록 시간 배분을 점검해봐요.",
                "qs": ["교사 설명 시간과 학생 활동 시간 비율은 어떻게 되나요?",
                       "학생이 가장 집중력을 잃기 쉬운 단계는 어디인가요?",
                       f"수업 모형({info.get('model','')})의 단계가 시간 배분에 반영되어 있나요?"]},
            "심화": {
                "guide": "수업 흐름의 완성도를 높이려면 배운 것이 다음 수업으로 연결되는 지점을 설계해야 해요.",
                "qs": ["이 수업이 이전 차시·다음 차시와 어떻게 연결되나요?",
                       "예상치 못한 학생 반응(오개념, 질문, 침묵)에 대한 대응 시간이 있나요?",
                       f"수업 흐름이 수업 모형({info.get('model','')})의 의도와 일치하나요?"]}}
    }

    content = COACHING[comp][level]
    gl, wr = st.columns([1, 1], gap="large")

    with gl:
        st.markdown(f"""
        <div class="nc-teal">
          <p style="font-size:13px;font-weight:700;color:#085041;margin:0 0 7px;">코칭 가이드</p>
          <p style="font-size:13px;color:#065F46;line-height:1.8;margin:0;">{content['guide']}</p>
        </div>""", unsafe_allow_html=True)
        if level == "입문":
            if st.button(f"{comp} 예시 보여주기", use_container_width=True):
                with st.spinner("예시 생성 중..."):
                    stream_ai(
                        f"{info['lv']} {info['gr']} {info['sj']} '{info['topic']}' 수업의 {comp} 관련 좋은 예시를 구체적으로 보여주세요. 예비교사가 따라하기 쉽게.",
                        system="당신은 친절한 수업 설계 코치입니다."
                    )

    with wr:
        st.markdown(f"**{comp} 직접 작성하기**")
        user_ans = {}
        for i, q in enumerate(content["qs"]):
            st.markdown(f"""
            <div style="background:#F7F7F5;border-left:3px solid {COMP_COLOR[comp]};
                        border-radius:0 8px 8px 0;padding:10px 12px;margin-bottom:6px;">
              <p style="font-size:13px;font-weight:600;color:#333;margin:0;">{q}</p>
            </div>""", unsafe_allow_html=True)
            a = st.text_area(
                f"답변 {i+1}",
                value=st.session_state.parts.get(f"{comp}_{i}", ""),
                key=f"ca_{comp}_{i}",
                label_visibility="collapsed",
                height=75
            )
            user_ans[f"{comp}_{i}"] = a

        if st.button("AI 피드백 받기", use_container_width=True):
            if not any(v.strip() for v in user_ans.values()):
                st.warning("답변을 먼저 작성해 주세요!")
            else:
                summary = "\n".join([
                    f"Q{i+1}: {content['qs'][i]}\nA: {user_ans.get(f'{comp}_{i}','(미작성)')}"
                    for i in range(len(content["qs"]))
                ])
                with st.spinner("AI 피드백 생성 중..."):
                    stream_ai(
                        f"예비교사가 '{comp}' 역량에 대해 작성했습니다:\n\n{summary}\n\n"
                        f"2022 개정 교육과정 관점에서 잘 한 점 1가지, 개선할 점 1~2가지를 포함해 친절하게 피드백해 주세요.",
                        system="당신은 따뜻하고 전문적인 수업 코치입니다."
                    )

        sc1, sc2 = st.columns(2)
        with sc1:
            if st.button("💾 저장", use_container_width=True):
                st.session_state.parts.update(user_ans)
                st.success("저장됐어요!")
        with sc2:
            if st.button(f"{comp} 완료 →", use_container_width=True, type="primary"):
                st.session_state.parts.update(user_ans)
                if comp not in st.session_state.done_comps:
                    st.session_state.done_comps.append(comp)
                st.session_state.coach_idx += 1
                st.rerun()

# ══════════════════════════════════════════════
# BUILD
# ══════════════════════════════════════════════
elif st.session_state.stage == "build":
    info  = st.session_state.info
    parts = st.session_state.parts

    st.markdown("""
    <div class="nc-teal">
      <p style="font-size:15px;font-weight:700;color:#085041;margin:0 0 6px;">🎉 코칭 완료! 수업지도안을 완성합니다</p>
      <p style="font-size:13px;color:#065F46;line-height:1.8;margin:0;">
        지금까지 작성한 내용을 바탕으로 완성된 수업지도안을 만들어 드립니다.<br>
        AI는 여러분이 쓴 내용을 최대한 살려서 정리합니다.
      </p>
    </div>""", unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["📋 수업지도안 완성", "📊 평가 루브릭", "🌱 성장 리포트"])

    with tab1:
        parts_txt = "\n".join([f"- {k}: {v}" for k, v in parts.items() if v.strip()])
        tools_txt = f"\n에듀테크: {', '.join(info['tools'])}" if info.get("tools") else ""
        if st.button("수업지도안 완성하기", use_container_width=True, type="primary"):
            with st.spinner("수업지도안 완성 중..."):
                result = stream_ai(
                    f"""예비교사가 코칭 과정에서 작성한 내용을 바탕으로 완성된 수업지도안을 작성해 주세요.
학생이 작성한 내용을 최대한 살리고 부족한 부분만 보완해 주세요.

[수업 정보]
{info['lv']} {info['gr']} {info['sj']} — {info['topic']}
수업 모형: {info['model']} / 수업 시간: {info['dur']}
학급 특성: {info.get('ctx','일반')}{tools_txt}

[학생 작성 내용]
{parts_txt if parts_txt else '(직접 작성 없음 — AI가 전체 생성)'}

[출력 형식]
━━━ 단원명 및 차시
━━━ 2022 개정 교육과정 성취기준 (코드 포함)
━━━ 학습 목표
[지식·이해] ~할 수 있다.
[과정·기능] ~할 수 있다.
[가치·태도] ~할 수 있다.
━━━ 교수·학습 과정안
[도입](분) 교사활동 / 학생활동 / 에듀테크 / 유의사항
[전개1~3] ...
[정리](분) ...
━━━ 판서 계획
━━━ 주요 발문 목록
━━━ 예상 질문 및 대응 방법""",
                    system="당신은 2022 개정 교육과정 전문가입니다.", max_tokens=2500
                )
            if result:
                st.download_button(
                    "📥 수업지도안 다운로드 (.txt)", result,
                    file_name=f"수업지도안_{info['sj']}_{info['topic'][:8]}.txt",
                    mime="text/plain", use_container_width=True
                )

    with tab2:
        scale = SCALE_HIGH if info.get("lv") == "고등학교" else SCALE_MID
        scale_str = " / ".join(scale.keys())
        if st.button("평가 루브릭 생성하기", use_container_width=True, type="primary"):
            with st.spinner("루브릭 생성 중..."):
                result = stream_ai(
                    f"{info['lv']} {info['gr']} {info['sj']} '{info['topic']}' 수업의 "
                    f"2022 개정 교육과정 과정 중심 평가 루브릭을 작성해 주세요.\n"
                    f"평가 척도: {scale_str}\n\n"
                    f"형식:\n■ 성취기준 기반 평가 요소 3가지\n■ 평가 기준표\n"
                    f"■ 학생 자기평가 체크리스트 5항목\n■ 교사 관찰 평가 체크리스트 4항목\n■ 피드백 방법",
                    max_tokens=1200
                )
            if result:
                st.download_button(
                    "📥 루브릭 다운로드", result,
                    file_name=f"평가루브릭_{info['sj']}_{info['topic'][:8]}.txt",
                    mime="text/plain", use_container_width=True
                )

    with tab3:
        scores = st.session_state.scores
        if scores:
            best = max(scores, key=lambda k: scores[k]/MAX_SCORES[k])
            weak = min(scores, key=lambda k: scores[k]/MAX_SCORES[k])
            st.markdown(f"""
            <div class="nc-card" style="border-top:4px solid #534AB7;">
              <p style="font-size:16px;font-weight:700;color:#1A1A18;margin:0 0 1rem;">나의 성장 리포트</p>
              <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;">
                <div style="background:#E1F5EE;border-radius:10px;padding:14px;text-align:center;">
                  <p style="font-size:11px;color:#085041;font-weight:700;margin:0 0 4px;">상대적으로 강한 역량</p>
                  <p style="font-size:22px;font-weight:700;color:#085041;margin:0;">{best}</p>
                </div>
                <div style="background:#FAEEDA;border-radius:10px;padding:14px;text-align:center;">
                  <p style="font-size:11px;color:#633806;font-weight:700;margin:0 0 4px;">더 키워야 할 역량</p>
                  <p style="font-size:22px;font-weight:700;color:#633806;margin:0;">{weak}</p>
                </div>
              </div>
            </div>""", unsafe_allow_html=True)

            st.markdown("**역량별 점수**")
            for comp, score in scores.items():
                pct = int(score/MAX_SCORES[comp]*100)
                st.markdown(f"""
                <div style="margin-bottom:10px;">
                  <div style="display:flex;justify-content:space-between;font-size:13px;margin-bottom:3px;">
                    <span style="font-weight:700;color:{COMP_COLOR[comp]};">{comp}</span>
                    <span style="color:#888;">{pct}%</span>
                  </div>
                  <div class="bar-bg">
                    <div class="bar-fill" style="width:{pct}%;background:{COMP_COLOR[comp]};"></div>
                  </div>
                </div>""", unsafe_allow_html=True)

        st.markdown("")
        if st.button("처음부터 다시 시작", use_container_width=True):
            for k, v in DEFAULTS.items():
                st.session_state[k] = v
            st.rerun()
