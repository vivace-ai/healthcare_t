# 24일차 (1월 26일) 배포하기 ②: 움직이게 만들고 내 데이터 붙이기

| 파일 | 내용 |
|---|---|
| `guide.md` | 오늘 수업 안내: 자바스크립트와 DOM, 체질량지수 계산기, 작은 서버 띄우기, JSON 읽기, 차트 |
| `practice.md` | 실습지: 계산기, 표와 차트, 올리기, 확인 문제 |
| `start/index.html` | 오늘 쓸 뼈대. 각 요소의 `id`를 보고 `app.js`에서 찾는다 |
| `start/app.js` | 오늘 채울 파일. 빈칸 다섯 군데 |
| `start/style.css` | 어제 것에 입력칸·버튼·차트 꾸밈을 더한 것 |
| `start/data/checkup.json` | 2024년 시도별 건강검진 수검률 |
| `answer/app.js` | 강사용 완성본 |
| `practice_answers.md` | 강사용 풀이와 진행 메모 |

어제 만든 페이지는 읽기만 됩니다. 오늘은 누르면 반응하게 만들고, 분석 결과를 표와 차트로 올립니다.

**오늘 꼭 짚는 것:** `index.html`을 더블클릭해서 열면 `fetch`가 막힙니다. `python -m http.server 8000`으로 띄우고 `http://localhost:8000`으로 엽니다. 어제 배운 localhost를 오늘은 직접 띄워 보는 셈입니다.

자료 출처: 국민건강보험공단 일반건강검진 대상 및 수검인원 현황 ([공공데이터포털](https://www.data.go.kr/data/15072697/fileData.do)). 12월 30일 리허설에서 쓴 것과 같은 자료입니다.
