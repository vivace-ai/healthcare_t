# 헬스케어 데이터 분석 실습 (완성본)

김영희 강사의 헬스케어 데이터 분석 수업 자료입니다. [healthcare](https://github.com/vivace-ai/healthcare)의 노트북과 같은 순서로 코드와 실행 결과를 채워 둔 완성본입니다. 막힐 때 열어서 비교합니다.

| 날짜 | 폴더 | 내용 |
| --- | --- | --- |
| 1일차 (12월 21일) | `1221_titanic` | 판다스 기초, 타이타닉 8줄 |
| 2일차 (12월 22일) | `1222_pandas` | 열 다루기, 그룹 집계, 피벗, 표 합치기, 글자와 날짜, 종합실습 |
| 3일차 (12월 23일) | `1223_numpy` | 복습, 넘파이 배열, 고르기, 축, 브로드캐스팅, 판다스와 넘파이, 종합실습 |
| 4일차 (12월 24일) | `1224_clean_chart` | 결측치, 이상치, 선·막대·산점도 다듬기, 한 장으로 모으기, seaborn |
| 5일차 (12월 28일) | `1228_diabetes_eda` | EDA를 하는 이유, 공공데이터 받기, 그래프 읽는 법, 비율 비교, 구간, 히트맵, 종합실습(피마 당뇨병), 더하기 08 머신러닝 맛보기 |
| 6일차 (12월 29일) | `1229_public_json` | 공공데이터 잘 쓰는 법, JSON 문법, JSON 읽기와 json_normalize, 오픈API, CSV와 JSON 견주기 |
| 7일차 (12월 30일) | `1230_eda_rehearsal` | 1교시 머신러닝 보충(결정 트리·중앙값 채우기·랜덤 포레스트), 연도별 공공데이터 9개로 EDA 보고서 한 장 만들기 |
| 8일차 (1월 4일) | `0104_db_basics` | 데이터베이스란, 파이썬 sqlite3로 넣기·꺼내기·고치기·지우기, 관계형 DB, SQLite Online, 혈압 건강 수첩 프로그램 |
| 9일차 (1월 5일) | `0105_db_design` | 쇼핑몰 DB 설계 ①: 요구사항과 ERD 읽기, ERDCloud 첫 그림 (교안은 `db_design_shop`) |
| 10일차 (1월 6일) 오전 | `0106_db_concept` | 쇼핑몰 DB 설계 ②: 개념 설계, 엔터티와 관계 찾기 |
| 10~12일차 (1월 6~8일) | `0106_toy_project` | 파이썬 토이 프로젝트 기획과 발표 |
| 13일차 (1월 11일) 오전 | `0111_db_logical` | 쇼핑몰 DB 설계 ③: 기본키 정하기, M:N 풀기, 식별·비식별 관계 |
| 13일차 (1월 11일) 오후 | `0111_fastapi_shop` | 쇼핑몰 상품 API: REST, 상태 코드, FastAPI로 GET·POST 만들기 |
| 14일차 (1월 12일) 오전 | `0112_db_normal` | 쇼핑몰 DB 설계 ④: 정규화, MySQL로 JOIN·GROUP BY 맛보기 |
| 14일차 (1월 12일) 오후 | `0112_fastapi_sqlite` | 상품 API를 SQLite와 연결: SELECT·INSERT·DELETE, commit |
| 15일차 (1월 13일) 오전 | `0113_db_physical` | 쇼핑몰 DB 설계 ⑤: 자료형, 제약조건, 반정규화·인덱스, ERDCloud 완성본 |
| 15일차 (1월 13일) 오후 | `0113_ml_service` | 머신러닝 맛보기 2: 혈압 예측(회귀) 모델을 만들어 API로 내보내기 |
| 16일차 (1월 14일) | `0114_powerbi_basic` | Power BI ①: 외래 진료 운영 대시보드 (파워 쿼리, 모델링, DAX, 날짜 테이블, AI 포트폴리오) |
| 17일차 (1월 15일) | `0115_powerbi_advanced` | Power BI ②: 임상시험 모니터링 대시보드 (폴더 결합, 조건부 서식, 지도, 테마·책갈피, 게시) |
| 18일차 (1월 18일) 오전 | `0118_db_verify` | 쇼핑몰 DB 설계 ⑥: 요구사항 검증 쿼리, 점검 쿼리 깨뜨리기, 가격 스냅샷, 기본키 선택 |
| 18일차 (1월 18일) 오후 | `0118_semi_prep` | 세미 프로젝트 준비: 주제·팀 확정, 자료와 계정 준비, 기획서 초안 |
| 하나 더하기 | `powerbi_plus` | 미세먼지와 호흡기 외래, 실전편 응용, 프롬프트 전체판 |

| 폴더 | 내용 |
| --- | --- |
| `team_sourcetree` | 소스트리로 하는 팀 협업 실습 |
| `tools` | Power BI 수업용 가상 자료를 다시 만드는 파이썬 스크립트 |

다음 날짜의 폴더는 수업 전에 올립니다. 폴더 이름 앞의 네 자리는 날짜, 노트북 이름 앞의 두 자리는 교시입니다.

## 처음 받기 (한 번만)

**Windows** (PowerShell)

```powershell
cd C:/
git clone https://github.com/vivace-ai/healthcare.git
git clone https://github.com/vivace-ai/healthcare_t.git
```

**macOS** (터미널)

```bash
cd ~
git clone https://github.com/vivace-ai/healthcare.git
git clone https://github.com/vivace-ai/healthcare_t.git
```

가상환경 만들기와 도구 설치는 수업용 노션 페이지 「헬스케어 데이터 분석 실습」을 따라 합니다.

## 수업 날 아침마다

**Windows** (PowerShell)

```powershell
cd C:/healthcare
git pull
cd C:/healthcare_t
git pull
```

**macOS** (터미널)

```bash
cd ~/healthcare
git pull
cd ~/healthcare_t
git pull
```

## 자료 출처

- 4일차까지의 자료 대부분은 수업용으로 만든 가상 자료입니다.
- `titanic.csv`: [seaborn-data](https://github.com/mwaskom/seaborn-data)(BSD 라이선스)에서 열 일부를 골라 썼습니다.
- `1228_diabetes_eda/data/raw_*_2024.csv`: 국민건강보험공단, 「건강검진통계」, 2024, [KOSIS 국가통계포털](https://kosis.kr/common/meta_onedepth.jsp?vwcd=MT_OTITLE&listid=350)
- `1228_diabetes_eda/data/diabetes.csv`: [Pima Indians Diabetes Database](https://www.openml.org/search?type=data&id=37) (원자료 미국 국립당뇨병·소화기·신장질환연구소 NIDDK)
- `1229_public_json`, `1230_eda_rehearsal`의 검진 자료: 국민건강보험공단, 「일반건강검진 대상 및 수검인원 현황」, [공공데이터포털](https://www.data.go.kr/data/15072697/fileData.do)
- `1229_public_json/data/eyak_p1.json`: 식품의약품안전처, 「의약품개요정보(e약은요)」 오픈API 응답 1쪽, [공공데이터포털](https://www.data.go.kr/data/15075057/openapi.do)
