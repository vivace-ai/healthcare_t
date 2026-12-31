# note_v3.py — 혈압 건강 수첩 3단계: AI에게 부탁해 "평균 보기" 메뉴를 더했다
# 실행: 터미널에서  python note_v3.py   (끄고 다시 켜도 기록이 남는다)
import sqlite3

DB = "note.db"   # 이 폴더에 생기는 데이터베이스 파일


def setup():
    """처음 한 번: 표가 없으면 만든다"""
    con = sqlite3.connect(DB)
    con.execute("""
        CREATE TABLE IF NOT EXISTS 혈압기록 (
            기록번호 INTEGER PRIMARY KEY AUTOINCREMENT,   -- 1, 2, 3 ... 자동으로 매겨진다
            날짜     TEXT    NOT NULL,
            수축기   INTEGER NOT NULL,
            이완기   INTEGER NOT NULL
        )""")
    con.commit()
    con.close()


def add_record():
    """입력받은 기록을 표에 한 줄 넣는다 (INSERT)"""
    day = input("날짜 (예: 2027-01-05): ")
    sys_bp = int(input("수축기 혈압 (위 숫자): "))
    dia_bp = int(input("이완기 혈압 (아래 숫자): "))
    con = sqlite3.connect(DB)
    con.execute("INSERT INTO 혈압기록 (날짜, 수축기, 이완기) VALUES (?, ?, ?)",
                (day, sys_bp, dia_bp))                 # 값은 ? 자리에 따로 넘긴다
    con.commit()                                      # 확정해야 파일에 남는다
    con.close()
    print("저장했습니다.")


def show_records():
    """표의 기록을 날짜 순서로 꺼내 보여 준다 (SELECT)"""
    con = sqlite3.connect(DB)
    rows = con.execute("SELECT 날짜, 수축기, 이완기 FROM 혈압기록 ORDER BY 날짜").fetchall()
    con.close()
    if not rows:
        print("아직 기록이 없습니다.")
        return
    for day, s, d in rows:                            # 한 줄 = (날짜, 수축기, 이완기) 튜플
        print(f"{day}  {s}/{d} mmHg")


def show_average():
    """가장 최근 7개 기록의 평균 혈압을 보여 준다 (AI에게 부탁해 받은 뒤 확인하고 고친 함수)"""
    con = sqlite3.connect(DB)
    row = con.execute("""
        SELECT COUNT(*), ROUND(AVG(수축기), 1), ROUND(AVG(이완기), 1)
        FROM (SELECT 수축기, 이완기 FROM 혈압기록
              ORDER BY 날짜 DESC LIMIT 7)          -- 최근 7개만 고른 뒤 평균
    """).fetchone()
    con.close()
    n, s_avg, d_avg = row
    if n == 0:                                        # 기록이 없으면 AVG는 None이 된다
        print("아직 기록이 없습니다.")
        return
    print(f"최근 {n}개 기록의 평균: {s_avg}/{d_avg} mmHg")


def main():
    setup()
    while True:
        print("\n[혈압 건강 수첩]  1 기록하기  2 보기  3 평균  0 끝내기")
        choice = input("번호: ")
        if choice == "1":
            add_record()
        elif choice == "2":
            show_records()
        elif choice == "3":
            show_average()
        elif choice == "0":
            print("끝냅니다.")
            break
        else:
            print("0, 1, 2, 3 가운데 하나를 고르세요.")


if __name__ == "__main__":
    main()
