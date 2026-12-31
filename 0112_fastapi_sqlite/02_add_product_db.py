# 02_add_product_db.py - 상품 등록을 데이터베이스에 (POST + INSERT)
# 실행: fastapi dev 02_add_product_db.py
# 확인: /docs 에서 상품을 등록한 뒤 서버를 껐다 켜도 남아 있는지 본다.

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


# 등록할 때 받을 값의 모양 (1월 11일과 같다)
class ProductIn(BaseModel):
    category_id: int
    name: str = Field(min_length=1, max_length=200)
    price: int = Field(gt=0)
    stock_qty: int = Field(default=0, ge=0)


@app.get("/products")
def list_products():
    con = get_conn()
    rows = con.execute("SELECT * FROM product ORDER BY product_id").fetchall()
    con.close()
    return [dict(r) for r in rows]


@app.get("/products/{product_id}")
def get_product(product_id: int):
    con = get_conn()
    row = con.execute("SELECT * FROM product WHERE product_id = ?", (product_id,)).fetchone()
    con.close()
    if row is None:
        raise HTTPException(status_code=404, detail="그런 상품이 없습니다")
    return dict(row)


# POST /products : 새 상품 등록
@app.post("/products", status_code=201)
def add_product(item: ProductIn):
    con = get_conn()
    # 번호(product_id)는 적지 않는다. 데이터베이스가 다음 번호를 붙여 준다.
    cur = con.execute(
        "INSERT INTO product (category_id, name, price, stock_qty) VALUES (?, ?, ?, ?)",
        (item.category_id, item.name, item.price, item.stock_qty),
    )
    con.commit()                 # 꼭 확정해야 파일에 남는다
    new_id = cur.lastrowid       # 방금 붙은 번호
    con.close()
    return {"product_id": new_id, **item.model_dump()}
