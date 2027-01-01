# 24일차 (1월 26일) 배포하기 ②: 움직이게 만들고 내 데이터 붙이기

어제 만든 페이지는 **읽기만** 됩니다. 오늘은 누르면 반응하게 만들고, 내가 분석한 결과를 표와 차트로 올립니다.

| 교시 | 시간 | 이론 / 실습 | 할 일 |
|---|---|---|---|
| 1 | 09:30~10:30 | 이론 | 자바스크립트가 하는 일, 브라우저가 HTML을 다루는 방식 |
| 2 | 10:30~11:30 | 실습 | 버튼과 입력칸 — 체질량지수 계산기 |
| 3 | 11:30~12:30 | 실습 | **내 컴퓨터에 작은 서버 띄우고** JSON 읽어 표 그리기 |
| 4 | 12:30~13:30 | 실습 | 차트 그리기, 어제 주소에 올리기 |
| 오후 | 14:30~18:30 | 실습 | 내 분석 자료로 바꾸기, 마무리 |

실습지: `practice.md` · 시작 파일: `start/`

---

## 1교시. 이론: 자바스크립트가 하는 일

### 셋의 역할

| | 맡는 것 | 어제 |
|---|---|---|
| HTML | 무엇이 있는지 | 제목, 목록, 표 |
| CSS | 어떻게 보이는지 | 색, 여백, 테두리 |
| **자바스크립트** | **무슨 일이 일어나는지** | (어제는 없었다) |

어제 페이지는 파일에 적힌 그대로 보여 주고 끝입니다. 버튼을 눌러도, 값을 넣어도 아무 일이 없습니다. 자바스크립트가 그 "아무 일"을 만듭니다.

### 브라우저는 HTML을 나무로 만든다

브라우저는 HTML 파일을 읽어 **나무 모양의 구조**로 바꿔 메모리에 들고 있습니다. 화면에 보이는 것은 그 구조를 그린 결과입니다.

```
html
 └ body
    ├ header
    │   ├ h1      "김하나 · 헬스케어 데이터 분석"
    │   └ p       "종합병원 간호 5년…"
    └ section.card
        ├ h2      "배운 것"
        └ ul ...
```

자바스크립트는 **이 나무를 고칩니다.** 파일을 고치는 것이 아닙니다. 그래서 새로고침하면 원래대로 돌아옵니다.

> **용어 | DOM (Document Object Model)**
>
> 브라우저가 HTML을 읽어 만든 나무 구조. 자바스크립트가 화면을 바꾼다는 것은 이 나무의 가지를 고친다는 뜻이다.

### 오늘 쓸 것 세 가지

| 하는 일 | 쓰는 것 |
|---|---|
| 가지 하나 고르기 | `document.querySelector("#result")` |
| 글자 바꾸기 | `요소.textContent = "바뀐 글자"` |
| 눌렀을 때 실행하기 | `요소.addEventListener("click", 함수)` |

`querySelector` 안에 쓰는 것은 **어제 CSS에서 쓴 선택자와 같습니다.** `#result`는 아이디, `.card`는 클래스, `h1`은 태그입니다. CSS에서 "어디를 꾸밀까"로 쓰던 것을 여기서는 "어디를 고칠까"로 씁니다.

> **용어 | 이벤트**
>
> 사용자가 일으키는 일. 클릭, 입력, 스크롤 같은 것. `addEventListener`는 "이 일이 일어나면 이 함수를 실행해 줘"라고 예약해 두는 것이다.

---

## 2교시. 실습: 버튼과 입력칸

### 체질량지수 계산기

키와 몸무게를 넣으면 체질량지수를 알려 주는 것을 만듭니다. 12월 28일 건강검진 EDA에서 다룬 그 지표입니다.

```
체질량지수 = 몸무게(kg) ÷ 키(m)의 제곱
```

`start/index.html`에 입력칸 두 개와 버튼, 결과를 보여 줄 자리가 있습니다. `start/app.js`를 채웁니다.

### 실행되는 순서

