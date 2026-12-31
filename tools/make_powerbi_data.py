# make_powerbi_data.py - Power BI 수업(1/14~1/15)에 쓰는 수업용 가상 자료를 만든다
# 실행: 저장소 맨 위 폴더에서  python tools/make_powerbi_data.py
# 모든 값은 난수로 만든 가상 자료다. 실제 환자·기관과 관계없다.

import random
from datetime import date, datetime, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
rng = np.random.default_rng(2026)
random.seed(2026)


def save_csv(df, path):
    """한글이 깨지지 않도록 BOM이 붙은 UTF-8로 저장한다 (Power BI와 엑셀 모두 잘 읽는다)"""
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False, encoding="utf-8-sig")
    print(f"{path.relative_to(ROOT)}  {len(df):,}행")


# ============================================================
# 1. 외래 진료 운영 자료 (1/14)
# ============================================================
D14 = ROOT / "0114_powerbi_basic" / "data"

dept = pd.DataFrame([
    # 진료과코드, 진료과명, 계열, 진료실수, 하루 평균 방문(가중치), 평균 진료분, 겨울 증가율
    ("IM", "내과", "내과계", 4, 14, 8, 1.10),
    ("CA", "순환기내과", "내과계", 2, 8, 10, 1.05),
    ("EN", "내분비내과", "내과계", 2, 7, 9, 1.00),
    ("PU", "호흡기내과", "내과계", 2, 7, 9, 1.45),
    ("OS", "정형외과", "외과계", 3, 12, 7, 0.95),
    ("GS", "외과", "외과계", 2, 5, 8, 1.00),
    ("PD", "소아청소년과", "기타", 2, 9, 6, 1.40),
    ("OB", "산부인과", "기타", 2, 5, 10, 1.00),
    ("DE", "피부과", "기타", 1, 6, 5, 0.85),
    ("OP", "안과", "기타", 2, 6, 6, 0.95),
    ("EN2", "이비인후과", "기타", 2, 8, 5, 1.35),
    ("FM", "가정의학과", "기타", 2, 6, 8, 1.05),
], columns=["진료과코드", "진료과명", "계열", "진료실수", "w", "진료분", "겨울"])
dept.loc[dept["진료과코드"] == "EN2", "진료과코드"] = "ENT"

# 환자 6,000명
N_PAT = 6000
regions = ["강남구", "서초구", "송파구", "강동구", "광진구", "성동구", "동작구", "관악구", "영등포구", "용산구", "경기 성남시", "경기 하남시"]
region_p = np.array([14, 12, 15, 9, 7, 6, 7, 6, 6, 4, 9, 5], float)
birth = rng.integers(1935, 2024, N_PAT)
age = 2025 - birth
patients = pd.DataFrame({
    "환자ID": [f"P{i:05d}" for i in range(1, N_PAT + 1)],
    "성별": rng.choice(["여", "남"], N_PAT, p=[0.54, 0.46]),
    "출생연도": birth,
    "거주지": rng.choice(regions, N_PAT, p=region_p / region_p.sum()),
    "보험유형": rng.choice(["건강보험", "의료급여", "자동차보험", "산재보험"], N_PAT, p=[0.90, 0.06, 0.03, 0.01]),
})


def age_band(a):
    if a < 10: return "0~9세"
    if a < 20: return "10대"
    if a >= 80: return "80세 이상"
    return f"{a // 10 * 10}대"


patients["연령대"] = [age_band(a) for a in age]

# 진료과마다 맞는 나이를 주로 고른다 (소아청소년과는 어린이, 순환기·내분비는 중장년)
kids = patients.index[age < 15].to_numpy()
adults = patients.index[age >= 15].to_numpy()
older = patients.index[age >= 50].to_numpy()
women_adult = patients.index[(age >= 20) & (age < 60) & (patients["성별"] == "여")].to_numpy()


def pick_patient(code):
    if code == "PD": return rng.choice(kids)
    if code in ("CA", "EN"): return rng.choice(older) if rng.random() < 0.8 else rng.choice(adults)
    if code == "OB": return rng.choice(women_adult)
    if code == "OS": return rng.choice(older) if rng.random() < 0.6 else rng.choice(adults)
    return rng.choice(adults) if rng.random() < 0.9 else rng.choice(kids)


# 2025년 진료일 (일요일 휴진, 토요일 오전만, 공휴일 휴진)
holidays = {date(2025, 1, 1), date(2025, 1, 28), date(2025, 1, 29), date(2025, 1, 30), date(2025, 3, 3),
            date(2025, 5, 5), date(2025, 5, 6), date(2025, 6, 3), date(2025, 6, 6), date(2025, 8, 15),
            date(2025, 10, 3), date(2025, 10, 6), date(2025, 10, 7), date(2025, 10, 8), date(2025, 10, 9),
            date(2025, 12, 25)}
