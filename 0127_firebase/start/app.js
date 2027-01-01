/* ===========================================================
   app.js - 파이어베이스에 저장하고 읽어 오기

   오늘도 서버를 띄우고 연다.
       윈도우 : cd C:/healthcare/0127_firebase/start
                python -m http.server 8000
       맥     : python3 -m http.server 8000
   브라우저에서 http://localhost:8000

   이 파일은 index.html 에서 type="module" 로 불러온다.
   그래서 맨 위에서 import 를 쓸 수 있다.
   =========================================================== */


/* -----------------------------------------------------------
   1. 파이어베이스 불러오기

   아래 두 줄의 <버전> 을 콘솔이 알려 준 번호로 바꾼다.
   콘솔에서 웹 앱을 등록하면 나오는 코드에 그 번호가 적혀 있다.
   예: .../firebasejs/10.12.0/firebase-app.js  처럼 생겼다.
   ----------------------------------------------------------- */
import { initializeApp } from "https://www.gstatic.com/firebasejs/<버전>/firebase-app.js";
import {
  getFirestore, collection, addDoc, getDocs,
  query, orderBy, serverTimestamp
} from "https://www.gstatic.com/firebasejs/<버전>/firebase-firestore.js";


/* -----------------------------------------------------------
   2. 내 프로젝트 설정값

   콘솔에서 복사한 firebaseConfig 객체를 아래에 통째로 붙여 넣는다.
   이 값은 공개되어도 되는 값이다. 어느 프로젝트인지 알려 줄 뿐이고,
   데이터를 지키는 것은 보안 규칙이다. (3교시에서 한다)
   ----------------------------------------------------------- */
const firebaseConfig = {
  // TODO (1) 여기에 콘솔이 준 설정값을 붙인다
};

const app = initializeApp(firebaseConfig);
const db = getFirestore(app);

// 컬렉션 이름. 미리 만들 필요가 없다. 첫 문서를 넣으면 생긴다
const COLLECTION = "sleep";


/* -----------------------------------------------------------
   3. 저장하기
   ----------------------------------------------------------- */
const saveButton = document.querySelector("#save-button");
const statusBox = document.querySelector("#status");

saveButton.addEventListener("click", async function () {

  // 입력값을 읽는다. 어제와 같이 Number() 로 바꾼다
  const hours = Number(document.querySelector("#hours").value);
  const memo = document.querySelector("#memo").value;

  // 보내기 전에 화면에서도 한 번 거른다.
  // 규칙이 서버에서 막아 주지만, 여기서 걸러야 사용자가 이유를 바로 안다.
  // 서버 쪽 검사가 진짜 방어이고, 이쪽은 친절이다. 둘 다 필요하다.
  if (!(hours > 0 && hours < 24)) {
    statusBox.textContent = "수면 시간은 0보다 크고 24보다 작아야 합니다.";
    return;
  }

  statusBox.textContent = "저장하는 중…";

  try {
    // TODO (2) addDoc 으로 문서 하나를 넣는다.
    //   넣을 것: hours, memo, createdAt
    //   createdAt 은 serverTimestamp() 를 쓴다.
    //   보는 사람 컴퓨터의 시계를 믿지 않고 서버 시각을 쓰려는 것이다.
    //
    //   await addDoc(collection(db, COLLECTION), { ... });

    statusBox.textContent = "저장했습니다.";
    document.querySelector("#memo").value = "";

    // 저장했으면 목록을 다시 그린다. 이 줄이 없으면 새로고침해야 보인다
    await loadAndDraw();

  } catch (error) {
    // 규칙이 막으면 여기로 온다. 메시지를 그대로 보여 주면 원인을 알기 쉽다
    console.error(error);
    statusBox.textContent = "저장하지 못했습니다: " + error.message;
  }
});


/* -----------------------------------------------------------
   4. 읽어서 표와 차트 그리기
   ----------------------------------------------------------- */
let chart = null;   // 차트를 두 번 그리면 겹치므로 들고 있다가 지운다

async function loadAndDraw() {

  // TODO (3) 아래 줄의 null 을 getDocs 호출로 바꾼다.
  //   문서를 모두 읽되 최근 것부터 오도록 정렬한다.
  //
  //     await getDocs(
  //       query(collection(db, COLLECTION), orderBy("createdAt", "desc"))
  //     )
  //
  //   orderBy 에 쓴 필드가 없는 문서는 결과에서 빠진다.
  //   그래서 저장할 때 createdAt 을 빠뜨리면 그 문서는 영영 안 보인다.
  const snapshot = null;

  // 읽은 문서를 쓰기 좋은 목록으로 바꾼다
  const rows = [];
  snapshot.forEach(function (doc) {
    const d = doc.data();
    rows.push({ hours: d.hours, memo: d.memo });
  });

  // --- 평균 ---
  // 나눌 때 0 으로 나누지 않도록 먼저 확인한다.
  // 아무도 입력하지 않았을 때 NaN 이 화면에 뜨는 것을 막는다
  const summary = document.querySelector("#summary");
  if (rows.length === 0) {
    summary.textContent = "아직 입력이 없습니다.";
  } else {
    let total = 0;
    rows.forEach(function (r) { total += r.hours; });
    const average = total / rows.length;
    summary.textContent =
      rows.length + "명, 평균 " + average.toFixed(1) + "시간";
  }

  // --- 표 ---
  const tbody = document.querySelector("#list-body");
  tbody.innerHTML = "";          // 먼저 비운다. 안 비우면 그릴 때마다 쌓인다
  rows.forEach(function (r) {
    const tr = document.createElement("tr");
    tr.innerHTML =
      "<td>" + r.hours + "시간</td>" +
      "<td>" + r.memo + "</td>";
    tbody.appendChild(tr);
  });

  // --- 차트 ---
  // 몇 시간대에 몇 명인지 세어 막대로 그린다 (4시간부터 11시간까지)
  const buckets = {};
  for (let h = 4; h <= 11; h++) { buckets[h] = 0; }
  rows.forEach(function (r) {
    const h = Math.round(r.hours);
    if (buckets[h] !== undefined) { buckets[h] += 1; }
  });

  if (chart) { chart.destroy(); }
  chart = new Chart(document.querySelector("#sleep-chart"), {
    type: "bar",
    data: {
      labels: Object.keys(buckets).map(function (h) { return h + "시간"; }),
      datasets: [{ label: "사람 수", data: Object.values(buckets) }]
    },
    options: { scales: { y: { beginAtZero: true } } }
  });
}


// 페이지를 열면 한 번 그린다
loadAndDraw();


/* ===========================================================
   혼자 더 해 보기
     - 표에 저장 시각을 함께 보여 준다
       (createdAt 은 그냥 쓰면 안 되고 .toDate() 로 바꿔야 한다)
     - 평균 말고 중앙값도 보여 준다 (12월에 배운 그 중앙값)
     - 입력이 없을 때 차트를 숨긴다
   =========================================================== */
