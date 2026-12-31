# 14일차 (1월 12일) 오후: 상품 API를 SQLite와 연결하기

어제 만든 상품 API는 서버를 껐다 켜면 등록한 상품이 사라졌습니다. 오늘은 파이썬 리스트 자리에 **SQLite 데이터베이스(shop.db)** 를 넣어, 꺼도 남는 API로 바꿉니다. 주소와 `/docs` 화면은 어제와 똑같습니다.

| 교시 | 시간 | 이론 / 실습 | 할 일 | 파일 |
|---|---|---|---|---|
| 5 | 14:30~15:30 | 이론 | 리스트는 왜 사라지나, sqlite3 다섯 걸음 다시 보기, `make_db.py` 읽기 | `make_db.py` |
| 6 | 15:30~16:30 | 실습 | 상품 보기를 `SELECT`로 | `01_products_db.py` |
| 7 | 16:30~17:30 | 실습 | 상품 등록을 `INSERT`로, 껐다 켜도 남는지 확인, 혼자 해 보기 | `02_add_product_db.py`, `03_practice.py` |
| 8 | 17:30~18:30 | 리뷰 | 코드 리뷰 | |

---

## 5교시. 이론: 리스트에서 데이터베이스로

### 무엇이 바뀌나

![어제는 리스트, 오늘은 데이터베이스](images/list_to_sqlite.png)

주소(`GET /products`)와 함수 이름은 그대로 둡니다. 함수 **안쪽**에서 리스트를 다루던 줄만 SQL로 바꿉니다. 오전에 MySQL에서 쓴 `SELECT`와 1/4에 SQLite에서 쓴 `INSERT`, `DELETE`가 그대로 들어갑니다.

### sqlite3 다섯 걸음 (1/4 복습)

![파이썬에서 SQLite를 쓰는 다섯 걸음](../0106_toy_project/images/sqlite_steps.png)

`INSERT`, `UPDATE`, `DELETE` 뒤에는 꼭 `commit()`을 합니다. 빼먹으면 오류는 나지 않는데 파일에 저장되지 않아서, 서버를 껐다 켜면 사라집니다. 오늘 가장 많이 나올 실수입니다.

### make_db.py: 상품 표 만들기

VS Code 터미널에서 가상환경을 켜고 이 폴더로 들어가 한 번 실행합니다.

| 순서 | Windows (PowerShell) | macOS |
|---|---|---|
| 가상환경 켜기 | `.venv\Scripts\activate` | `source .venv/bin/activate` |
| 수업 폴더로 | `cd 0112_fastapi_sqlite` | 같음 |
| DB 만들기 | `python make_db.py` | 같음 |

상품 3줄이 출력되고 폴더에 `shop.db`가 생기면 됩니다. 연습하다 꼬이면 언제든 `python make_db.py`를 다시 실행해 처음 상태로 되돌립니다.

`make_db.py`의 `CREATE TABLE`을 오전의 설계와 비교해 봅니다.

| 열 | 제약 | 오전·어제와 연결 |
|---|---|---|
| `product_id INTEGER PRIMARY KEY` | 기본키, 자동 증가 | 1/11 대리키 |
| `name TEXT NOT NULL` | 비면 안 된다 | ERD의 필수 속성 |
| `price ... CHECK (price > 0)` | 0보다 커야 한다 | 어제 `Field(gt=0)`와 같은 규칙을 DB도 지킨다 |

API(`Field`)와 데이터베이스(`CHECK`) 양쪽에서 막는 이유는, 데이터베이스에는 API가 아닌 다른 길(관리 프로그램, 다른 앱)로도 값이 들어올 수 있기 때문입니다.

> **용어 | DB 파일 경로 (DB_PATH)**
>
> `Path(__file__).parent / "shop.db"`는 "이 파이썬 파일이 있는 폴더의 shop.db"라는 뜻이다. 터미널이 어느 폴더에 있든 같은 파일을 찾는다.

---

## 6교시. 실습: 상품 보기를 SELECT로 (`01_products_db.py`)

```powershell
fastapi dev 01_products_db.py
```

`/products`, `/products/1`, `/products/99`를 열어 봅니다. 결과는 어제와 같습니다. 코드에서 달라진 곳 세 군데를 봅니다.

