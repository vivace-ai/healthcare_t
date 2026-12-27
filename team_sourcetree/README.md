# 스마트워치 팀 리포트 (소스트리 팀 실습)

네 사람이 파일 하나씩 맡아 추가 분석 코드를 붙여 넣고, Pull Request로 main에 합칩니다.
마지막에 `report.py` 를 실행해 `완성 8 / 8` 이 나오면 성공입니다. (기본 분석 4개는 이미 완성되어 있고, 추가 분석 4개를 각자 붙여 넣습니다)

> 실행하기 전에 수업용 가상환경을 먼저 켭니다. 터미널 줄 맨 앞에 `(.venv)` 가 보이면 켜진 것입니다. `No module named 'pandas'` 오류가 나면 가상환경이 꺼져 있는지부터 확인합니다.

`report.py` 가 있는 폴더에서 터미널을 열고 실행합니다.

**Windows** (PowerShell)

```powershell
C:\healthcare\.venv\Scripts\Activate.ps1     # 가상환경을 켠다
python report.py                             # 팀 리포트를 출력한다
```

**macOS** (터미널)

```bash
source ~/healthcare/.venv/bin/activate       # 가상환경을 켠다
python3 report.py                            # 팀 리포트를 출력한다
```

## 📋 표 먼저 보기: data/watch.csv

| 열 | 뜻 | 예 |
|---|---|---|
| 번호 | 사람 번호 | W01 |
| 연령대 | 20대~60대 | 20대 |
| 날짜 | 기록한 날 | 2026-11-01 |
| 걸음수 | 하루 걸음 | 7350 |
| 수면시간 | 잔 시간(시간) | 7.7 |
| 안정심박 | 쉴 때 1분 심박 | 74 |
| 활동칼로리 | 움직여서 쓴 칼로리(kcal) | 384 |

## 파일

| 파일 | 담당 | 할 일 |
|---|---|---|
| analysis/steps.py | 팀원 A | 걸음수 요약 + 요일별 걸음 |
| analysis/sleep.py | 팀원 B | 수면 요약 + 수면 구간 |
| analysis/heart.py | 팀원 C | 심박 요약 + 연령대별 심박 |
| analysis/calorie.py | 팀장 | 활동칼로리 요약 + 1,000걸음당 칼로리 |
| report.py | 팀장 (처음 한 번) | 네 함수를 모아 출력 |
| team_rules.md | 모두 | 팀 약속, 충돌 연습 |
