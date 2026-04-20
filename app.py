import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime, date
import os

st.set_page_config(page_title="한밭대 입학처 출장관리", layout="wide")

# 데이터 로드/저장 로직
DB_FILE = "travel_db.csv"
def load_data():
    if os.path.exists(DB_FILE):
        return pd.read_csv(DB_FILE, parse_dates=['시작일', '종료일'])
    return pd.DataFrame(columns=["성명", "목적", "시작일", "종료일", "장소", "거리"])

df = load_data()

# 사이드바 입력창
with st.sidebar:
    st.header("📋 신규 일정 등록")
    with st.form("input_form", clear_on_submit=True):
        u_name = st.text_input("출장자 성명")
        u_purpose = st.selectbox("출장 목적", ["고교 방문", "수시 박람회", "편입학 전형", "기타"])
        u_start = st.date_input("시작일", value=date(2026, 5, 1))
        u_end = st.date_input("종료일", value=date(2026, 5, 1))
        u_loc = st.text_input("출장지(교명)")
        u_dist = st.number_input("왕복 거리(km)", min_value=0)
        if st.form_submit_button("DB 저장"):
            new_row = pd.DataFrame([[u_name, u_purpose, pd.to_datetime(u_start), pd.to_datetime(u_end), u_loc, u_dist]], columns=df.columns)
            updated_df = pd.concat([df, new_row])
            updated_df.to_csv(DB_FILE, index=False)
            st.success("저장되었습니다!")
            st.rerun()

# 메인 화면
st.title("🚀 2026 수시/편입학 출장 컨트롤 타워")

# 통계 섹션
c1, c2 = st.columns(2)
with c1:
    st.metric("누적 출장 횟수", f"{len(df)}건")
with c2:
    st.metric("누적 주행거리", f"{df['거리'].sum():,} km")

# 5월~8월 간트 차트
st.subheader("📅 5월 - 8월 통합 일정 (Gantt Chart)")
if not df.empty:
    fig = px.timeline(df, x_start="시작일", x_end="종료일", y="성명", color="목적", 
                      hover_data=["장소"], color_discrete_sequence=px.colors.qualitative.Pastel)
    fig.update_yaxes(autorange="reversed")
    # 5월 1일부터 8월 31일까지로 가로축 고정
    fig.update_layout(xaxis_range=[date(2026, 5, 1), date(2026, 8, 31)])
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("데이터를 입력하면 5~8월 일정이 타임라인으로 표시됩니다.")
