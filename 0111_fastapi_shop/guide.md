# 13일차 (1월 11일) 오후: 쇼핑몰 상품 API 만들기 - REST와 FastAPI 첫걸음

오전에 설계한 쇼핑몰의 **상품**을 웹으로 꺼내 보고 등록하는 API를 만듭니다. 오늘은 데이터베이스 대신 파이썬 리스트에 담아 두고, 1/12에 SQLite와 연결합니다.

| 교시 | 시간 | 이론 / 실습 | 할 일 | 파일 |
|---|---|---|---|---|
| 5 | 14:30~15:30 | 이론 | 웹의 기초: 클라이언트·서버, REST, 상태 코드 | |
| 6 | 15:30~16:30 | 실습 | FastAPI 설치, 첫 서버, 상품 목록·한 개 보기(GET) | `01_hello.py`, `02_products.py` |
| 7 | 16:30~17:30 | 실습 | 상품 등록(POST), 혼자 해 보기 | `03_add_product.py`, `04_practice.py` |
| 8 | 17:30~18:30 | 리뷰 | 코드 리뷰: 혼자 해 보기 코드를 함께 읽기 | |

오늘부터는 노트북(.ipynb)이 아니라 `.py` 파일을 **터미널에서 실행**합니다. 서버는 한 번 실행하면 끌 때까지 계속 켜져 있어야 해서 노트북 셀로는 다루기 어렵습니다.

---

## 5교시. 이론: 웹은 요청과 응답의 주고받기

### 클라이언트와 서버

![웹은 요청과 응답의 주고받기](images/client_server_shop.png)

쇼핑몰 앱에서 상품을 누르면, 앱(클라이언트)이 서버에 "1번 상품 알려 줘"라고 **요청**합니다. 서버는 데이터베이스에서 찾아 **응답**합니다. 주고받는 글자는 12/29에 배운 **JSON**입니다. 이렇게 프로그램끼리 정해 둔 방식으로 주고받는 창구를 **API**라고 합니다.

요청에는 두 가지가 꼭 들어갑니다.

| 들어가는 것 | 뜻 | 예 |
|---|---|---|
| 주소 (URL) | 무엇을 | `/products/1` |
| 메서드 | 어떻게 | `GET`(읽기), `POST`(만들기) |

### REST: 주소는 명사, 할 일은 메서드

![RESTful API](images/rest_shop.png)

주소에는 `product`처럼 **명사**만 넣고, 읽을지·만들지·지울지는 **메서드**로 나눕니다. 이렇게 짠 API를 RESTful API라고 합니다. 오전의 엔터티 이름이 그대로 주소가 된다는 점을 봅니다. 엔터티 상품(product) → 주소 `/products`, 기본키 상품번호 → 주소 `/products/1`의 `1`.

| SQL (1/4에 배운 것) | REST |
|---|---|
| `SELECT * FROM product` | `GET /products` |
| `SELECT * FROM product WHERE product_id = 1` | `GET /products/1` |
| `INSERT INTO product ...` | `POST /products` |
| `DELETE FROM product WHERE product_id = 1` | `DELETE /products/1` |

### 상태 코드

응답 맨 앞에는 세 자리 숫자가 붙습니다. 다 외울 필요는 없고 첫 자리만 봅니다.

| 코드 | 뜻 | 오늘 보게 될 때 |
|---|---|---|
| 200 | 잘 됐다 | 목록, 한 개 보기 |
| 201 | 새로 만들었다 | 상품 등록 |
| 404 | 그런 것이 없다 | `/products/99` |
| 422 | 보낸 값의 모양이 틀렸다 | 가격에 -1, 번호에 `abc` |
| 500 | 서버 코드가 잘못됐다 | 내 코드에 오류가 있을 때 |

4로 시작하면 요청한 쪽 잘못, 5로 시작하면 서버(내 코드) 잘못입니다.

> **용어 | API (Application Programming Interface)**
>
> 프로그램끼리 주고받는 창구. 어떤 주소에 어떤 메서드로 보내면 무엇이 돌아오는지 미리 정해 둔 약속이다.

---

## 6교시. 실습: FastAPI 첫 서버와 상품 보기

### 설치 (한 번만)

VS Code에서 `C:\healthcare` 폴더를 열고 터미널(`Ctrl + ~`)에서 실행합니다.

| 순서 | Windows (PowerShell) | macOS |
|---|---|---|
| 가상환경 켜기 | `.venv\Scripts\activate` | `source .venv/bin/activate` |
| 설치 | `python -m pip install "fastapi[standard]"` | 같음 |
| 수업 폴더로 | `cd 0111_fastapi_shop` | 같음 |

`fastapi[standard]`는 FastAPI와 서버를 띄우는 프로그램을 함께 설치합니다. 따옴표를 빼면 PowerShell이 대괄호를 다르게 읽어 오류가 납니다.

### 첫 서버 켜기

`01_hello.py`를 열어 주석을 먼저 읽고 실행합니다.

```powershell
fastapi dev 01_hello.py
```

터미널에 `Uvicorn running on http://127.0.0.1:8000`이 보이면 서버가 켜진 것입니다. 이 터미널은 서버가 쓰고 있으니 그대로 둡니다.

| 브라우저 주소 | 보이는 것 |
|---|---|
| `http://127.0.0.1:8000` | `{"message": "우리 쇼핑몰 API에 오신 것을 환영합니다"}` |
| `http://127.0.0.1:8000/hello/영희` | 내 이름으로 인사 |
| `http://127.0.0.1:8000/docs` | **자동으로 만들어진 API 설명서** |

`127.0.0.1`은 "지금 이 컴퓨터"라는 뜻입니다. `8000`은 서버가 기다리는 문 번호(포트)입니다.

