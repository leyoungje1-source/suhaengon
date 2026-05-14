
import streamlit as st
from datetime import date

st.set_page_config(page_title="수행ON", page_icon="📚", layout="centered")

st.title("📚 수행ON")
st.subheader("수행평가 관리 앱")

st.markdown("---")

subject = st.selectbox(
    "과목 선택",
    ["국어", "수학", "영어", "과학", "사회", "기타"]
)

task_name = st.text_input("수행평가 이름")

deadline = st.date_input(
    "마감일 선택",
    min_value=date.today()
)

expected_hours = st.slider(
    "예상 준비 시간 (시간)",
    1, 20, 5
)

daily_hours = st.slider(
    "하루 공부 가능 시간",
    1, 10, 2
)

progress = st.slider(
    "현재 진행률 (%)",
    0, 100, 0
)

if st.button("위험도 분석"):
    remaining_days = (deadline - date.today()).days + 1
    available_time = remaining_days * daily_hours

    if expected_hours > available_time:
        risk = "🔴 높음"
    elif expected_hours > available_time * 0.7:
        risk = "🟡 보통"
    else:
        risk = "🟢 낮음"

    st.markdown("---")
    st.subheader("📌 분석 결과")

    st.write(f"과목: {subject}")
    st.write(f"수행평가: {task_name}")
    st.write(f"D-{remaining_days}")
    st.write(f"위험도: {risk}")

    st.progress(progress / 100)

    if risk == "🔴 높음":
        st.warning("지금 시작하지 않으면 늦을 수 있습니다.")
    elif risk == "🟡 보통":
        st.info("조금씩 준비를 시작하는 것이 좋습니다.")
    else:
        st.success("현재 일정은 안정적입니다.")