```js
// 1. 버튼을 고른다
const button = document.querySelector("#bmi-button");

// 2. 눌렀을 때 할 일을 예약한다
button.addEventListener("click", function () {
  // 3. 입력칸의 값을 읽는다 (읽으면 항상 글자다)
  const heightCm = Number(document.querySelector("#height").value);
  const weightKg = Number(document.querySelector("#weight").value);

  // 4. 계산한다
  const meter = heightCm / 100;
  const bmi = weightKg / (meter * meter);

  // 5. 결과 자리에 쓴다
  document.querySelector("#bmi-result").textContent = bmi.toFixed(1);
});
```

**3번의 `Number()`가 중요합니다.** 입력칸에서 읽은 값은 숫자처럼 보여도 **글자**입니다. `Number()`로 바꾸지 않으면 `"170" / 100`은 되지만 `"70" + 1`은 `71`이 아니라 `"701"`이 됩니다. 더하기는 글자를 이어 붙이는 데도 쓰이기 때문입니다.

판다스에서 `astype(int)`를 하던 것과 같은 일입니다. 들어온 값이 무슨 형인지 확인하는 버릇이 여기서도 그대로 필요합니다.

### 혼자 해 보기

`practice.md` **실습 1**을 보고 `app.js`의 1번 칸을 채웁니다. 판정 문구까지 붙이면 더 좋습니다.

---

## 3교시. 실습: 내 자료를 읽어 표로

### 먼저, 작은 서버를 띄운다

오늘부터는 **`index.html`을 더블클릭해서 열면 안 됩니다.** 왜 그런지가 오늘 가장 중요한 이야기입니다.

더블클릭으로 열면 주소창이 이렇게 됩니다.

```
file:///C:/healthcare/0126_web_data/start/index.html
```

`file://`은 "내 컴퓨터의 파일"이라는 뜻입니다. 이 상태에서 자바스크립트가 다른 파일(`data/checkup.json`)을 읽으려 하면 **브라우저가 막습니다.** 웹 페이지가 내 컴퓨터 안의 파일을 마음대로 읽게 두면, 나쁜 마음을 먹은 페이지가 내 문서를 읽어 갈 수 있기 때문입니다.

그래서 `http://`로 열어야 합니다. 파이썬에 작은 서버가 들어 있습니다.

**윈도우 (PowerShell)**

```powershell
cd C:/healthcare/0126_web_data/start
python -m http.server 8000
```

**맥 (터미널)**

```bash
cd ~/healthcare/0126_web_data/start
python3 -m http.server 8000
```

그리고 브라우저에서 `http://localhost:8000`을 엽니다.

> 어제 "localhost는 남에게 보낼 수 없는 주소"라고 배웠습니다. 오늘은 그 localhost를 **내가 직접 띄웁니다.** 내 컴퓨터가 잠깐 서버가 되는 것이고, 그래서 나한테만 보입니다. 어제 배운 것과 오늘 하는 것이 같은 이야기입니다.

끌 때는 그 창에서 `Ctrl + C`를 누릅니다.

### JSON 읽기

`start/data/checkup.json`에 2024년 시도별 건강검진 수검률이 들어 있습니다. 12월 30일에 다룬 그 자료입니다.

```js
fetch("data/checkup.json")              // 1. 파일을 달라고 요청한다
  .then(function (response) {
    return response.json();             // 2. 받은 것을 JSON으로 푼다
  })
  .then(function (data) {
    // 3. 여기서 data 를 쓴다
    console.log(data);
  });
```

`fetch`는 **시간이 걸리는 일**입니다. 파일을 받아 오는 동안 브라우저가 멈춰 있으면 안 되니, "받으면 그때 이걸 해 줘"를 `.then`으로 예약합니다. 12월 29일에 파이썬으로 e약은요 API를 부를 때와 같은 일인데, 자바스크립트는 기다리지 않고 넘어간다는 점이 다릅니다.

`console.log`로 찍은 것은 브라우저에서 `F12`를 누르고 **Console** 탭에서 봅니다. 파이썬의 `print`와 같습니다. **오늘 막히면 거의 다 여기서 답이 나옵니다.**

