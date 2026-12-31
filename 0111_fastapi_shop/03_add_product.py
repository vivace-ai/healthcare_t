# 03_add_product.py - 상품 등록하기 (POST)
# 실행: fastapi dev 03_add_product.py
# 확인: /docs 에서 POST /products → Try it out → 값 고치고 Execute

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="우리 쇼핑몰 API")

products = [
    {"product_id": 1, "category_id": 2, "name": "기본 티셔츠", "price": 19000, "stock_qty": 100},
    {"product_id": 2, "category_id": 3, "name": "청바지", "price": 49000, "stock_qty": 50},
    {"product_id": 3, "category_id": 2, "name": "후드 집업", "price": 59000, "stock_qty": 30},
]


# 등록할 때 받을 값의 모양을 클래스로 적는다. (오전에 그린 상품 엔터티의 열과 같다)
# product_id는 받지 않는다. 데이터베이스의 자동 증가처럼 서버가 붙여 준다.
class ProductIn(BaseModel):
    category_id: int
    name: str = Field(min_length=1, max_length=200)  # 빈 이름 금지, 200자까지 (VARCHAR(200))
    price: int = Field(gt=0)                         # 0보다 커야 한다
    stock_qty: int = Field(default=0, ge=0)          # 0 이상, 안 보내면 0


@app.get("/products")
def list_products():
    return products


@app.get("/products/{product_id}")
def get_product(product_id: int):
    for p in products:
        if p["product_id"] == product_id:
            return p
    raise HTTPException(status_code=404, detail="그런 상품이 없습니다")


# POST /products : 새 상품 등록
# status_code=201 은 "새로 만들었다"는 뜻의 상태 코드다.
@app.post("/products", status_code=201)
def add_product(item: ProductIn):
    # 지금 있는 번호 중 가장 큰 값 + 1 을 새 번호로 쓴다.
    new_id = max(p["product_id"] for p in products) + 1
    # 받은 값(item)을 딕셔너리로 바꾸고 맨 앞에 번호를 붙인다.
    new_product = {"product_id": new_id, **item.model_dump()}
    products.append(new_product)
    return new_product
