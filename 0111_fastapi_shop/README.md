# 13일차 (1월 11일) 오후: 쇼핑몰 상품 API 만들기

| 파일 | 내용 |
|---|---|
| `guide.md` | 오늘 수업 안내: 웹의 기초, REST, 상태 코드, FastAPI 실습 |
| `01_hello.py` | 첫 서버와 자동 문서 `/docs` |
| `02_products.py` | 상품 목록과 한 개 보기 (GET, 404) |
| `03_add_product.py` | 상품 등록 (POST, 201, 422) |
| `04_practice.py` | 혼자 해 보기 풀이: 가격으로 고르기, 지우기, 카테고리 |
| `images/` | 수업 그림 |

설치: 가상환경을 켜고 `python -m pip install "fastapi[standard]"`
실행: 이 폴더에서 `fastapi dev 01_hello.py` → 브라우저 `http://127.0.0.1:8000/docs`

상품 값은 `../db_design_shop/sql/02_sample_data.sql`과 같습니다. 오전 설계는 `../0111_db_logical`을 봅니다.
