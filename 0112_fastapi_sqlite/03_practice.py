# 03_practice.py - 혼자 해 보기 (풀이)
# 실행: fastapi dev 03_practice.py
# 1월 11일 04_practice.py 의 [1], [2]를 데이터베이스로 바꾼다.
#   [1] GET    /products?max_price=50000   WHERE price <= ?
#   [2] DELETE /products/{product_id}      DELETE FROM product WHERE product_id = ?
#   [3] PUT    /products/{product_id}/price 가격 바꾸기 (도전)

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


class ProductIn(BaseModel):
    category_id: int
    name: str = Field(min_length=1, max_length=200)
    price: int = Field(gt=0)
    stock_qty: int = Field(default=0, ge=0)


# [3]에서 받을 값: 새 가격 하나
class PriceIn(BaseModel):
    price: int = Field(gt=0)


# [1] 가격 조건 더하기
# max_price 가 없으면 전체, 있으면 WHERE price <= ? 로 고른다.
@app.get("/products")
def list_products(max_price: int | None = None):
    con = get_conn()
    if max_price is None:
        rows = con.execute("SELECT * FROM product ORDER BY product_id").fetchall()
    else:
        rows = con.execute(
            "SELECT * FROM product WHERE price <= ? ORDER BY product_id", (max_price,)
        ).fetchall()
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


# [2] 상품 지우기
# cur.rowcount 는 방금 SQL이 바꾼(지운) 줄 수다. 0이면 그런 상품이 없었다는 뜻이다.
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    con = get_conn()
    cur = con.execute("DELETE FROM product WHERE product_id = ?", (product_id,))
    con.commit()
    deleted = cur.rowcount
    con.close()
    if deleted == 0:
        raise HTTPException(status_code=404, detail="그런 상품이 없습니다")
    return {"deleted": product_id}


# [3] 가격 바꾸기 (도전)
# 주소의 번호로 상품을 고르고, 보낸 값(PriceIn)으로 UPDATE 한다. 없으면 404.
@app.put("/products/{product_id}/price")
def update_price(product_id: int, item: PriceIn):
    con = get_conn()
    cur = con.execute(
        "UPDATE product SET price = ? WHERE product_id = ?", (item.price, product_id)
    )
    con.commit()
    changed = cur.rowcount
    con.close()
    if changed == 0:
        raise HTTPException(status_code=404, detail="그런 상품이 없습니다")
    return get_product(product_id)
