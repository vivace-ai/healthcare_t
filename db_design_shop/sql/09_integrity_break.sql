-- 7-4 보충: 점검 쿼리가 정말 잡아내는지 확인하기
--
-- 03_check_queries.sql 의 Q4 는 평소에 0행이 나온다.
-- 그런데 0행은 두 가지 뜻일 수 있다.
--   (1) 어긋난 데이터가 없다            <- 우리가 바라는 것
--   (2) 쿼리가 잘못돼 있어도 못 잡는다     <- 알아차리기 어려운 쪽
-- 둘을 구분하려면 일부러 어긋나게 만들어 보고, 쿼리가 그것을 잡아내는지 봐야 한다.
--
-- 한 문장씩 Ctrl + Shift + Enter 로 실행한다. 번개 버튼을 쓰지 않는다.
-- 4단계까지 반드시 실행해 원래 값으로 되돌린다.

USE shop;

-- ---------------------------------------------------------------
-- 1단계. 지금 상태 확인 : 0행이 나와야 한다
-- ---------------------------------------------------------------
SELECT o.order_id, o.total_amount, SUM(oi.unit_price * oi.quantity) AS item_sum
FROM orders o
JOIN order_item oi ON oi.order_id = o.order_id
GROUP BY o.order_id, o.total_amount
HAVING o.total_amount <> SUM(oi.unit_price * oi.quantity);

-- ---------------------------------------------------------------
-- 2단계. 일부러 어긋나게 만들기
--   1번 주문의 총금액만 1,000원 올린다. 주문상품은 건드리지 않는다.
--   제약조건으로는 막을 수 없는 종류의 오류다.
--   total_amount 와 order_item 은 서로 다른 표에 있고,
--   "한쪽의 합계가 다른 쪽의 값과 같아야 한다"는 규칙은
--   NOT NULL, UNIQUE, CHECK, FOREIGN KEY 어느 것으로도 표현할 수 없다.
-- ---------------------------------------------------------------
UPDATE orders SET total_amount = total_amount + 1000 WHERE order_id = 1;

-- ---------------------------------------------------------------
-- 3단계. 같은 점검 쿼리를 다시 실행 : 이번에는 1번 주문이 나와야 한다
--   여기서 1행이 나와야 "이 쿼리는 어긋난 데이터를 잡아낸다"고 믿을 수 있다.
--   아무것도 안 나오면 쿼리 쪽을 의심해야 한다.
-- ---------------------------------------------------------------
SELECT o.order_id, o.total_amount, SUM(oi.unit_price * oi.quantity) AS item_sum
FROM orders o
JOIN order_item oi ON oi.order_id = o.order_id
GROUP BY o.order_id, o.total_amount
HAVING o.total_amount <> SUM(oi.unit_price * oi.quantity);

-- ---------------------------------------------------------------
-- 4단계. 되돌리기 (반드시 실행한다)
-- ---------------------------------------------------------------
UPDATE orders SET total_amount = total_amount - 1000 WHERE order_id = 1;

-- ---------------------------------------------------------------
-- 5단계. 다시 0행인지 확인
-- ---------------------------------------------------------------
SELECT o.order_id, o.total_amount, SUM(oi.unit_price * oi.quantity) AS item_sum
FROM orders o
JOIN order_item oi ON oi.order_id = o.order_id
GROUP BY o.order_id, o.total_amount
HAVING o.total_amount <> SUM(oi.unit_price * oi.quantity);

-- ---------------------------------------------------------------
-- 남는 질문
--   1번 주문의 총금액이 어긋난 채로 두면, 어떤 화면에서 무엇이 틀리게 보일까?
--   (주문 목록의 금액, 월별 매출 합계, 환불 금액 계산)
--   그래서 이런 점검 쿼리는 한 번 돌려 보고 끝내지 않고,
--   정해진 주기로 돌려 어긋난 행이 생기는지 보는 것이 보통이다.
-- ---------------------------------------------------------------
