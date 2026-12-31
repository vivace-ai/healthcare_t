# make_powerbi_plus_data.py - 하나 더하기(미세먼지와 호흡기 외래)용 가상 호흡기 외래 건수를 만든다
# 실행: python tools/make_powerbi_plus_data.py "교재 자료 폴더/Part 04/Data/AIR_DAY_10YEARS/CSV"
# 교재의 실제 일별 대기오염 자료(2018~2023)에서 서울 하루 평균 초미세먼지를 구하고,
# 그 값에 기온 계절성과 요일 효과, 난수를 더해 가상의 "한 병원 호흡기 외래 건수"를 만든다.
# 만들어진 외래 건수는 수업용 가상 자료다. 미세먼지 값은 저장하지 않는다(교재 자료를 그대로 쓴다).

import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
src = Path(sys.argv[1])
rng = np.random.default_rng(2027)

frames = []
for f in sorted(src.glob("*.csv")):
    df = pd.read_csv(f, encoding="cp949")
    frames.append(df[["측정일시", "초미세먼지농도(㎍/㎥)"]])
air = pd.concat(frames)
air["날짜"] = pd.to_datetime(air["측정일시"].astype(str), format="%Y%m%d")
pm = air.groupby("날짜")["초미세먼지농도(㎍/㎥)"].mean().rename("pm25")   # 서울 측정소 전체 평균

out = pd.DataFrame({"날짜": pd.date_range("2018-01-01", "2023-12-31")})
out = out.join(pm, on="날짜")
out["pm25"] = out["pm25"].interpolate().bfill()
doy = out["날짜"].dt.dayofyear
season = 1 + 0.35 * np.cos(2 * np.pi * (doy - 15) / 365)                # 겨울에 많다
weekday = out["날짜"].dt.weekday.map({0: 1.35, 1: 1.05, 2: 1.0, 3: 0.95, 4: 1.0, 5: 0.6, 6: 0.0})
covid = np.where((out["날짜"] >= "2020-03-01") & (out["날짜"] < "2022-04-01"), 0.7, 1.0)   # 코로나 시기 외래 감소
# 미세먼지 효과는 당일보다 1~2일 뒤에 나타난다고 두고, 3일 이동 평균을 쓴다
pm_lag = out["pm25"].rolling(3, min_periods=1).mean()
lam = 38 * season * weekday * covid * (1 + 0.006 * (pm_lag - 20))
out["호흡기외래건수"] = rng.poisson(np.clip(lam, 0, None))
out["소아호흡기건수"] = rng.binomial(out["호흡기외래건수"], 0.32)
out["날짜"] = out["날짜"].dt.strftime("%Y-%m-%d")
dest = ROOT / "powerbi_plus" / "data" / "호흡기외래_일별_2018_2023.csv"
dest.parent.mkdir(parents=True, exist_ok=True)
out[["날짜", "호흡기외래건수", "소아호흡기건수"]].to_csv(dest, index=False, encoding="utf-8-sig")
print(dest.relative_to(ROOT), len(out), "행")
print("일별 초미세먼지와의 상관계수:", round(np.corrcoef(out["호흡기외래건수"][weekday > 0], out["pm25"][weekday > 0])[0, 1], 2))
