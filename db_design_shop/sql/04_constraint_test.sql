-- 아래 문장은 모두 "실패해야 정상"이다. 한 문장씩 실행하고 오류 메시지를 확인한다.
USE shop;

-- E1. 이메일 중복 (UNIQUE)
INSERT INTO member (email, password_hash, name, phone) VALUES ('hana@example.com', 'X', '중복', '010-0000-0009');

-- E2. 없는 회원의 주문 (FOREIGN KEY)
INSERT INTO orders (member_id, total_amount, recipient_name, phone, zipcode, address1) VALUES (999, 0, 'X', 'X', '00000', 'X');

-- E3. 음수 재고 (CHECK)
UPDATE product SET stock_qty = -1 WHERE product_id = 1;

-- E4. 구매하지 않은 상품에 리뷰 작성 (복합 FOREIGN KEY)
INSERT INTO review (order_id, product_id, rating, content) VALUES (2, 3, 5, '사지 않은 상품');

-- E5. 같은 주문상품에 리뷰 두 번 작성 (UNIQUE)
INSERT INTO review (order_id, product_id, rating, content) VALUES (1, 1, 4, '두 번째 리뷰');
