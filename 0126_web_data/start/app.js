/* ===========================================================
   app.js - 오늘 채울 파일

   이 파일을 열기 전에 서버부터 띄운다.
       윈도우 : cd C:/healthcare/0126_web_data/start
                python -m http.server 8000
       맥     : cd ~/healthcare/0126_web_data/start
                python3 -m http.server 8000
   그리고 브라우저에서 http://localhost:8000 을 연다.

   index.html 을 더블클릭해서 열면 2번 칸의 fetch 가 막힌다.
   주소창이 file:// 로 시작하면 잘못 연 것이다.

   막히면 F12 를 눌러 Console 탭을 본다. 빨간 글씨가 거의 다 알려 준다.

   아래 TODO 자리에는 0 이나 빈 값을 넣어 두었다. 자바스크립트는 문법이 어긋난 곳이
   한 군데라도 있으면 그 파일 전체가 실행되지 않기 때문이다. 노트북처럼 셀 단위로
   돌지 않는다. 그래서 아직 안 채운 칸이 있어도 나머지는 일단 돌아가게 해 두었다.
   =========================================================== */


/* ===========================================================
   1. 체질량지수 계산기
   =========================================================== */

// (1) 버튼을 고른다. querySelector 안에 쓰는 것은 CSS 선택자와 같다.
//     아이디는 앞에 # 을 붙인다.
const bmiButton = document.querySelector("#bmi-button");

// (2) 버튼을 눌렀을 때 할 일을 예약한다.
bmiButton.addEventListener("click", function () {

  // (3) 입력칸의 값을 읽는다.
  //     .value 로 읽은 것은 숫자처럼 보여도 글자다.
  //     Number() 로 바꾸지 않으면 더하기가 글자 이어 붙이기가 되어 버린다.
  //     판다스에서 astype(int) 하던 것과 같은 일이다.
  const heightCm = Number(document.querySelector("#height").value);
  // TODO (1) 몸무게를 위와 같은 방법으로 읽는다. 지금은 0 이라 결과가 0 으로 나온다
  const weightKg = 0;

  // (4) 계산한다. 키는 cm 로 들어오니 m 로 바꾼 뒤 제곱한다.
  const meter = heightCm / 100;
  // TODO (2) 몸무게 나누기 (미터 곱하기 미터)
  const bmi = 0;

  // (5) 결과 자리에 쓴다. toFixed(1) 은 소수점 한 자리까지 남긴다.
  document.querySelector("#bmi-result").textContent = bmi.toFixed(1);

  // (6) 판정 문구를 붙인다.
  //     기준: 18.5 미만 저체중 / 23 미만 정상 / 25 미만 과체중 / 그 이상 비만
  //     (대한비만학회 기준. 세계보건기구 기준과 숫자가 다르다)
  //     if / else if / else 로 네 갈래를 만든다.
  let judge = "";
  if (bmi < 18.5) {
    judge = "저체중";
  }
  // TODO (3) 나머지 세 갈래를 만든다 (else if / else)

  document.querySelector("#bmi-judge").textContent = "(" + judge + ")";
});


/* ===========================================================
   2. 수검률 자료를 읽어 표와 차트 만들기
   =========================================================== */

// fetch 는 파일을 받아 오는 데 시간이 걸린다.
// 그래서 "받으면 그때 이걸 해 줘" 를 .then 으로 예약한다.
fetch("data/checkup.json")
  .then(function (response) {
    // 받은 응답을 JSON 으로 푼다
    return response.json();
  })
  .then(function (data) {

    // 자료가 어떻게 생겼는지 먼저 본다. F12 → Console 탭에서 확인.
    // 파이썬의 print 와 같다. 이 줄을 지우지 말고 한 번은 꼭 본다.
    console.log(data);

    // --- (1) 전국 수검률을 문장으로 ---
    // data.전국수검률 에 숫자가 들어 있다.
    document.querySelector("#nation-rate").textContent =
      "전국 수검률은 " + data.전국수검률 + "% 입니다.";


    // --- (2) 표 만들기 ---
    // data.지역 은 시도 하나가 객체 하나인 목록이다.
    // 각 객체에는 시도, 대상인원, 수검인원, 수검률 이 들어 있다.
    const tbody = document.querySelector("#rate-body");

    data.지역.forEach(function (row) {
      // 행 하나를 새로 만든다
      const tr = document.createElement("tr");

      // 그 안에 칸 두 개를 넣는다.
      // 여기에 시도 이름과 수검률을 td 로 넣는다.
      // TODO (4) 시도 이름과 수검률을 td 로 넣는다
      tr.innerHTML = "";

      // 만든 행을 표에 붙인다
      tbody.appendChild(tr);
    });


    // --- (3) 차트 그리기 ---
    // map 은 목록의 각 항목에서 값 하나씩을 뽑아 새 목록을 만든다.
    // 판다스의 df["수검률"].tolist() 와 같다.
    new Chart(document.querySelector("#rate-chart"), {
      type: "bar",
      data: {
        // 가로축에 쓸 시도 이름 목록
        labels: data.지역.map(function (r) { return r.시도; }),
        datasets: [{
          label: "수검률(%)",
          // TODO (5) 수검률 목록을 위와 같은 방법으로 만든다
          data: []
        }]
      },
      options: {
        scales: {
          // 막대 차트에서 세로축을 0 부터 시작하지 않으면
          // 작은 차이가 크게 보여 읽는 사람이 오해한다.
          y: { beginAtZero: true }
        }
      }
    });

  });


/* ===========================================================
   혼자 더 해 보기 (시간이 남으면)
     - 표에 대상인원과 수검인원 칸을 더한다
     - 수검률이 전국 평균보다 낮은 시도의 행에만 다른 색을 준다
       (tr 에 class 를 붙이고 style.css 에서 꾸민다)
     - 차트 type 을 "bar" 에서 "line" 으로 바꿔 보고, 이 자료에
       선 그래프가 맞는지 생각해 본다 (시도는 순서가 없는 범주다)
   =========================================================== */
