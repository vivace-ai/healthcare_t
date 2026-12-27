# 헬스케어 데이터 분석 실습 (완성본)

김영희 강사의 헬스케어 데이터 분석 수업 자료입니다. [healthcare](https://github.com/vivace-ai/healthcare)의 노트북과 같은 순서로 코드와 실행 결과를 채워 둔 완성본입니다. 막힐 때 열어서 비교합니다.

| 날짜 | 폴더 | 내용 |
| --- | --- | --- |
| 1일차 (12월 21일) | `1221_titanic` | 판다스 기초, 타이타닉 8줄 |
| 2일차 (12월 22일) | `1222_pandas` | 열 다루기, 그룹 집계, 피벗, 표 합치기, 글자와 날짜, 종합실습 |
| 3일차 (12월 23일) | `1223_numpy` | 복습, 넘파이 배열, 고르기, 축, 브로드캐스팅, 판다스와 넘파이, 종합실습 |
| 4일차 (12월 24일) | `1224_clean_chart` | 결측치, 이상치, 선·막대·산점도 다듬기, 한 장으로 모으기, seaborn |
| 5일차 (12월 28일) | `1228_diabetes_eda` | EDA를 하는 이유, 공공데이터 받기, 그래프 읽는 법, 비율 비교, 구간, 히트맵, 종합실습(피마 당뇨병) |

| 폴더 | 내용 |
| --- | --- |
| `team_sourcetree` | 소스트리로 하는 팀 협업 실습 |

다음 날짜의 폴더는 수업 전에 올립니다. 폴더 이름 앞의 네 자리는 날짜, 노트북 이름 앞의 두 자리는 교시입니다.

## 처음 받기 (한 번만)

**Windows** (PowerShell)

```powershell
cd C:\                                                         # C 드라이브로 간다
git clone https://github.com/vivace-ai/healthcare.git          # C:\healthcare 가 생긴다
git clone https://github.com/vivace-ai/healthcare_t.git        # C:\healthcare_t 가 생긴다
```

**macOS** (터미널)

```bash
cd ~                                                           # 내 사용자 폴더로 간다
git clone https://github.com/vivace-ai/healthcare.git          # ~/healthcare 가 생긴다
git clone https://github.com/vivace-ai/healthcare_t.git        # ~/healthcare_t 가 생긴다
```

가상환경 만들기와 도구 설치는 수업용 노션 페이지 「헬스케어 데이터 분석 실습」을 따라 합니다.

## 수업 날 아침마다

**Windows** (PowerShell)

```powershell
cd C:\healthcare; git pull                                     # 새 날짜 폴더를 받는다
cd C:\healthcare_t; git pull                                   # 완성본도 받는다
```

**macOS** (터미널)

```bash
cd ~/healthcare && git pull                                    # 새 날짜 폴더를 받는다
cd ~/healthcare_t && git pull                                  # 완성본도 받는다
```

## 자료 출처

- 4일차까지의 자료 대부분은 수업용으로 만든 가상 자료입니다.
- `titanic.csv`: [seaborn-data](https://github.com/mwaskom/seaborn-data)(BSD 라이선스)에서 열 일부를 골라 썼습니다.
- `1228_diabetes_eda/data/raw_*_2024.csv`: 국민건강보험공단, 「건강검진통계」, 2024, [KOSIS 국가통계포털](https://kosis.kr/common/meta_onedepth.jsp?vwcd=MT_OTITLE&listid=350)
- `1228_diabetes_eda/data/diabetes.csv`: [Pima Indians Diabetes Database](https://www.kaggle.com/datasets/uciml/pima-indians-diabetes-database) (원자료 미국 국립당뇨병·소화기·신장질환연구소 NIDDK)
