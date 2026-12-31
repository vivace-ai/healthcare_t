# 02_products.py - 상품 목록과 상품 한 개 보기 (GET)
# 실행: fastapi dev 02_products.py
# 확인: /products,  /products/1,  /products/99 (없는 번호)

from fastapi import FastAPI, HTTPException

app = FastAPI(title="우리 쇼핑몰 API")

# 오늘은 데이터베이스 대신 파이썬 리스트에 상품을 담아 둔다.
# 값은 쇼핑몰 교안 sql/02_sample_data.sql 의 상품 3개와 같다.
# 서버를 껐다 켜면 처음 상태로 돌아간다. (1/12에 SQLite와 연결한다)
products = [
    {"product_id": 1, "category_id": 2, "name": "기본 티셔츠", "price": 19000, "stock_qty": 100},
    {"product_id": 2, "category_id": 3, "name": "청바지", "price": 49000, "stock_qty": 50},
    {"product_id": 3, "category_id": 2, "name": "후드 집업", "price": 59000, "stock_qty": 30},
]


# GET /products : 상품 전체 목록
@app.get("/products")
def list_products():
    return products


# GET /products/{product_id} : 상품 한 개
# product_id: int 라고 적으면 주소의 글자를 정수로 바꿔 준다.
# /products/abc 처럼 숫자가 아니면 FastAPI가 알아서 422 오류를 돌려준다.
@app.get("/products/{product_id}")
def get_product(product_id: int):
    # 리스트를 처음부터 끝까지 보며 번호가 같은 상품을 찾는다.
    for p in products:
        if p["product_id"] == product_id:
            return p
    # 끝까지 못 찾으면 404(없음)를 돌려준다.
    raise HTTPException(status_code=404, detail="그런 상품이 없습니다")
