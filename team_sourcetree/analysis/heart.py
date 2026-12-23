# 심박 담당: 팀원 C
# 이 파일만 고칩니다. 다른 사람 파일은 열어 보기만 합니다.
import pandas as pd


def heart_summary(df):
    """안정심박을 한 문장으로 요약해 돌려준다."""
    # 🎯 하고 싶은 것: 평균 안정심박과, 사람별 평균 심박이 가장 높은 3명의 번호를 찾는다
    # 🧭 생각 순서: ① 안정심박 평균 → ② 번호로 묶어 심박 평균 → ③ 큰 순서로 3명 → ④ 번호만 꺼내 쉼표로 잇기
    # 💡 힌트: .nlargest(3) 은 큰 값 3개를 고른다 / .index 로 번호만 꺼낸다 / ", ".join(...)

    # ① 평균 안정심박을 mean_hr 에 담는다
    mean_hr = df["안정심박"].mean()
    # ② 사람별 평균 심박이 가장 높은 3명을 top3 에 담는다
    top3 = df.groupby("번호")["안정심박"].mean().nlargest(3)
    # ③ 문장으로 만들어 돌려준다
    return f"평균 안정심박 {mean_hr:.1f}회, 살펴볼 사람은 {', '.join(top3.index)}"


def heart_extra(df):
    """추가 분석: 연령대별 평균 안정심박을 비교한다"""
    # ✋ 노션 「추가 분석 코드 붙여 넣기」의 코드를 이 아래 줄 자리에 붙여 넣는다
    # 연령대로 묶어 평균 안정심박을 구한다
    by_age = df.groupby("연령대")["안정심박"].mean()
    # 가장 높은 연령대와 가장 낮은 연령대를 찾는다
    high, low = by_age.idxmax(), by_age.idxmin()
    return f"심박이 가장 높은 연령대 {high}({by_age.max():.1f}회), 가장 낮은 연령대 {low}({by_age.min():.1f}회)"
