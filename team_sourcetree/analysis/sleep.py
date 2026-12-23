# 수면 담당: 팀원 B
# 이 파일만 고칩니다. 다른 사람 파일은 열어 보기만 합니다.
import pandas as pd


def sleep_summary(df):
    """수면시간을 한 문장으로 요약해 돌려준다."""
    # 🎯 하고 싶은 것: 평균 수면시간과, 6시간보다 적게 잔 날이 몇 %인지 구한다
    # 🧭 생각 순서: ① 수면시간 평균 → ② 6시간 미만이면 True 인 표 → ③ True 비율(평균) × 100
    # 💡 힌트: True 는 1, False 는 0 으로 계산되므로 (df["수면시간"] < 6).mean() 이 곧 비율이다

    # ① 평균 수면시간을 mean_sleep 에 담는다
    mean_sleep = df["수면시간"].mean()
    # ② 6시간 미만인 날의 비율(%)을 short_pct 에 담는다
    short_pct = (df["수면시간"] < 6).mean() * 100
    # ③ 문장으로 만들어 돌려준다 (소수 한 자리는 :.1f)
    return f"평균 수면 {mean_sleep:.1f}시간, 6시간 미만으로 잔 날은 {short_pct:.1f}%"


def sleep_extra(df):
    """추가 분석: 사람별 평균 수면시간을 구간으로 나눠 몇 명씩인지 센다"""
    # ✋ 노션 「추가 분석 코드 붙여 넣기」의 코드를 이 아래 줄 자리에 붙여 넣는다
    # 사람마다 30일 평균 수면시간을 구한다
    per_person = df.groupby("번호")["수면시간"].mean()
    # 6시간 미만 / 6~7시간 / 7시간 이상 세 구간으로 나눈다
    group = pd.cut(per_person, bins=[0, 6, 7, 24], labels=["6시간 미만", "6~7시간", "7시간 이상"], right=False)
    # 구간마다 몇 명인지 센다 (구간 순서대로)
    counts = group.value_counts().sort_index()
    return ", ".join(f"{k} {v}명" for k, v in counts.items())
