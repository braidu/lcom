import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import GLOBAL_CSS, POLICIES, stream_ai

st.set_page_config(page_title="교육정책 안내실", page_icon="🏫", layout="wide")
st.markdown(GLOBAL_CSS, unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🧭 수업나침반")
    st.markdown("2022 개정 교육과정 기반  \n예비교사 수업 설계 코치")

st.markdown("""
<div class="hero" style="background:linear-gradient(135deg,#064E3B 0%,#059669 100%);">
  <h1>🏫 교육정책 안내실</h1>
  <p>현장에 나가기 전 반드시 알아야 할 교육 정책들<br>모르는 게 있으면 AI에게 바로 질문하세요.</p>
</div>
""", unsafe_allow_html=True)

if "sel_pol" not in st.session_state:
    st.session_state.sel_pol = None

st.markdown("#### 주요 교육 정책 (2024~2026)")
cols = st.columns(3, gap="medium")
for i, p in enumerate(POLICIES):
    with cols[i % 3]:
        border = f"border:2px solid {p['color']};" if st.session_state.sel_pol == p["id"] else ""
        st.markdown(f"""
        <div class="nc-card" style="{border}">
          <div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;">
            <span style="font-size:24px;">{p['icon']}</span>
            <div>
              <p style="font-size:14px;font-weight:700;color:#1A1A18;margin:0;">{p['title']}</p>
              <span class="badge {p['badge']}">{p['sub']}</span>
            </div>
          </div>
          <p style="font-size:12px;color:#555;line-height:1.6;margin:0;">{p['summary']}</p>
        </div>""", unsafe_allow_html=True)
        if st.button("자세히 보기", key=f"pb_{p['id']}", use_container_width=True):
            st.session_state.sel_pol = p["id"]
            st.rerun()

if st.session_state.sel_pol:
    pol = next(p for p in POLICIES if p["id"] == st.session_state.sel_pol)
    st.markdown("---")
    st.markdown(f"""
    <div class="nc-card" style="border-left:5px solid {pol['color']};">
      <div style="display:flex;align-items:center;gap:12px;">
        <span style="font-size:28px;">{pol['icon']}</span>
        <div>
          <p style="font-size:18px;font-weight:700;color:#1A1A18;margin:0;">{pol['title']}</p>
          <span class="badge {pol['badge']}">{pol['sub']}</span>
        </div>
      </div>
    </div>""", unsafe_allow_html=True)

    d1, d2 = st.columns(2, gap="large")
    with d1:
        st.markdown("<div class='nc-card'><p style='font-size:13px;color:#888;font-weight:700;margin:0 0 10px;'>핵심 포인트</p>", unsafe_allow_html=True)
        for pt in pol["points"]:
            st.markdown(f"""<div style="display:flex;gap:7px;margin-bottom:8px;">
              <span style="color:{pol['color']};font-weight:700;margin-top:1px;">✓</span>
              <p style="font-size:13px;color:#333;margin:0;line-height:1.6;">{pt}</p>
            </div>""", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with d2:
        st.markdown(f"""
        <div class="nc-card" style="background:#F0FDF4;border-color:#86EFAC;">
          <p style="font-size:13px;font-weight:700;color:#085041;margin:0 0 8px;">👨‍🏫 예비교사가 꼭 알아야 할 것</p>
          <p style="font-size:13px;color:#065F46;line-height:1.8;margin:0;">{pol['teacher']}</p>
        </div>""", unsafe_allow_html=True)

    st.markdown("#### AI에게 더 물어보기")
    quick_map = {
        "p1": ["2022 개정에서 수업 설계가 어떻게 달라지나요?","핵심 아이디어 중심 수업 예시를 보여주세요","2022 개정에서 평가 방식이 어떻게 바뀌었나요?"],
        "p2": ["고교학점제 학교에서 수업지도안을 어떻게 바꿔야 하나요?","성취평가제(A~E) 루브릭을 어떻게 만드나요?","최소 성취수준 보장지도가 실제로 무엇인가요?"],
        "p3": ["자유학기제 수업과 일반 수업의 차이가 뭔가요?","자유학기제에서 평가는 어떻게 하나요?","자유학기제 수업지도안 예시를 보여주세요"],
        "p4": ["과정 중심 평가 루브릭 만드는 방법을 알려주세요","수업 중 학생 관찰·평가 방법이 뭔가요?","자기평가 활동지를 어떻게 만드나요?"],
        "p5": ["국어 수업에서 디지털 소양을 어떻게 가르치나요?","에듀테크 도구를 수업에 통합하는 원칙이 있나요?","학생 디지털 윤리를 수업에서 어떻게 다루나요?"],
    }
    qs = quick_map.get(pol["id"], [])
    qcols = st.columns(len(qs))
    for i, q in enumerate(qs):
        with qcols[i]:
            if st.button(q, key=f"pq_{pol['id']}_{i}", use_container_width=True):
                st.session_state["pol_q"] = q
                st.rerun()

    pq = st.text_area("직접 질문", value=st.session_state.get("pol_q",""),
                      placeholder="더 궁금한 것을 입력하세요", height=70)
    if st.button("AI에게 질문하기", use_container_width=True, type="primary"):
        if pq.strip():
            st.markdown(f"""<div style="background:#534AB7;color:white;border-radius:12px;
                            padding:10px 14px;font-size:14px;margin-bottom:8px;">{pq}</div>""",
                        unsafe_allow_html=True)
            stream_ai(f"{pol['title']}에 대한 질문입니다: {pq}\n\n예비교사가 현장에서 바로 활용할 수 있도록 구체적으로 답변해 주세요.",
                      system="당신은 한국 교육 정책 전문가입니다.")
        else:
            st.warning("질문을 입력해 주세요.")

st.markdown("---")
st.markdown("#### 학교급별 핵심 정책 요약")
st.markdown("""
<div class="nc-card">
<table style="width:100%;font-size:13px;border-collapse:collapse;">
  <tr style="background:#1E1B4B;color:white;">
    <th style="padding:10px;text-align:left;border-radius:6px 0 0 0;">구분</th>
    <th style="padding:10px;text-align:center;">초등학교</th>
    <th style="padding:10px;text-align:center;">중학교</th>
    <th style="padding:10px;text-align:center;border-radius:0 6px 0 0;">고등학교</th>
  </tr>
  <tr style="border-bottom:1px solid #E8E8E4;">
    <td style="padding:9px;font-weight:700;color:#534AB7;">교육과정</td>
    <td style="padding:9px;text-align:center;color:#333;">2022 개정 (2024~)</td>
    <td style="padding:9px;text-align:center;color:#333;">2022 개정 (2024~)</td>
    <td style="padding:9px;text-align:center;color:#333;">2022 개정 (2025~)</td>
  </tr>
  <tr style="border-bottom:1px solid #E8E8E4;background:#F7F7F5;">
    <td style="padding:9px;font-weight:700;color:#534AB7;">특별 제도</td>
    <td style="padding:9px;text-align:center;color:#333;">—</td>
    <td style="padding:9px;text-align:center;color:#333;">자유학기제<br><small style="color:#888;">(1학년 1학기)</small></td>
    <td style="padding:9px;text-align:center;color:#333;">고교학점제<br><small style="color:#888;">(2025 전면시행)</small></td>
  </tr>
  <tr>
    <td style="padding:9px;font-weight:700;color:#534AB7;">평가 방식</td>
    <td style="padding:9px;text-align:center;color:#333;">과정 중심 / 상중하</td>
    <td style="padding:9px;text-align:center;color:#333;">과정 중심 / 상중하</td>
    <td style="padding:9px;text-align:center;color:#333;">성취평가제 A~E</td>
  </tr>
</table>
</div>""", unsafe_allow_html=True)
