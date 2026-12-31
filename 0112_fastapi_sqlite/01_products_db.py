# 01_products_db.py - 상품 보기를 데이터베이스에서 (GET + SELECT)
# 먼저: python make_db.py  (shop.db 가 있어야 한다)
# 실행: fastapi dev 01_products_db.py
# 1월 11일 02_products.py 와 주소·결과는 같고, products 리스트 대신 shop.db 를 읽는다.

import sqlite3
from pathlib import Path

from fastapi import FastAPI, HTTPException

app = FastAPI(title="우리 쇼핑몰 API")

DB_PATH = Path(__file__).parent / "shop.db"


# 요청이 올 때마다 데이터베이스에 연결하는 함수
def get_conn():
    con = sqlite3.connect(DB_PATH)
    # 결과 한 줄을 row["name"] 처럼 열 이름으로 꺼낼 수 있게 한다
    con.row_factory = sqlite3.Row
    return con


# GET /products : 상품 전체 목록
@app.get("/products")
def list_products():
    con = get_conn()
    rows = con.execute("SELECT * FROM product ORDER BY product_id").fetchall()
    con.close()
    # 한 줄(Row)씩 딕셔너리로 바꿔 리스트로 돌려준다. FastAPI가 JSON으로 바꿔 보낸다.
    return [dict(r) for r in rows]


# GET /products/{product_id} : 상품 한 개
@app.get("/products/{product_id}")
def get_product(product_id: int):
    con = get_conn()
    # 값은 문자열로 이어 붙이지 않고 반드시 ? 자리에 넣는다 (1월 4일에 배운 방식)
    row = con.execute("SELECT * FROM product WHERE product_id = ?", (product_id,)).fetchone()
    con.close()
    # 찾는 줄이 없으면 fetchone() 은 None 을 돌려준다
    if row is None:
        raise HTTPException(status_code=404, detail="그런 상품이 없습니다")
    return dict(row)
