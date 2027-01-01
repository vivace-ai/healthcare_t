# main.py - 1월 12일 상품 API를 배포할 수 있게 고친 것
#
# 1월 12일에는 01_products_db.py 였다. 바뀐 곳은 세 군데뿐이고,
# 주소도 결과도 그대로다. 무엇이 왜 바뀌었는지는 guide.md 1교시에 있다.
#
#   ① 파일 이름: 01_products_db.py → main.py
#      배포 서버는 uvicorn main:app 처럼 파일 이름을 '파이썬 이름'으로 부른다.
#      01_products_db 는 숫자로 시작해서 파이썬 이름이 될 수 없다.
#
#   ② shop.db 를 서버가 켜질 때 스스로 만든다
#      내 컴퓨터에서는 python make_db.py 를 내가 쳤다. 배포 서버에서는
#      칠 사람이 없다. 그래서 켜질 때 없으면 만들도록 했다.
#
#   ③ GET / 를 더했다
#      배포 주소를 열면 맨 처음 보는 화면이다. 없으면 {"detail":"Not Found"} 만 뜬다.
#
# 내 컴퓨터에서 : fastapi dev main.py
# 배포 서버에서 : uvicorn main:app --host 0.0.0.0 --port $PORT

import sqlite3
from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="우리 쇼핑몰 API")

DB_PATH = Path(__file__).parent / "shop.db"


def get_conn():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con


def init_db():
    """표가 없으면 만들고, 비어 있으면 상품 3개를 넣는다.

    1월 12일 make_db.py 와 두 가지가 다르다.
      - DROP TABLE 을 하지 않는다. 있는 자료를 지우면 안 된다.
      - 이미 자료가 있으면 넣지 않는다. 안 그러면 두 번째로 켤 때 같은 번호를
        또 넣으려다 UNIQUE constraint failed 로 멈춘다.
    이렇게 '있으면 두고, 없을 때만 만든다'로 쓰는 것이 배포할 코드의 기본이다.
    """
    con = get_conn()
    con.execute("""
        CREATE TABLE IF NOT EXISTS product (
            product_id  INTEGER PRIMARY KEY,
            category_id INTEGER NOT NULL,
            name        TEXT    NOT NULL,
            price       INTEGER NOT NULL CHECK (price > 0),
            stock_qty   INTEGER NOT NULL DEFAULT 0 CHECK (stock_qty >= 0)
        )
    """)
    count = con.execute("SELECT COUNT(*) FROM product").fetchone()[0]
    if count == 0:
        con.executemany(
            "INSERT INTO product VALUES (?, ?, ?, ?, ?)",
            [
                (1, 2, "기본 티셔츠", 19000, 100),
                (2, 3, "청바지", 49000, 50),
                (3, 2, "후드 집업", 59000, 30),
            ],
        )
        con.commit()
    con.close()


# 서버가 켜질 때 한 번 돈다. 요청마다가 아니다.
init_db()


class ProductIn(BaseModel):
    category_id: int
    name: str = Field(min_length=1, max_length=200)
    price: int = Field(gt=0)
    stock_qty: int = Field(default=0, ge=0)


# GET / : 배포 주소를 열면 보이는 첫 화면
@app.get("/")
def root():
    return {
        "서비스": "우리 쇼핑몰 API",
        "설명": "디지털 바이오헬스 과정 수업용으로 올린 연습 API입니다",
        "사용법": "/docs 에서 직접 눌러 볼 수 있습니다",
        "주소": ["/products", "/products/{product_id}"],
    }


@app.get("/products")
def list_products():
    con = get_conn()
    rows = con.execute("SELECT * FROM product ORDER BY product_id").fetchall()
    con.close()
    return [dict(r) for r in rows]


@app.get("/products/{product_id}")
def get_product(product_id: int):
    con = get_conn()
    # 값은 문자열로 이어 붙이지 않고 ? 자리에 넣는다 (1월 4일에 배운 방식)
    row = con.execute(
        "SELECT * FROM product WHERE product_id = ?", (product_id,)
    ).fetchone()
    con.close()
    if row is None:
        raise HTTPException(status_code=404, detail="그런 상품이 없습니다")
    return dict(row)


@app.post("/products", status_code=201)
def add_product(item: ProductIn):
    con = get_conn()
    cur = con.execute(
        "INSERT INTO product (category_id, name, price, stock_qty) VALUES (?, ?, ?, ?)",
        (item.category_id, item.name, item.price, item.stock_qty),
    )
    con.commit()
    new_id = cur.lastrowid
    con.close()
    return {"product_id": new_id, **item.model_dump()}
