# make_db.py - 상품 데이터베이스(shop.db) 만들기
# 실행: 이 폴더에서  python make_db.py   (수업 시작할 때 한 번)
# 다시 실행하면 상품 표를 지우고 처음 상태(상품 3개)로 되돌린다.

import sqlite3
from pathlib import Path

# 이 파일이 있는 폴더에 shop.db 를 만든다. (어느 폴더에서 실행해도 같은 곳에 생긴다)
DB_PATH = Path(__file__).parent / "shop.db"

# ① 연결: 파일이 없으면 새로 만든다
con = sqlite3.connect(DB_PATH)
# ② 커서: SQL을 보낼 손
cur = con.cursor()

# ③ 실행: 상품 표를 만든다. 1월 11일 오전에 정한 상품 엔터티의 열과 같다.
#    INTEGER PRIMARY KEY 는 번호를 비워 두면 1, 2, 3 ... 을 알아서 붙인다 (자동 증가)
cur.execute("DROP TABLE IF EXISTS product")
cur.execute("""
CREATE TABLE product (
    product_id  INTEGER PRIMARY KEY,
    category_id INTEGER NOT NULL,
    name        TEXT    NOT NULL,
    price       INTEGER NOT NULL CHECK (price > 0),
    stock_qty   INTEGER NOT NULL DEFAULT 0 CHECK (stock_qty >= 0)
)
""")

# 쇼핑몰 교안 sql/02_sample_data.sql 의 상품 3개와 같은 값
rows = [
    (1, 2, "기본 티셔츠", 19000, 100),
    (2, 3, "청바지", 49000, 50),
    (3, 2, "후드 집업", 59000, 30),
]
# ? 자리에 rows 의 값이 한 줄씩 들어간다
cur.executemany("INSERT INTO product VALUES (?, ?, ?, ?, ?)", rows)

# ④ 확정: 바꾼 내용을 파일에 저장한다
con.commit()

# 잘 들어갔는지 확인
for row in cur.execute("SELECT * FROM product"):
    print(row)

# ⑤ 닫기
con.close()
print(f"{DB_PATH.name} 를 만들었습니다")
