-- 8장 ★★★ 상품 옵션 예시 답안: 관련 테이블만 새 데이터베이스에 만든다 (shop 은 그대로 둔다)
-- 다시 실행하려면 먼저 DROP DATABASE shop_option; 을 실행한다 (부록 A-2)
CREATE DATABASE shop_option DEFAULT CHARACTER SET utf8mb4;
USE shop_option;

CREATE TABLE member (
  member_id BIGINT      NOT NULL AUTO_INCREMENT,
  name      VARCHAR(50) NOT NULL,
  PRIMARY KEY (member_id)
);

-- 바뀐 점 1. 상품에서 재고수량이 사라졌다
CREATE TABLE product (
  product_id BIGINT       NOT NULL AUTO_INCREMENT,
  name       VARCHAR(200) NOT NULL,
  price      INT          NOT NULL,
  PRIMARY KEY (product_id)
);

-- 바뀐 점 2. 재고수량은 옵션마다 관리한다
CREATE TABLE product_option (
  option_id  BIGINT      NOT NULL AUTO_INCREMENT,
  product_id BIGINT      NOT NULL,
  color      VARCHAR(30) NOT NULL,
  size       VARCHAR(20) NOT NULL,
  stock_qty  INT         NOT NULL DEFAULT 0,
  PRIMARY KEY (option_id),
  UNIQUE (product_id, color, size),
  FOREIGN KEY (product_id) REFERENCES product (product_id),
  CHECK (stock_qty >= 0)
);

-- 바뀐 점 3. 장바구니는 상품이 아니라 옵션을 담는다
CREATE TABLE cart_item (
  member_id BIGINT NOT NULL,
  option_id BIGINT NOT NULL,
  quantity  INT    NOT NULL DEFAULT 1,
  PRIMARY KEY (member_id, option_id),
  FOREIGN KEY (member_id) REFERENCES member (member_id) ON DELETE CASCADE,
  FOREIGN KEY (option_id) REFERENCES product_option (option_id) ON DELETE CASCADE,
  CHECK (quantity > 0)
);

CREATE TABLE orders (
  order_id  BIGINT NOT NULL AUTO_INCREMENT,
  member_id BIGINT NOT NULL,
  PRIMARY KEY (order_id),
  FOREIGN KEY (member_id) REFERENCES member (member_id)
);

-- 바뀐 점 4. 주문상품의 기본키가 (주문번호, 옵션번호)가 되고, 주문 당시 옵션도 남긴다
CREATE TABLE order_item (
  order_id     BIGINT       NOT NULL,
  option_id    BIGINT       NOT NULL,
  product_name VARCHAR(200) NOT NULL,
  color        VARCHAR(30)  NOT NULL,
  size         VARCHAR(20)  NOT NULL,
  unit_price   INT          NOT NULL,
  quantity     INT          NOT NULL,
  PRIMARY KEY (order_id, option_id),
  FOREIGN KEY (order_id)  REFERENCES orders (order_id),
  FOREIGN KEY (option_id) REFERENCES product_option (option_id),
  CHECK (quantity > 0)
);

-- 바뀐 점 5. 리뷰도 (주문번호, 옵션번호)를 참조한다
CREATE TABLE review (
  review_id BIGINT  NOT NULL AUTO_INCREMENT,
  order_id  BIGINT  NOT NULL,
  option_id BIGINT  NOT NULL,
  rating    TINYINT NOT NULL,
  PRIMARY KEY (review_id),
  UNIQUE (order_id, option_id),
  FOREIGN KEY (order_id, option_id) REFERENCES order_item (order_id, option_id),
  CHECK (rating BETWEEN 1 AND 5)
);

INSERT INTO member (name) VALUES ('김하나');
INSERT INTO product (name, price) VALUES ('기본 티셔츠', 19000);
INSERT INTO product_option (product_id, color, size, stock_qty) VALUES
  (1, '검정', 'M', 10),
  (1, '흰색', 'M', 5);
INSERT INTO orders (member_id) VALUES (1);
INSERT INTO order_item VALUES
  (1, 1, '기본 티셔츠', '검정', 'M', 19000, 1),
  (1, 2, '기본 티셔츠', '흰색', 'M', 19000, 2);

-- 확인: 같은 티셔츠의 검정과 흰색이 서로 다른 행으로 나온다
SELECT order_id, product_name, color, size, quantity
FROM order_item
ORDER BY option_id;
