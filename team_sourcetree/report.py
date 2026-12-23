# 팀 리포트: 네 사람이 만든 함수를 모아 한 번에 출력한다
# 실행: Windows  python report.py   /   Mac  python3 report.py
# 이 파일은 팀장이 처음에 한 번 올리고, 그다음에는 아무도 고치지 않습니다.
import pandas as pd

from analysis.steps import steps_summary
from analysis.sleep import sleep_summary
from analysis.heart import heart_summary
from analysis.calorie import calorie_summary

# 스마트워치 기록을 불러온다 (40명 × 30일 = 1,200줄)
df = pd.read_csv("data/watch.csv")

parts = [
    ("걸음수", steps_summary),
    ("수면", sleep_summary),
    ("심박", heart_summary),
    ("활동칼로리", calorie_summary),
]

print("=== 스마트워치 팀 리포트 ===")
done = 0
for name, func in parts:
    sentence = func(df)
    if sentence is None:
        print(f"[{name}] (아직 만드는 중)")
    else:
        print(f"[{name}] {sentence}")
        done += 1
print(f"--- 완성 {done} / {len(parts)} ---")
