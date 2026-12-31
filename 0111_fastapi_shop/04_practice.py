# 04_practice.py - 혼자 해 보기 (풀이)
# 실행: fastapi dev 04_practice.py
# 03_add_product.py 에 주소 세 개를 더한다.
#   [1] GET    /products?max_price=50000   가격이 그 값 이하인 상품만
#   [2] DELETE /products/{product_id}      상품 지우기, 없으면 404
#   [3] GET    /categories                 카테고리 목록 (도전)

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="우리 쇼핑몰 API")

products = [
    {"product_id": 1, "category_id": 2, "name": "기본 티셔츠", "price": 19000, "stock_qty": 100},
    {"product_id": 2, "category_id": 3, "name": "청바지", "price": 49000, "stock_qty": 50},
    {"product_id": 3, "category_id": 2, "name": "후드 집업", "price": 59000, "stock_qty": 30},
]

# [3]에서 쓸 카테고리. parent_id가 None이면 맨 위 카테고리다. (1/6 자기 자신을 참조하는 관계)
categories = [
    {"category_id": 1, "parent_id": None, "name": "의류"},
    {"category_id": 2, "parent_id": 1, "name": "상의"},
    {"category_id": 3, "parent_id": 1, "name": "하의"},
]


class ProductIn(BaseModel):
    category_id: int
    name: str = Field(min_length=1, max_length=200)
    price: int = Field(gt=0)
    stock_qty: int = Field(default=0, ge=0)


# [1] 상품 목록에 가격 조건 더하기
# 함수 매개변수에 주소의 {} 에 없는 이름을 적으면 ? 뒤에 오는 값(쿼리 매개변수)이 된다.
# = None 을 붙이면 안 보내도 되는 값이 된다. 안 보내면 전체 목록을 돌려준다.
@app.get("/products")
def list_products(max_price: int | None = None):
    if max_price is None:
        return products
    # 가격이 max_price 이하인 상품만 골라 새 리스트를 만든다.
    return [p for p in products if p["price"] <= max_price]


@app.get("/products/{product_id}")
def get_product(product_id: int):
    for p in products:
        if p["product_id"] == product_id:
            return p
    raise HTTPException(status_code=404, detail="그런 상품이 없습니다")


@app.post("/products", status_code=201)
def add_product(item: ProductIn):
    new_id = max((p["product_id"] for p in products), default=0) + 1
    new_product = {"product_id": new_id, **item.model_dump()}
    products.append(new_product)
    return new_product


# [2] 상품 지우기
# 찾는 방법은 get_product 와 같다. 찾으면 리스트에서 빼고, 지운 상품을 돌려준다.
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for p in products:
        if p["product_id"] == product_id:
            products.remove(p)
            return {"deleted": p}
    raise HTTPException(status_code=404, detail="그런 상품이 없습니다")


# [3] 카테고리 목록 (도전)
@app.get("/categories")
def list_categories():
    return categories


# [3] 더 해 볼 사람: 카테고리 하나의 상품만
@app.get("/categories/{category_id}/products")
def list_category_products(category_id: int):
    # 없는 카테고리 번호면 404
    if not any(c["category_id"] == category_id for c in categories):
        raise HTTPException(status_code=404, detail="그런 카테고리가 없습니다")
    return [p for p in products if p["category_id"] == category_id]
