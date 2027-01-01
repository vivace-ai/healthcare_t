/* ===========================================================
   app.js - 완성본 (강사용)

   학생용 start/app.js 의 주석을 그대로 두고 TODO 세 군데만 채웠다.
   firebaseConfig 와 <버전> 은 사람마다 다르므로 비워 두었다.
   수업 당일 콘솔이 주는 버전 번호를 칠판에 적어 준다.
   =========================================================== */

import { initializeApp } from "https://www.gstatic.com/firebasejs/<버전>/firebase-app.js";
import {
  getFirestore, collection, addDoc, getDocs,
  query, orderBy, serverTimestamp
} from "https://www.gstatic.com/firebasejs/<버전>/firebase-firestore.js";


const firebaseConfig = {
  // 콘솔이 준 설정값 (사람마다 다르다)
};

const app = initializeApp(firebaseConfig);
const db = getFirestore(app);

const COLLECTION = "sleep";


/* -----------------------------------------------------------
   3. 저장하기
   ----------------------------------------------------------- */
const saveButton = document.querySelector("#save-button");
const statusBox = document.querySelector("#status");

saveButton.addEventListener("click", async function () {

  const hours = Number(document.querySelector("#hours").value);
  const memo = document.querySelector("#memo").value;

  // 화면 쪽 검사. 서버 쪽 규칙이 진짜 방어이고 이쪽은 친절이다
  if (!(hours > 0 && hours < 24)) {
    statusBox.textContent = "수면 시간은 0보다 크고 24보다 작아야 합니다.";
    return;
  }

  statusBox.textContent = "저장하는 중…";

  try {
    // TODO (2) 완성
    await addDoc(collection(db, COLLECTION), {
      hours: hours,
      memo: memo,
      createdAt: serverTimestamp()
    });

    statusBox.textContent = "저장했습니다.";
    document.querySelector("#memo").value = "";

    await loadAndDraw();

  } catch (error) {
    console.error(error);
    statusBox.textContent = "저장하지 못했습니다: " + error.message;
  }
});


/* -----------------------------------------------------------
   4. 읽어서 표와 차트 그리기
   ----------------------------------------------------------- */
let chart = null;

async function loadAndDraw() {

  // TODO (3) 완성
  const snapshot = await getDocs(
    query(collection(db, COLLECTION), orderBy("createdAt", "desc"))
  );

  const rows = [];
  snapshot.forEach(function (doc) {
    const d = doc.data();
    rows.push({ hours: d.hours, memo: d.memo });
  });

  // --- 평균 ---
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
  tbody.innerHTML = "";
  rows.forEach(function (r) {
    const tr = document.createElement("tr");
    tr.innerHTML =
      "<td>" + r.hours + "시간</td>" +
      "<td>" + r.memo + "</td>";
    tbody.appendChild(tr);
  });

  // --- 차트 ---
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


loadAndDraw();


/* ===========================================================
   '혼자 더 해 보기' 예시 답안 (학생용 파일에는 없다)

   1) 저장 시각 함께 보여 주기
      createdAt 은 그냥 쓰면 객체다. .toDate() 로 바꿔야 한다.
      그리고 serverTimestamp() 로 넣은 직후에는 아직 null 일 수 있어
      반드시 확인하고 써야 한다.

        rows.push({
          hours: d.hours,
          memo: d.memo,
          at: d.createdAt ? d.createdAt.toDate() : null
        });

        "<td>" + (r.at ? r.at.toLocaleString("ko-KR") : "-") + "</td>"

   2) 중앙값
        const sorted = rows.map(r => r.hours).sort((a, b) => a - b);
        const mid = Math.floor(sorted.length / 2);
        const median = sorted.length % 2 === 1
          ? sorted[mid]
          : (sorted[mid - 1] + sorted[mid]) / 2;

      sort 에 비교 함수를 넣지 않으면 글자 순서로 정렬된다.
      10 이 9 보다 앞에 온다. 12월에 판다스에서는 겪지 않던 함정이다.

   3) 입력이 없을 때 차트 숨기기
        document.querySelector("#sleep-chart").style.display =
          rows.length === 0 ? "none" : "block";
   =========================================================== */
