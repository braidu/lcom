import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import GLOBAL_CSS, CURRICULUM, COMPETENCIES, SCALE_MID, SCALE_HIGH, stream_ai

st.set_page_config(page_title="교육과정 백과사전", page_icon="📚", layout="wide")
st.markdown(GLOBAL_CSS, unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🧭 수업나침반")
    st.markdown("2022 개정 교육과정 기반  \n예비교사 수업 설계 코치")

st.markdown("""
<div class="hero" style="background:linear-gradient(135deg,#1E3A5F 0%,#1D6FA4 100%);">
  <h1>📚 교육과정 백과사전</h1>
  <p>2022 개정 교육과정의 모든 것 — 개념부터 성취기준까지<br>모르는 게 있으면 AI에게 바로 질문하세요.</p>
</div>
""", unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs(["📖 2022 개정이란?", "🔍 성취기준 조회", "🎯 핵심역량", "💬 AI 질문"])

with tab1:
    col1, col2 = st.columns(2, gap="large")
    with col1:
        st.markdown("""
        <div class="nc-card" style="border-left:4px solid #534AB7;">
          <p style="font-size:15px; font-weight:700; color:#534AB7; margin:0 0 10px;">한 줄 정의</p>
          <p style="font-size:14px; line-height:1.8; color:#1A1A18; margin:0;">
          <strong>2022 개정 교육과정</strong>은 2022년 고시, 2024년부터 순차 적용 중인
          국가 교육과정입니다. 핵심 키워드는 <strong>"깊이 있는 학습"</strong>과 <strong>"역량 중심"</strong>입니다.
          </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="nc-card">
          <p style="font-size:14px; font-weight:700; color:#1A1A18; margin:0 0 10px;">2015 vs 2022 개정 비교</p>
          <table style="width:100%; font-size:13px; border-collapse:collapse;">
            <tr style="background:#F7F7F5;">
              <th style="padding:8px; text-align:left; color:#666;">구분</th>
              <th style="padding:8px; text-align:center; color:#666;">2015 개정</th>
              <th style="padding:8px; text-align:center; color:#534AB7;">2022 개정</th>
            </tr>
            <tr style="border-top:1px solid #E8E8E4;">
              <td style="padding:8px; color:#444;">학습목표</td>
              <td style="padding:8px; text-align:center; color:#666;">지식 중심</td>
              <td style="padding:8px; text-align:center; color:#534AB7; font-weight:700;">지식·과정·가치 3차원</td>
            </tr>
            <tr style="border-top:1px solid #E8E8E4; background:#F7F7F5;">
              <td style="padding:8px; color:#444;">내용 체계</td>
              <td style="padding:8px; text-align:center; color:#666;">핵심개념·일반화</td>
              <td style="padding:8px; text-align:center; color:#534AB7; font-weight:700;">핵심 아이디어 중심</td>
            </tr>
            <tr style="border-top:1px solid #E8E8E4;">
              <td style="padding:8px; color:#444;">학습량</td>
              <td style="padding:8px; text-align:center; color:#666;">다소 많음</td>
              <td style="padding:8px; text-align:center; color:#534AB7; font-weight:700;">적정화 (깊이↑ 양↓)</td>
            </tr>
          </table>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="nc-card">
          <p style="font-size:14px; font-weight:700; color:#1A1A18; margin:0 0 4px;">학습목표 3차원 서술법</p>
          <p style="font-size:12px; color:#888; margin:0 0 12px;">예비교사가 가장 많이 틀리는 부분!</p>
        """, unsafe_allow_html=True)
        for label, color, ex in [
            ("지식·이해", "#534AB7", "세포의 구조와 기능을 설명할 수 있다."),
            ("과정·기능", "#085041", "현미경으로 세포를 관찰하고 기록할 수 있다."),
            ("가치·태도", "#993C1D", "생명 현상에 호기심과 탐구하려는 태도를 기를 수 있다."),
        ]:
            st.markdown(f"""
            <div style="background:#F7F7F5; border-left:3px solid {color};
                        border-radius:0 8px 8px 0; padding:10px 12px; margin-bottom:8px;">
              <span style="font-size:11px; font-weight:700; color:{color};">{label}</span>
              <p style="font-size:13px; color:#333; margin:4px 0 0; line-height:1.5;">{ex}</p>
            </div>""", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("""
        <div class="nc-purple">
          <p style="font-size:13px; font-weight:700; color:#3C3489; margin:0 0 8px;">성취기준 코드 읽는 법</p>
          <div style="background:#1E1B4B; border-radius:8px; padding:10px; text-align:center; margin-bottom:10px;">
            <span style="font-family:monospace; font-size:20px; color:#C4C0F5; font-weight:700;">[9과03-02]</span>
          </div>
          <table style="width:100%; font-size:12px;">
            <tr><td style="color:#888; padding:3px;">앞 숫자</td><td style="color:#3C3489; font-weight:700; padding:3px;">9 = 중학교 (6=초등, 10=고등)</td></tr>
            <tr><td style="color:#888; padding:3px;">교과</td><td style="color:#3C3489; font-weight:700; padding:3px;">과 = 과학</td></tr>
            <tr><td style="color:#888; padding:3px;">영역</td><td style="color:#3C3489; font-weight:700; padding:3px;">03 = 세 번째 영역</td></tr>
            <tr><td style="color:#888; padding:3px;">번호</td><td style="color:#3C3489; font-weight:700; padding:3px;">02 = 두 번째 성취기준</td></tr>
          </table>
        </div>""", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("#### 성취수준 척도")
    sc1, sc2 = st.columns(2, gap="medium")
    with sc1:
        st.markdown("<div class='nc-card'><p style='font-size:14px;font-weight:700;color:#1A1A18;margin:0 0 10px;'>3단계 척도 — 초·중학교</p>", unsafe_allow_html=True)
        for lvl, desc in SCALE_MID.items():
            c = {"상":"#085041","중":"#633806","하":"#993C1D"}[lvl]
            st.markdown(f"""<div style="display:flex;gap:8px;align-items:flex-start;margin-bottom:8px;">
              <span style="background:{c};color:white;border-radius:6px;padding:2px 10px;
                           font-size:12px;font-weight:700;white-space:nowrap;">{lvl}</span>
              <p style="font-size:13px;color:#444;line-height:1.5;margin:0;">{desc}</p>
            </div>""", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with sc2:
        st.markdown("<div class='nc-card'><p style='font-size:14px;font-weight:700;color:#1A1A18;margin:0 0 10px;'>5단계 척도 — 고등학교 (고교학점제)</p>", unsafe_allow_html=True)
        clrs = {"A (매우 우수)":"#085041","B (우수)":"#3B6D11","C (보통)":"#633806","D (노력 필요)":"#993C1D","E (많은 노력 필요)":"#A32D2D"}
        for lvl, desc in SCALE_HIGH.items():
            st.markdown(f"""<div style="display:flex;gap:8px;align-items:flex-start;margin-bottom:7px;">
              <span style="background:{clrs[lvl]};color:white;border-radius:6px;padding:2px 8px;
                           font-size:11px;font-weight:700;white-space:nowrap;">{lvl.split()[0]}</span>
              <p style="font-size:12px;color:#444;line-height:1.5;margin:0;">{desc}</p>
            </div>""", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

with tab2:
    c1, c2, c3 = st.columns(3)
    with c1: lv = st.selectbox("학교급", list(CURRICULUM.keys()), key="sl")
    with c2: gr = st.selectbox("학년", list(CURRICULUM[lv].keys()), key="sg")
    with c3: sj = st.selectbox("교과목", CURRICULUM[lv][gr], key="ss")
    kw = st.text_input("키워드 검색 (선택)", placeholder="예: 방정식, 세포, 민주주의")
    if st.button("성취기준 조회하기", use_container_width=True, type="primary"):
        with st.spinner("성취기준 정리 중..."):
            stream_ai(
                f"2022 개정 교육과정 {lv} {gr} {sj} 교과의 성취기준 목록을 알려주세요."
                + (f" 키워드: {kw}" if kw else "")
                + "\n\n각 성취기준마다 코드·내용·영역·핵심역량·학습목표 예시(3차원)를 포함해 5~8개 작성해 주세요.",
                system="당신은 2022 개정 교육과정 전문가입니다."
            )
    st.markdown("""
    <div class="nc-amber" style="margin-top:.5rem;">
      <p style="font-size:13px; color:#633806; margin:0;">
        공식 성취기준은
        <a href="https://ncic.re.kr" target="_blank" style="color:#534AB7; font-weight:700;">
          국가교육과정정보센터(ncic.re.kr)
        </a>에서 확인하세요.
      </p>
    </div>""", unsafe_allow_html=True)

with tab3:
    sel = st.selectbox("교과 선택", list(COMPETENCIES.keys()), key="cs")
    comps = COMPETENCIES[sel]
    clr_cycle = ["#534AB7","#085041","#993C1D","#633806","#3B6D11","#1D6FA4"]
    cols_c = st.columns(min(len(comps), 3))
    for i, comp in enumerate(comps):
        with cols_c[i % 3]:
            st.markdown(f"""
            <div class="nc-card" style="border-top:3px solid {clr_cycle[i%len(clr_cycle)]};text-align:center;padding:.9rem;">
              <p style="font-size:13px;font-weight:700;color:{clr_cycle[i%len(clr_cycle)]};margin:0;">{comp}</p>
            </div>""", unsafe_allow_html=True)
    if st.button(f"{sel} 핵심역량을 수업에서 어떻게 키우나요?", use_container_width=True):
        with st.spinner("분석 중..."):
            stream_ai(f"2022 개정 교육과정 {sel} 교과의 핵심역량 {', '.join(comps)}을 실제 수업 활동으로 어떻게 기를 수 있는지, 각 역량마다 수업 활동 2가지씩 예시와 함께 설명해 주세요.")

with tab4:
    st.markdown("""
    <div class="nc-purple">
      <p style="font-size:14px; font-weight:700; color:#3C3489; margin:0 0 6px;">2022 개정 교육과정에 대해 무엇이든 질문하세요</p>
      <p style="font-size:13px; color:#534AB7; margin:0;">"2022 개정이 뭐예요?" / "성취기준 코드 어떻게 읽어요?" / "학습목표 어떻게 써요?"</p>
    </div>""", unsafe_allow_html=True)

    quick_qs = [
        "2022 개정 교육과정을 한마디로 설명해 주세요",
        "성취기준을 학습목표로 바꾸는 방법을 알려주세요",
        "핵심 아이디어가 뭔가요?",
        "2022 개정에서 평가는 어떻게 달라졌나요?"
    ]
    qc = st.columns(2)
    for i, q in enumerate(quick_qs):
        with qc[i % 2]:
            if st.button(q, key=f"cq{i}", use_container_width=True):
                st.session_state["cur_q"] = q
                st.rerun()

    user_q = st.text_area("직접 질문 입력", value=st.session_state.get("cur_q",""),
                          placeholder="궁금한 것을 자유롭게 입력하세요", height=80)
    if st.button("AI에게 질문하기", use_container_width=True, type="primary"):
        if user_q.strip():
            st.markdown(f"""<div style="background:#534AB7;color:white;border-radius:12px;
                            padding:10px 14px;font-size:14px;margin-bottom:8px;">{user_q}</div>""",
                        unsafe_allow_html=True)
            stream_ai(user_q, system="당신은 2022 개정 교육과정 전문가입니다. 예비교사에게 쉬운 언어로 구체적인 예시를 들어 설명합니다.")
        else:
            st.warning("질문을 입력해 주세요.")