### /docs에서 직접 보내 보기

1. `/docs`에서 `GET /hello/{name}`을 펼칩니다.
2. **Try it out** → name 칸에 이름 → **Execute**
3. 아래 **Response body**에 답이, **Code**에 `200`이 나옵니다.

코드를 고치고 저장하면 서버가 알아서 다시 켜집니다(`dev`의 기능). 브라우저만 새로 고칩니다. 서버를 끌 때는 터미널에서 `Ctrl + C`를 누릅니다.

| 막히면 | 이렇게 |
|---|---|
| `fastapi` 명령을 찾을 수 없다 | 가상환경이 꺼져 있다. 줄 앞에 `(.venv)`가 보이는지 확인 |
| `Could not import` 오류 | 파일이 있는 폴더가 아니다. `cd 0111_fastapi_shop` |
| 주소가 이미 쓰이고 있다 | 다른 터미널에서 서버가 켜져 있다. 그 터미널에서 `Ctrl + C` |

### 따라 하기 A: 상품 보기 (`02_products.py`)

앞 서버를 `Ctrl + C`로 끄고 `fastapi dev 02_products.py`를 실행합니다.

| 주소 | 결과 | 상태 코드 |
|---|---|---|
| `/products` | 상품 3개 목록 | 200 |
| `/products/1` | 기본 티셔츠 | 200 |
| `/products/99` | `그런 상품이 없습니다` | 404 |
| `/products/abc` | 숫자가 아니라는 오류 설명 | 422 |

상품 값은 쇼핑몰 교안 `sql/02_sample_data.sql`의 상품 3개와 같습니다. 코드에서 두 가지를 봅니다.

- `@app.get("/products/{product_id}")`의 `{product_id}`가 함수의 `product_id`로 들어옵니다. `: int`를 적어 두면 숫자가 아닐 때 FastAPI가 422로 막아 줍니다.
- 못 찾으면 `raise HTTPException(status_code=404, ...)`로 404를 돌려줍니다.

---

## 7교시. 실습: 상품 등록과 혼자 해 보기

### 따라 하기 B: 상품 등록 (`03_add_product.py`)

`fastapi dev 03_add_product.py`로 바꿔 켭니다. 등록할 값의 모양은 `ProductIn` 클래스에 적어 둡니다.

```python
class ProductIn(BaseModel):
    category_id: int
    name: str = Field(min_length=1, max_length=200)  # VARCHAR(200)
    price: int = Field(gt=0)                         # 0보다 커야 한다
    stock_qty: int = Field(default=0, ge=0)
```

오전에 정한 상품 엔터티의 열과 같습니다. 상품번호는 받지 않습니다. 데이터베이스의 자동 증가처럼 서버가 붙입니다.

1. `/docs`에서 `POST /products` → **Try it out**
2. Request body를 아래처럼 고치고 **Execute**

```json
{"category_id": 2, "name": "니트", "price": 39000, "stock_qty": 20}
```

3. Code `201`, Response body에 `"product_id": 4`가 붙어 나오면 성공입니다. `GET /products`로 4개가 됐는지 봅니다.
4. 이번에는 `"price": -1`로 보내 봅니다. 422와 함께 어느 칸이 왜 틀렸는지 설명이 나옵니다.

서버를 껐다 켜면 니트가 사라집니다. 리스트는 프로그램이 켜져 있는 동안만 기억하기 때문입니다. 그래서 데이터베이스가 필요합니다. 1/12에 이 리스트를 SQLite 표로 바꿉니다.

### 혼자 해 보기 (`04_practice.py`)

`04_practice.py`는 `03_add_product.py`에 주석만 더한 파일입니다. 주석의 생각 흐름을 따라 주소 세 개를 만듭니다.

| 번호 | 주소 | 할 일 | 확인 |
|---|---|---|---|
| 1 | `GET /products?max_price=50000` | 가격이 그 값 이하인 상품만 | 기본 티셔츠, 청바지 |
| 2 | `DELETE /products/{product_id}` | 상품 지우기, 없으면 404 | 두 번째 지우기는 404 |
| 3 (도전) | `GET /categories` | 카테고리 목록 | 의류, 상의, 하의 |

`?` 뒤에 붙는 값을 **쿼리 매개변수**라고 합니다. 주소의 `{}`가 "무엇을"(어느 상품)을 가리킨다면, 쿼리 매개변수는 "어떤 조건으로"(얼마 이하)를 덧붙입니다. SQL의 `WHERE price <= 50000`과 같은 역할입니다.

---

## 8교시. 코드 리뷰

혼자 해 보기 코드를 함께 읽습니다. 다 못 했어도 괜찮습니다. 막힌 곳이 어디였는지가 리뷰 거리입니다.

- `max_price`를 안 보냈을 때와 보냈을 때 각각 무엇이 돌아오나요?
- 지우기에서 못 찾았을 때 404를 돌려주는 줄은 어디에 있어야 하나요? `for` 안인가요, 밖인가요?
- 서버를 껐다 켜면 지운 상품이 다시 살아납니다. 왜 그럴까요? (1/12에 SQLite로 해결합니다)

## 막히면 AI에게 이렇게 물어보기

- "FastAPI에서 경로 매개변수와 쿼리 매개변수의 차이를 상품 API 예시로 설명해 줘"
- "FastAPI에서 없는 데이터를 요청했을 때 404를 돌려주는 방법을 알려 줘. HTTPException을 써서"
- "FastAPI에서 422 오류가 났는데 응답의 detail을 어떻게 읽는지 알려 줘" (받은 오류 메시지를 함께 붙여 넣는다)

받은 코드는 바로 붙여 넣지 말고, 오늘 파일과 무엇이 다른지 먼저 비교합니다.
