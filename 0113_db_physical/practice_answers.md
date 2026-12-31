# 15일차 실습지 풀이 (강사용, 교안 부록 C p.66)

## 실습 1

| 속성 | 자료형 | NULL 허용 | 이유 |
|---|---|:---:|---|
| 리뷰번호 | BIGINT | N | 기본키이고 데이터가 계속 쌓인다 |
| 별점 (1~5) | TINYINT (또는 INT) | N | 작은 정수면 충분하다. 1~5는 CHECK로 막는다 |
| 리뷰내용 | TEXT | N | 길이를 예측하기 어렵다 |
| 작성일시 | DATETIME | N | 날짜와 시각이 모두 필요하다. DEFAULT CURRENT_TIMESTAMP |

별점에 `INT`라고 쓴 학생도 맞다. `TINYINT`는 -128~127만 담는 작은 정수라고 덧붙인다.

## 실습 2

| 찾을 것 | 줄 |
|---|---|
| 기본키 | `PRIMARY KEY (member_id)` |
| 자동 증가 | `member_id BIGINT NOT NULL AUTO_INCREMENT` |
| 중복 금지 | `CONSTRAINT uq_member_email UNIQUE (email)` |
| 기본값 두 개 | `status ... DEFAULT 'ACTIVE'`, `created_at ... DEFAULT CURRENT_TIMESTAMP` |
| 연락처 | `VARCHAR(20)`. 숫자로 저장하면 맨 앞 0이 사라지고 하이픈도 못 넣는다 |

## 실습 3

| 문장 | 오류 | 번호 | 제약조건 |
|---|:---:|:---:|---|
| E1 | O | 1062 | UNIQUE (`uq_member_email`) |
| E2 | O | 1452 | FOREIGN KEY (`fk_orders_member`) |
| E3 | O | 3819 | CHECK (`ck_product_stock`) |
| E4 | O | 1452 | FOREIGN KEY (리뷰 → 주문상품, 복합) |
| E5 | O | 1062 | UNIQUE (`uq_review_item`) |

번개(Run) 버튼으로 실행하면 E1에서 멈추고 나머지는 실행되지 않는다. 한 문장씩 실행하도록 다시 안내한다.

## 실습 4

1. 맨 앞의 0이 사라지고(010 → 10) 하이픈도 저장할 수 없다. 계산할 값이 아니므로 글자 자료형이 맞다.
2. 주문·결제 같은 거래 기록이 회원을 참조하고 있어서 지울 수 없고(외래키가 막는다), 지워서도 안 된다. 거래 기록은 남겨야 하므로 상태만 `WITHDRAWN`으로 바꾼다.
3. 넣고 고칠 때마다 모든 인덱스도 함께 고쳐야 해서 느려지고 저장 공간도 더 든다. 자주 쓰는 조회 조건에만 만든다.
