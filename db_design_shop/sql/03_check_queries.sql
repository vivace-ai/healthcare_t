-- 설계가 요구사항을 만족하는지 확인하는 쿼리
USE shop;

-- Q1. 김하나 회원의 주문 내역 (R05, R06) : 3행
SELECT o.order_id, o.ordered_at, oi.product_name, oi.unit_price, oi.quantity
FROM orders o
JOIN order_item oi ON oi.order_id = o.order_id
WHERE o.member_id = 1
ORDER BY o.ordered_at DESC, oi.product_id;

-- Q2. 아직 결제하지 않은 주문 (R08) : 주문 3번
SELECT o.order_id, o.status
FROM orders o
LEFT JOIN payment p ON p.order_id = o.order_id
WHERE p.payment_id IS NULL;

-- Q3. 상품별 리뷰 평점 (R10) : 기본 티셔츠 5.0
SELECT p.name, AVG(r.rating) AS avg_rating, COUNT(*) AS review_count
FROM review r
JOIN product p ON p.product_id = r.product_id
GROUP BY p.product_id, p.name;

-- Q4. 총주문금액이 주문상품 합계와 다른 주문 찾기 : 0행이어야 정상
SELECT o.order_id, o.total_amount, SUM(oi.unit_price * oi.quantity) AS item_sum
FROM orders o
JOIN order_item oi ON oi.order_id = o.order_id
GROUP BY o.order_id, o.total_amount
HAVING o.total_amount <> SUM(oi.unit_price * oi.quantity);
