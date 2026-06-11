import streamlit as st
from utils import GLOBAL_CSS

st.set_page_config(
    page_title="수업나침반",
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown(GLOBAL_CSS, unsafe_allow_html=True)

# 사이드바
with st.sidebar:
    st.markdown("## 🧭 수업나침반")
    st.markdown("2022 개정 교육과정 기반  \n예비교사 수업 설계 코치")

# 히어로
st.markdown("""
<div class="hero">
  <h1>🧭 수업나침반</h1>
  <p>AI가 답을 주는 게 아닙니다.<br>
  여러분이 <strong>스스로 좋은 수업을 설계하는 능력</strong>을 기를 수 있도록 함께합니다.</p>
</div>
""", unsafe_allow_html=True)

st.info("👈 왼쪽 사이드바에서 원하는 페이지로 이동하세요.")

# 카드 3개
c1, c2, c3 = st.columns(3, gap="medium")
with c1:
    st.markdown("""
    <div class="nc-card" style="border-top:4px solid #534AB7; min-height:180px;">
      <p style="font-size:28px; margin:0 0 10px;">📚</p>
      <p style="font-size:16px; font-weight:700; color:#1A1A18; margin:0 0 8px;">교육과정 백과사전</p>
      <p style="font-size:13px; color:#666; line-height:1.7; margin:0;">
        2022 개정 교육과정이 뭔지부터<br>교과별 성취기준까지<br>AI에게 바로 질문하세요.
      </p>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="nc-card" style="border-top:4px solid #085041; min-height:180px;">
      <p style="font-size:28px; margin:0 0 10px;">🏫</p>
      <p style="font-size:16px; font-weight:700; color:#1A1A18; margin:0 0 8px;">교육정책 안내실</p>
      <p style="font-size:13px; color:#666; line-height:1.7; margin:0;">
        고교학점제, 자유학기제,<br>과정 중심 평가 등<br>현장 필수 정책 안내.
      </p>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="nc-card" style="border-top:4px solid #993C1D; min-height:180px;">
      <p style="font-size:28px; margin:0 0 10px;">🧭</p>
      <p style="font-size:16px; font-weight:700; color:#1A1A18; margin:0 0 8px;">수업 코칭</p>
      <p style="font-size:13px; color:#666; line-height:1.7; margin:0;">
        진단 → 맞춤 코칭 →<br>나만의 수업지도안 완성.<br>AI가 함께 만들어갑니다.
      </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# 사용 순서
st.markdown("#### 이렇게 활용하세요")
s1, s2, s3, s4 = st.columns(4)
for col, num, color, title, desc in [
    (s1, "1", "#534AB7", "교육과정 이해", "백과사전에서\n2022 개정 핵심 개념 파악"),
    (s2, "2", "#085041", "정책 파악",    "안내실에서\n고교학점제·자유학기제 확인"),
    (s3, "3", "#993C1D", "역량 진단",    "코칭에서\n나의 약점 진단 후 맞춤 코칭"),
    (s4, "4", "#633806", "지도안 완성",  "코칭 결과로\n나만의 수업지도안 완성"),
]:
    with col:
        st.markdown(f"""
        <div class="nc-card" style="text-align:center; padding:1rem;">
          <div style="width:32px; height:32px; border-radius:50%; background:{color};
                      color:white; font-size:14px; font-weight:700;
                      display:flex; align-items:center; justify-content:center;
                      margin:0 auto 10px;">{num}</div>
          <p style="font-size:13px; font-weight:700; color:#1A1A18; margin:0 0 4px;">{title}</p>
          <p style="font-size:12px; color:#666; line-height:1.6; margin:0; white-space:pre-line;">{desc}</p>
        </div>
        """, unsafe_allow_html=True)

st.markdown("""
<div class="nc-purple" style="text-align:center; margin-top:1rem;">
  <p style="font-size:14px; color:#3C3489; margin:0;">
    💡 <strong>수업나침반은 답을 주지 않습니다.</strong><br>
    여러분이 스스로 생각하고 만들어가는 과정을 함께합니다.
  </p>
</div>
""", unsafe_allow_html=True)
