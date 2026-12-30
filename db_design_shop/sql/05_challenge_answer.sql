-- 8장 종합 실습 예시 답안 (01, 02 실행 후 실행)
USE shop;

-- ★ 찜하기: 회원과 상품의 M:N 관계를 교차 테이블로 푼다
CREATE TABLE wish (
  member_id  BIGINT   NOT NULL,
  product_id BIGINT   NOT NULL,
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (member_id, product_id),
  CONSTRAINT fk_wish_member  FOREIGN KEY (member_id)  REFERENCES member (member_id)   ON DELETE CASCADE,
  CONSTRAINT fk_wish_product FOREIGN KEY (product_id) REFERENCES product (product_id) ON DELETE CASCADE
);

-- ★★★ 상품 옵션은 기존 테이블의 키가 바뀌므로 07_option_answer.sql 에 따로 만들었다

-- ★★ 쿠폰: 쿠폰의 종류와 회원에게 발급된 쿠폰을 나눈다
CREATE TABLE coupon (
  coupon_id       BIGINT       NOT NULL AUTO_INCREMENT,
  name            VARCHAR(100) NOT NULL,
  discount_amount INT          NOT NULL,
  PRIMARY KEY (coupon_id),
  CONSTRAINT ck_coupon_discount CHECK (discount_amount > 0)
);

CREATE TABLE member_coupon (
  member_coupon_id BIGINT   NOT NULL AUTO_INCREMENT,
  coupon_id        BIGINT   NOT NULL,
  member_id        BIGINT   NOT NULL,
  order_id         BIGINT   NULL COMMENT '사용한 주문. 사용 전에는 NULL',
  issued_at        DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (member_coupon_id),
  CONSTRAINT uq_member_coupon_order UNIQUE (order_id),
  CONSTRAINT fk_member_coupon_coupon FOREIGN KEY (coupon_id) REFERENCES coupon (coupon_id),
  CONSTRAINT fk_member_coupon_member FOREIGN KEY (member_id) REFERENCES member (member_id),
  CONSTRAINT fk_member_coupon_orders FOREIGN KEY (order_id)  REFERENCES orders (order_id)
);
