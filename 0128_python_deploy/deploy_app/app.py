# app.py - 시도별 건강검진 수검률 보기 (Streamlit)
#
# Streamlit 은 파이썬만으로 화면을 만드는 도구다. HTML 도 자바스크립트도 쓰지 않는다.
# 1월 26일에 같은 자료로 만든 웹페이지와 견주어 보면 차이가 분명하다.
#
#   1월 26일 : index.html + app.js + style.css  (세 파일, 자바스크립트로 그림)
#   오늘     : app.py                           (한 파일, 파이썬으로 그림)
#
# 내 컴퓨터에서 : streamlit run app.py
#                (브라우저가 저절로 열린다. 안 열리면 http://localhost:8501)
# 멈출 때       : 터미널에서 Ctrl+C

import json
from pathlib import Path

import pandas as pd
import streamlit as st

DATA_PATH = Path(__file__).parent / "data" / "checkup.json"


# 자료를 읽는 데 걸린 시간을 기억해 두고 다시 쓰게 한다.
# 이것이 없으면 화면에서 무엇을 건드릴 때마다 파일을 다시 읽는다.
# Streamlit 은 위에서 아래로 '다시 실행'하는 방식으로 화면을 고치기 때문이다.
@st.cache_data
def load_data():
    with open(DATA_PATH, encoding="utf-8") as f:
        raw = json.load(f)
    df = pd.DataFrame(raw["지역"])
    return raw, df


raw, df = load_data()


# ---------- 화면 ----------

st.title("시도별 건강검진 수검률")
st.caption(raw["제목"])

# 숫자 하나를 크게 보여 주는 칸. 여러 개를 가로로 놓으려면 columns 로 나눈다
left, middle, right = st.columns(3)
left.metric("전국", f'{raw["전국수검률"]}%')
top = df.loc[df["수검률"].idxmax()]
bottom = df.loc[df["수검률"].idxmin()]
middle.metric("가장 높은 곳", f'{top["수검률"]}%', top["시도"])
right.metric("가장 낮은 곳", f'{bottom["수검률"]}%', bottom["시도"])

st.divider()

# 사용자가 고르는 칸. 고르면 이 파일이 위에서부터 다시 실행된다
only_above = st.checkbox("전국 평균보다 높은 곳만 보기")
shown = df[df["수검률"] > raw["전국수검률"]] if only_above else df

# 보기 좋게 정렬한다. 12월 22일 판다스에서 쓰던 sort_values 그대로다
shown = shown.sort_values("수검률", ascending=False)

st.subheader(f"{len(shown)}개 시도")

# 막대그래프. x축으로 쓸 열을 index 로 올려 준다
st.bar_chart(shown.set_index("시도")["수검률"])

# 표. 판다스 DataFrame 을 그대로 넘기면 된다
st.dataframe(
    shown,
    hide_index=True,
    column_config={
        "대상인원": st.column_config.NumberColumn(format="%d명"),
        "수검인원": st.column_config.NumberColumn(format="%d명"),
        "수검률": st.column_config.NumberColumn(format="%.1f%%"),
    },
)

# 출처는 작게 아래에
st.caption(f'출처: {raw["출처"]}')


# ===========================================================
# 혼자 더 해 보기
#   - st.selectbox 로 시도 하나를 골라 그 시도만 크게 보여 주기
#   - st.slider 로 "수검률 몇 % 이상" 을 직접 고르게 하기
#   - st.tabs 로 표와 그래프를 탭으로 나누기
# ===========================================================