days = [date(2025, 1, 1) + timedelta(d) for d in range(365)]
days = [d for d in days if d.weekday() != 6 and d not in holidays]

weekday_factor = {0: 1.30, 1: 1.05, 2: 1.00, 3: 0.95, 4: 1.05, 5: 0.55}
rows = []
vid = 0
seen = set()
for d in days:
    winter = d.month in (12, 1, 2)
    spring = d.month in (3, 4)
    for _, dp in dept.iterrows():
        lam = dp["w"] * weekday_factor[d.weekday()] * (dp["겨울"] if winter else 1.0)
        if spring and dp["진료과코드"] in ("ENT", "PU", "DE"):
            lam *= 1.15                                 # 봄철 알레르기
        n = rng.poisson(lam)
        last_hour = 12 if d.weekday() == 5 else 17
        for _ in range(n):
            vid += 1
            p = pick_patient(dp["진료과코드"])
            pid = patients.at[p, "환자ID"]
            # 예약 시각: 오전에 몰린다
            hour = int(rng.choice(range(9, last_hour), p=None if d.weekday() == 5 else
                                  np.array([18, 17, 14, 4, 12, 12, 11, 8], float)[:last_hour - 9] /
                                  np.array([18, 17, 14, 4, 12, 12, 11, 8], float)[:last_hour - 9].sum()))
            minute = int(rng.choice([0, 15, 30, 45]))
            resv = datetime(d.year, d.month, d.day, hour, minute)
            first = (pid, dp["진료과코드"]) not in seen
            seen.add((pid, dp["진료과코드"]))
            # 노쇼: 기본 7%, 월요일 오전·20~30대·초진에서 조금 더
            a = 2025 - patients.at[p, "출생연도"]
            ns_p = 0.06 + (0.03 if d.weekday() == 0 and hour < 12 else 0) + (0.03 if 20 <= a < 40 else 0) + (0.02 if first else 0)
            noshow = rng.random() < ns_p
            if noshow:
                rows.append((vid, pid, dp["진료과코드"], d, resv, None, None, None, "초진" if first else "재진", "Y", None))
                continue
            arrive = resv + timedelta(minutes=int(rng.normal(-8, 6)))
            # 대기 시간: 월요일·오전·진료실 적은 과일수록 길다
            base = 12 + (10 if d.weekday() == 0 else 0) + (8 if hour < 11 else 0) + 14 / dp["진료실수"]
            if winter and dp["진료과코드"] in ("PU", "PD", "ENT"):
                base += 9
            wait = max(0, int(rng.gamma(2.2, base / 2.2)))
            start = arrive + timedelta(minutes=wait)
            dur = max(2, int(rng.normal(dp["진료분"] + (4 if first else 0), 3)))
            fee = int(round((15000 + (9000 if first else 0) + dur * 900 + rng.normal(0, 4000)) / 100) * 100)
            fee = max(fee, 8000)
            rows.append((vid, pid, dp["진료과코드"], d, resv, arrive, start, dur, "초진" if first else "재진", "N", fee))

visits = pd.DataFrame(rows, columns=["vid", "환자ID", "진료과코드", "d", "resv", "arrive", "start", "dur", "방문유형", "노쇼", "fee"])
visits = visits.sort_values(["resv", "vid"]).reset_index(drop=True)
visits["방문ID"] = [f"V{i:06d}" for i in range(1, len(visits) + 1)]
# 같은 환자가 이 방문 뒤 30일 안에 같은 과에 다시 왔으면 이 방문에 Y를 표시한다
visits["재방문30일"] = "N"
for key, g in visits[visits["노쇼"] == "N"].groupby(["환자ID", "진료과코드"]):
    idx = g.index.to_list()
    ds = g["d"].to_list()
    for k in range(len(idx) - 1):
        if (ds[k + 1] - ds[k]).days <= 30:
            visits.at[idx[k], "재방문30일"] = "Y"

