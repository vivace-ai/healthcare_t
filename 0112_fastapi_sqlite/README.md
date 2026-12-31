# 14일차 (1월 12일) 오후: 상품 API를 SQLite와 연결하기

| 파일 | 내용 |
|---|---|
| `guide.md` | 오늘 수업 안내: 리스트에서 데이터베이스로, SELECT·INSERT로 바꾸기 |
| `make_db.py` | `shop.db`와 상품 표 만들기 (다시 실행하면 처음 상태로) |
| `01_products_db.py` | 상품 보기 (GET + SELECT) |
| `02_add_product_db.py` | 상품 등록 (POST + INSERT, commit) |
| `03_practice.py` | 혼자 해 보기 풀이: 가격으로 고르기, 지우기, 가격 바꾸기 |
| `images/` | 수업 그림 |

실행 순서: 가상환경 켜기 → 이 폴더에서 `python make_db.py` → `fastapi dev 01_products_db.py` → 브라우저 `http://127.0.0.1:8000/docs`

`shop.db`는 각자 `make_db.py`로 만들므로 저장소에는 올리지 않습니다. 어제 자료는 `../0111_fastapi_shop`을 봅니다.
