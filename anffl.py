import streamlit as st
import os

st.set_page_config(layout="wide", page_title="물리II 전기장 파트 최종 요약집")
st.title("⚡ 물리학 II: 전기장과 전위 최종 요약집")

def show_image(name, caption):
    if os.path.exists(name):
        st.image(name, caption=caption, use_container_width=True)
    else:
        st.caption(f"📁 사진 대기 중: {name} 파일을 폴더에 넣으세요.")

menu = st.sidebar.selectbox("학습 단원", ["쿨롱의 법칙과 전기장", "정전기 유도", "전위와 전위차", "전위와 등전위면"])

# 1. 쿨롱의 법칙과 전기장
if menu == "쿨롱의 법칙과 전기장":
    st.header("1. 쿨롱의 법칙과 전기장")
    c1, c2 = st.columns([1, 1])
    with c1:
        st.subheader("① 쿨롱의 법칙")
        st.latex("F = k \\frac{q_1 q_2}{r^2}")
        st.write("두 전하 사이의 전기력. 전하량($q$)엔 비례하고 거리($r$)의 제곱엔 반비례함.")
        st.subheader("② 전기장의 세기")
        st.latex("E = k \\frac{Q}{r^2}")
        st.write("전기장 $E$는 단위 양전하(+1C)가 받는 힘. 즉, 힘 $F$에서 전하량 하나를 뺀 것임.")
    with c2:
        show_image("field.png", "점전하 주변의 전기력선")
    st.info("💡 **시험 꿀팁**: '전기력선의 밀도 = 전기장의 세기'. 문제에서 전기력선이 2배 촘촘하면 전하량($Q$)도 2배인 것을 바로 찾아내야 합니다!")

# 2. 정전기 유도
elif menu == "정전기 유도":
    st.header("2. 정전기 유도")
    c1, c2 = st.columns([1, 1])
    with c1:
        st.write("### 핵심 개념")
        st.write("대전체를 도체에 가까이 가져가면 내부의 자유 전자들이 이동하여 전하가 분리됨.")
        st.write("- **정전기 차폐:** 도체 내부의 알짜 전기장은 항상 **0**이다.")
        st.write("- **등전위:** 도체 내부의 전기장이 0이므로 내부 전위는 어디서나 일정함.")
    with c2:
        show_image("induction.png", "대전체 접근과 유도 전하")
    st.info("💡 **시험 꿀팁**: 문제에서 '도체 내부 전기장이 0이다'를 이용해 전기장의 합력을 0으로 놓고 미지수를 구하는 문제가 킬러 문항입니다.")

# 3. 전위와 전위차
elif menu == "전위와 전위차":
    st.header("3. 전위와 전위차")
    c1, c2 = st.columns([1, 1])
    with c1:
        st.subheader("① 전위(V)")
        st.latex("V = k \\frac{Q}{r}")
        st.write("무한히 먼 곳(전위=0)에서 점 $r$까지 단위 전하를 가져오는 데 필요한 에너지.")
        st.subheader("② 평행판 전위차")
        st.latex("V = Ed")
        st.write("판 사이 거리가 $d$일 때, 균일한 전기장 $E$에 의해 발생하는 전위차.")
    with c2:
        show_image("potential.png", "거리 r에 따른 전위 변화")
    st.info("💡 **시험 꿀팁**: 전위차($V$)는 전하를 이동시키는 '에너지'입니다. $W = qV$를 이용해 전하의 운동 에너지 변화를 계산하세요!")

# 4. 전위와 등전위면
elif menu == "전위와 등전위면":
    st.header("4. 전위와 등전위면")
    c1, c2 = st.columns([1, 1])
    with c1:
        st.write("### 등전위면의 법칙")
        st.write("- **수직 교차:** 전기력선은 등전위면과 항상 **수직**임.")
        st.write("- **등전위:** 등전위면 위에서는 어느 점으로 이동해도 전위가 같음.")
        st.write("- **일(Work):** 전하가 등전위면을 따라 이동하면 전기력이 하는 일은 **0**이다.")
    with c2:
        show_image("equi.png", "등전위면과 전기장")
    st.info("💡 **시험 꿀팁**: 등전위면 간격이 좁을수록 전기장($E$)이 셉니다. 그림에서 선 간격이 좁은 곳을 찍으면 전기장이 강한 곳!")