# 파워 쿼리 연습을 위해 원본처럼 조금 지저분하게 내보낸다
raw = pd.DataFrame({
    "방문ID": visits["방문ID"],
    "환자ID": visits["환자ID"],
    "진료과코드": visits["진료과코드"],
    "예약일시": visits["resv"].dt.strftime("%Y-%m-%d %H:%M"),          # 날짜와 시각이 한 칸에 (열 분할 연습)
    "도착시각": visits["arrive"].apply(lambda x: "" if pd.isna(x) else x.strftime("%H:%M")),
    "진료시작시각": visits["start"].apply(lambda x: "" if pd.isna(x) else x.strftime("%H:%M")),
    "진료분": visits["dur"].astype("Int64"),
    "방문유형": visits["방문유형"],
    "노쇼": visits["노쇼"],
    "재방문30일": visits["재방문30일"],
    "진료비": visits["fee"].apply(lambda x: "" if pd.isna(x) else f"{int(x):,}원"),  # "23,500원" (형식 바꾸기 연습)
})
# 대기분은 일부러 넣지 않는다. 파워 쿼리에서 진료시작시각 - 도착시각으로 직접 만든다.
save_csv(raw, D14 / "방문_2025.csv")
save_csv(patients[["환자ID", "성별", "출생연도", "연령대", "거주지", "보험유형"]], D14 / "환자.csv")
save_csv(dept[["진료과코드", "진료과명", "계열", "진료실수"]], D14 / "진료과.csv")

# ============================================================
# 2. 임상시험 모니터링 자료 (1/15) - 가상 신약 HB-101, 2형 당뇨병 3상
# ============================================================
D15 = ROOT / "0115_powerbi_advanced" / "data"
sites = pd.DataFrame([
    ("S01", "기관 A", "서울특별시", 80, date(2024, 3, 4)),
    ("S02", "기관 B", "서울특별시", 60, date(2024, 3, 18)),
    ("S03", "기관 C", "경기도", 60, date(2024, 4, 1)),
    ("S04", "기관 D", "인천광역시", 50, date(2024, 4, 15)),
    ("S05", "기관 E", "대전광역시", 45, date(2024, 5, 7)),
    ("S06", "기관 F", "대구광역시", 55, date(2024, 5, 20)),
    ("S07", "기관 G", "부산광역시", 60, date(2024, 6, 3)),
    ("S08", "기관 H", "광주광역시", 40, date(2024, 7, 1)),
], columns=["기관코드", "기관명", "시도", "목표등록수", "개시일"])
# 기관마다 등록 속도와 문제 정도를 다르게 (모니터링할 거리가 생기도록)
speed = {"S01": 1.15, "S02": 1.0, "S03": 0.9, "S04": 0.6, "S05": 0.85, "S06": 1.05, "S07": 0.95, "S08": 0.45}
deviation = {"S01": 0.05, "S02": 0.06, "S03": 0.08, "S04": 0.18, "S05": 0.07, "S06": 0.06, "S07": 0.09, "S08": 0.12}
cutoff = date(2025, 12, 31)

subj, svisits, aes = [], [], []
sid = 0
ae_id = 0
schedule = [("V1 기저", 0), ("V2 2주", 14), ("V3 4주", 28), ("V4 12주", 84), ("V5 24주", 168), ("V6 36주", 252)]
ae_terms = [("두통", 0.20), ("구역", 0.18), ("어지러움", 0.12), ("설사", 0.10), ("저혈당", 0.08), ("상기도감염", 0.14),
            ("피로", 0.10), ("관절통", 0.08)]