| 코드 | 하는 일 |
|---|---|
| `get_conn()` | 요청이 올 때마다 `shop.db`에 연결한다. `row_factory = sqlite3.Row`를 정해 두면 열 이름으로 꺼낼 수 있다 |
| `... WHERE product_id = ?", (product_id,)` | 값은 문자열로 이어 붙이지 않고 `?` 자리에 넣는다. 값이 하나여도 쉼표를 찍어 튜플로 만든다 |
| `fetchone()`이 `None`이면 404 | 찾는 줄이 없을 때 |

> **꼭 기억할 것 | SQL에 값은 ? 로 넣는다**
>
> `f"... WHERE product_id = {product_id}"`처럼 이어 붙이면, 누군가 주소에 SQL 조각을 넣어 데이터베이스를 망가뜨릴 수 있다(SQL 인젝션). 1/4부터 쓴 `?` 방식이 그것을 막는다.

---

## 7교시. 실습: 상품 등록을 INSERT로

### 따라 하기 (`02_add_product_db.py`)

1. `Ctrl + C`로 서버를 끄고 `fastapi dev 02_add_product_db.py`로 켭니다.
2. `/docs` → `POST /products` → Try it out → `{"category_id": 2, "name": "니트", "price": 39000, "stock_qty": 20}` → Execute
3. 201과 함께 `"product_id": 4`가 나옵니다.
4. **서버를 `Ctrl + C`로 끄고 다시 켭니다.** `GET /products`에 니트가 그대로 있으면 성공입니다. 어제와 가장 다른 점입니다.

| 코드 | 하는 일 |
|---|---|
| `INSERT INTO product (category_id, name, price, stock_qty) VALUES (?, ?, ?, ?)` | 번호는 적지 않는다. DB가 다음 번호를 붙인다 |
| `con.commit()` | 확정. 빼면 껐다 켰을 때 니트가 없다 |
| `cur.lastrowid` | 방금 붙은 번호 |

니트가 안 남아 있으면 `commit()`을 빼먹었는지 봅니다. 일부러 그 줄을 지우고 해 보면 차이를 확실히 알 수 있습니다.

### 혼자 해 보기 (`03_practice.py`)

어제 리스트로 만든 기능을 SQL로 바꿉니다.

| 번호 | 주소 | SQL | 확인 |
|---|---|---|---|
| 1 | `GET /products?max_price=50000` | `SELECT ... WHERE price <= ?` | 기본 티셔츠, 청바지 |
| 2 | `DELETE /products/{product_id}` | `DELETE FROM product WHERE product_id = ?` | 두 번째 지우기는 404 |
| 3 (도전) | `PUT /products/{product_id}/price` | `UPDATE product SET price = ? WHERE product_id = ?` | 가격이 바뀐 상품이 돌아온다 |

지우기에서 "없는 상품"은 어떻게 알까요? `cur.rowcount`는 방금 SQL이 지운 줄 수입니다. 0이면 그런 상품이 없었다는 뜻이니 404를 돌려줍니다.

---

## 8교시. 코드 리뷰

- 1번에서 `max_price`가 있을 때와 없을 때 SQL이 어떻게 달라지나요?
- 2번에서 없는 번호를 지울 때도 `commit()`이 실행됩니다. 괜찮을까요? (지운 줄이 없으면 바뀐 것도 없다)
- 오전에 MySQL에서 쓴 SQL과 오늘 SQLite에서 쓴 SQL은 무엇이 같고 무엇이 다른가요? (예: 자동 증가를 MySQL은 `AUTO_INCREMENT`, SQLite는 `INTEGER PRIMARY KEY`로 적는다)

## 막히면 AI에게 이렇게 물어보기

- "FastAPI에서 sqlite3로 SELECT 결과를 딕셔너리 리스트로 돌려주는 방법을 알려 줘. row_factory를 써서"
- "파이썬 sqlite3에서 commit을 안 하면 어떻게 되는지 예시로 보여 줘"
- "SQL 인젝션이 무엇인지, 파이썬 sqlite3에서 ? 자리표시자로 막는 방법을 설명해 줘"

받은 코드가 오늘 파일처럼 `?` 자리표시자를 쓰는지 꼭 확인합니다. 문자열을 이어 붙이는 코드라면 고쳐서 씁니다.
