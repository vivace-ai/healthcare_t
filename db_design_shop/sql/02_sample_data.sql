-- 실습용 가상 데이터 (01_schema.sql 실행 후 한 번만 실행)
USE shop;

INSERT INTO member (member_id, email, password_hash, name, phone) VALUES
  (1, 'hana@example.com', 'SAMPLE_HASH_1', '김하나', '010-0000-0001'),
  (2, 'duri@example.com', 'SAMPLE_HASH_2', '이두리', '010-0000-0002'),
  (3, 'sena@example.com', 'SAMPLE_HASH_3', '박세나', '010-0000-0003');

INSERT INTO address (address_id, member_id, recipient_name, phone, zipcode, address1, address2, is_default) VALUES
  (1, 1, '김하나', '010-0000-0001', '00001', '예시시 예시로 1', '101호', TRUE),
  (2, 1, '김하나', '010-0000-0001', '00002', '예시시 회사로 2', NULL, FALSE),
  (3, 2, '이두리', '010-0000-0002', '00003', '예시시 견본로 3', '202호', TRUE);

INSERT INTO category (category_id, parent_id, name, sort_order) VALUES
  (1, NULL, '의류', 1),
  (2, 1, '상의', 1),
  (3, 1, '하의', 2);

INSERT INTO product (product_id, category_id, name, price, stock_qty) VALUES
  (1, 2, '기본 티셔츠', 19000, 100),
  (2, 3, '청바지', 49000, 50),
  (3, 2, '후드 집업', 59000, 30);

INSERT INTO cart_item (member_id, product_id, quantity) VALUES
  (1, 3, 1),
  (3, 1, 2);

INSERT INTO orders (order_id, member_id, status, total_amount, recipient_name, phone, zipcode, address1, address2, ordered_at) VALUES
  (1, 1, 'DELIVERED', 87000, '김하나', '010-0000-0001', '00001', '예시시 예시로 1', '101호', '2026-03-01 10:00:00'),
  (2, 2, 'PAID',      19000, '이두리', '010-0000-0002', '00003', '예시시 견본로 3', '202호', '2026-03-02 11:00:00'),
  (3, 1, 'PENDING',   59000, '김하나', '010-0000-0001', '00002', '예시시 회사로 2', NULL,    '2026-03-05 09:30:00');

INSERT INTO order_item (order_id, product_id, product_name, unit_price, quantity) VALUES
  (1, 1, '기본 티셔츠', 19000, 2),
  (1, 2, '청바지',      49000, 1),
  (2, 1, '기본 티셔츠', 19000, 1),
  (3, 3, '후드 집업',   59000, 1);

INSERT INTO payment (order_id, method, amount, status, paid_at) VALUES
  (1, 'CARD',     87000, 'PAID', '2026-03-01 10:01:00'),
  (2, 'TRANSFER', 19000, 'PAID', '2026-03-02 11:05:00');

INSERT INTO delivery (order_id, courier, tracking_no, status, shipped_at, delivered_at) VALUES
  (1, '예시택배', 'TEST-0001', 'DELIVERED', '2026-03-02 15:00:00', '2026-03-03 14:00:00');

INSERT INTO review (order_id, product_id, rating, content) VALUES
  (1, 1, 5, '두께가 적당하고 편합니다.');