for _, s in sites.iterrows():
    d = s["개시일"]
    while d <= date(2025, 6, 30):
        n_screen = rng.poisson(2.2 * speed[s["기관코드"]])
        for _ in range(n_screen):
            sc_day = d + timedelta(int(rng.integers(0, 14)))
            if sc_day > date(2025, 6, 30):
                continue
            sid += 1
            subj_id = f"HB-{s['기관코드']}-{sid:04d}"
            fail = rng.random() < 0.22                        # 스크리닝 탈락
            sex = rng.choice(["여", "남"], p=[0.45, 0.55])
            age_ = int(np.clip(rng.normal(57, 9), 30, 79))
            if fail:
                subj.append((subj_id, s["기관코드"], None, sex, age_, sc_day, None, "스크리닝탈락", None, None))
                continue
            enroll = sc_day + timedelta(int(rng.integers(7, 21)))
            arm = rng.choice(["시험군", "대조군"])
            base_a1c = round(float(rng.normal(8.1, 0.6)), 1)
            drop_day, reason, status = None, None, "진행중"
            # 중도 탈락 확률: 기관 D, H가 높다
            p_drop = 0.10 + (0.08 if s["기관코드"] in ("S04", "S08") else 0)
            if rng.random() < p_drop:
                drop_day = enroll + timedelta(int(rng.integers(20, 240)))
                reason = rng.choice(["동의 철회", "이상반응", "추적 실패", "선정기준 위반"], p=[0.40, 0.25, 0.25, 0.10])
            if drop_day and drop_day <= cutoff:
                status = "중도탈락"
            elif enroll + timedelta(252) <= cutoff:
                status = "완료"
            else:
                drop_day, reason = (None, None) if not drop_day or drop_day > cutoff else (drop_day, reason)
            subj.append((subj_id, s["기관코드"], arm, sex, age_, sc_day, enroll, status,
                         drop_day if status == "중도탈락" else None, reason if status == "중도탈락" else None))
            # 방문 일정과 HbA1c (시험군이 더 많이 떨어지도록)
            for vname, off in schedule:
                planned = enroll + timedelta(off)
                if planned > cutoff or (status == "중도탈락" and planned > drop_day):
                    break
                late = rng.random() < deviation[s["기관코드"]]
                shift = int(rng.integers(8, 20)) * int(rng.choice([-1, 1])) if late else int(rng.integers(-3, 4))
                actual = planned + timedelta(shift)
                if actual > cutoff:
                    break
                window = 7 if off > 0 else 3
                weeks = off / 7
                drop = (1.1 if arm == "시험군" else 0.4) * (1 - np.exp(-weeks / 10))
                a1c = round(float(base_a1c - drop + rng.normal(0, 0.25)), 1)
                svisits.append((subj_id, vname, planned, actual, "Y" if abs(shift) <= window else "N", a1c))
            # 이상반응
            n_ae = rng.poisson(0.9 if arm == "시험군" else 0.7)
            end = min(cutoff, drop_day or cutoff, enroll + timedelta(252))
            for _ in range(n_ae):
                span = (end - enroll).days
                if span <= 0:
                    break
                ae_id += 1
                term = rng.choice([t for t, _ in ae_terms], p=np.array([p for _, p in ae_terms]) / sum(p for _, p in ae_terms))
                sev = rng.choice(["경증", "중등증", "중증"], p=[0.70, 0.25, 0.05])
                serious = "Y" if sev == "중증" and rng.random() < 0.6 else "N"
                aes.append((f"AE{ae_id:05d}", subj_id, enroll + timedelta(int(rng.integers(1, span + 1))), term, sev, serious,
                            rng.choice(["관련성 있음", "관련성 없음", "평가 불가"], p=[0.35, 0.55, 0.10])))
        d += timedelta(14)

subjects = pd.DataFrame(subj, columns=["피험자ID", "기관코드", "투여군", "성별", "나이", "스크리닝일", "등록일", "상태", "탈락일", "탈락사유"])
sv = pd.DataFrame(svisits, columns=["피험자ID", "방문차수", "예정일", "실제방문일", "허용범위내", "HbA1c"])
ae = pd.DataFrame(aes, columns=["이상반응ID", "피험자ID", "발생일", "이상반응명", "중증도", "중대이상반응", "인과관계"])
save_csv(sites, D15 / "기관.csv")
save_csv(subjects, D15 / "피험자.csv")
save_csv(sv, D15 / "임상방문.csv")
save_csv(ae, D15 / "이상반응.csv")

# 기관별 월간 보고서: 기관마다 엑셀 파일 하나 (파일 결합 연습)
rep_dir = D15 / "기관별_월간보고"
rep_dir.mkdir(parents=True, exist_ok=True)
subjects["월"] = pd.to_datetime(subjects["스크리닝일"]).dt.to_period("M").astype(str)
for code, g in subjects.groupby("기관코드"):
    m = pd.DataFrame({
        "보고월": sorted(g["월"].unique()),
    })
    m["스크리닝"] = m["보고월"].map(g.groupby("월").size())
    m["등록"] = m["보고월"].map(g[g["등록일"].notna()].groupby("월").size()).fillna(0).astype(int)
    m["스크리닝탈락"] = m["보고월"].map(g[g["상태"] == "스크리닝탈락"].groupby("월").size()).fillna(0).astype(int)
    m.insert(0, "기관코드", code)
    path = rep_dir / f"{code}_월간보고.xlsx"
    with pd.ExcelWriter(path) as w:
        m.to_excel(w, sheet_name="보고", index=False)
    print(f"{path.relative_to(ROOT)}  {len(m)}행")

# 시도별 건강검진 수검률 (12/29에 쓴 실제 공공데이터를 시도 단위로 합친 것)
ck = pd.read_csv(ROOT / "1229_public_json" / "data" / "nhis_checkup_2024.csv", encoding="cp949")
sido = ck.groupby("시도", as_index=False)[["대상인원", "수검인원"]].sum()
sido["연도"] = 2024
save_csv(sido[["연도", "시도", "대상인원", "수검인원"]], D15 / "시도별_건강검진_2024.csv")
