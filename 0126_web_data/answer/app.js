/* ===========================================================
   app.js - 완성본 (강사용)

   학생용 start/app.js 의 주석을 그대로 두고 빈칸만 채웠다.
   =========================================================== */


/* ===========================================================
   1. 체질량지수 계산기
   =========================================================== */

const bmiButton = document.querySelector("#bmi-button");

bmiButton.addEventListener("click", function () {

  const heightCm = Number(document.querySelector("#height").value);
  const weightKg = Number(document.querySelector("#weight").value);

  const meter = heightCm / 100;
  const bmi = weightKg / (meter * meter);

  document.querySelector("#bmi-result").textContent = bmi.toFixed(1);

  // 대한비만학회 기준. 세계보건기구 기준과 숫자가 다르다
  let judge = "";
  if (bmi < 18.5) {
    judge = "저체중";
  } else if (bmi < 23) {
    judge = "정상";
  } else if (bmi < 25) {
    judge = "과체중";
  } else {
    judge = "비만";
  }

  document.querySelector("#bmi-judge").textContent = "(" + judge + ")";
});


/* ===========================================================
   2. 수검률 자료를 읽어 표와 차트 만들기
   =========================================================== */

fetch("data/checkup.json")
  .then(function (response) {
    return response.json();
  })
  .then(function (data) {

    console.log(data);

    // --- (1) 전국 수검률 ---
    document.querySelector("#nation-rate").textContent =
      "전국 수검률은 " + data.전국수검률 + "% 입니다.";


    // --- (2) 표 만들기 ---
    const tbody = document.querySelector("#rate-body");

    data.지역.forEach(function (row) {
      const tr = document.createElement("tr");

      tr.innerHTML =
        "<td>" + row.시도 + "</td>" +
        "<td>" + row.수검률 + "%</td>";

      tbody.appendChild(tr);
    });


    // --- (3) 차트 그리기 ---
    new Chart(document.querySelector("#rate-chart"), {
      type: "bar",
      data: {
        labels: data.지역.map(function (r) { return r.시도; }),
        datasets: [{
          label: "수검률(%)",
          data: data.지역.map(function (r) { return r.수검률; })
        }]
      },
      options: {
        scales: {
          y: { beginAtZero: true }
        }
      }
    });

  });


/* ===========================================================
   '혼자 더 해 보기' 예시 답안 (학생용 파일에는 없다)

   아래는 위의 (2) 표 만들기를 바꾼 것이다. 수업에서 보여 줄 때만 쓴다.

   data.지역.forEach(function (row) {
     const tr = document.createElement("tr");

     // 전국 평균보다 낮으면 class 를 붙인다
     if (row.수검률 < data.전국수검률) {
       tr.className = "below";
     }

     tr.innerHTML =
       "<td>" + row.시도 + "</td>" +
       "<td>" + row.대상인원.toLocaleString() + "</td>" +
       "<td>" + row.수검인원.toLocaleString() + "</td>" +
       "<td>" + row.수검률 + "%</td>";

     tbody.appendChild(tr);
   });

   style.css 에 이것을 더한다.
     .below { background: #fff4f4; }

   toLocaleString() 은 1359348 을 1,359,348 로 바꾼다.
   =========================================================== */