### 표 그리기

받은 자료를 반복문으로 돌면서 행을 만듭니다.

```js
const tbody = document.querySelector("#rate-body");

data.지역.forEach(function (row) {
  const tr = document.createElement("tr");
  tr.innerHTML =
    "<td>" + row.시도 + "</td>" +
    "<td>" + row.수검률 + "%</td>";
  tbody.appendChild(tr);
});
```

판다스의 `for _, row in df.iterrows()`와 같은 모양입니다. 한 줄씩 돌면서 행을 만들어 붙입니다.

### 혼자 해 보기

`practice.md` **실습 2**를 보고 `app.js`의 2번 칸을 채웁니다.

---

## 4교시. 실습: 차트 그리고 올리기

### 차트 라이브러리 불러오기

차트를 직접 그리려면 선과 글자를 일일이 계산해야 합니다. 남이 만들어 둔 것을 씁니다. `index.html`에 이 한 줄이 이미 들어 있습니다.

```html
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
```

이렇게 인터넷에서 바로 가져다 쓰는 방식을 **CDN**이라고 합니다. 내려받아 설치할 필요가 없습니다. 대신 인터넷이 끊기면 차트가 안 그려집니다.

### 막대 차트

```js
new Chart(document.querySelector("#rate-chart"), {
  type: "bar",
  data: {
    labels: data.지역.map(function (r) { return r.시도; }),
    datasets: [{
      label: "수검률(%)",
      data: data.지역.map(function (r) { return r.수검률; })
    }]
  }
});
```

`map`은 판다스의 `df["수검률"].tolist()`와 같습니다. 각 줄에서 값 하나씩을 뽑아 새 목록을 만듭니다.

### 올리기

어제 만든 저장소에 오늘 파일을 더합니다.

| 올릴 것 | |
|---|---|
| `index.html` | 오늘 것으로 바꾸거나, 오늘 추가한 부분을 어제 파일에 붙인다 |
| `app.js` | 새로 |
| `data/checkup.json` | 새로. **폴더째** 올린다 |
| `style.css` | 어제 것 그대로 |

2~3분 뒤 어제 주소를 열어 보면 차트가 있습니다.

### 막히면

| 증상 | 원인과 해결 |
|---|---|
| 표도 차트도 안 나온다 | `F12` → Console 탭을 먼저 본다. 빨간 글씨가 답을 알려 준다 |
| Console에 CORS 또는 `file://` 관련 오류 | 더블클릭으로 열었다. `python -m http.server`로 띄우고 `http://localhost:8000`으로 연다 |
| `404 data/checkup.json` | `data` 폴더가 `index.html`과 같은 자리에 있는지 확인. 서버를 `start` 폴더에서 띄웠는지도 |
| `Cannot read properties of null` | `querySelector`가 못 찾았다. HTML의 `id`와 자바스크립트에 쓴 이름이 같은지 본다 |
| 계산 결과가 `701` 같은 이상한 수 | `Number()`를 안 썼다. 글자끼리 이어 붙은 것이다 |
| 깃허브에 올렸는데 차트만 안 나온다 | 주소가 `http://`가 아니라 `https://`인지 확인. CDN 주소의 `https`를 지우지 않았는지 |

---

## 오늘 남는 것

- 누르면 계산되는 체질량지수 계산기
- 2024년 시도별 수검률 표와 막대 차트
- 그것이 올라간 **어제 그 주소**

오후에는 `checkup.json`을 **내 분석 결과로 바꿔** 봅니다. 12월 28일이나 30일에 뽑은 표를 JSON으로 저장해 같은 자리에 넣으면, 같은 코드가 내 자료를 그립니다. 자료만 바꿔도 화면이 바뀌는 것, 이것이 오늘 만든 구조의 쓸모입니다.

내일은 **남이 내 페이지에 무언가를 입력하고 그것이 저장되는** 것을 만듭니다. 거기서부터는 파일만으로 안 되고 데이터베이스가 필요합니다.
