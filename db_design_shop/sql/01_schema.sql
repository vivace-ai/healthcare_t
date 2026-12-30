-- 쇼핑몰 스키마 (MySQL 8.0.16 이상)
-- tools/build.py 가 생성한 파일

CREATE DATABASE IF NOT EXISTS shop DEFAULT CHARACTER SET utf8mb4;
USE shop;

CREATE TABLE member (
  member_id      BIGINT       NOT NULL AUTO_INCREMENT COMMENT '회원번호',
  email          VARCHAR(100) NOT NULL COMMENT '이메일',
  password_hash  VARCHAR(255) NOT NULL COMMENT '비밀번호',
  name           VARCHAR(50)  NOT NULL COMMENT '이름',
  phone          VARCHAR(20)  NOT NULL COMMENT '연락처',
  status         VARCHAR(20)  NOT NULL DEFAULT 'ACTIVE' COMMENT '회원상태',
  created_at     DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '가입일시',
  PRIMARY KEY (member_id),
  CONSTRAINT uq_member_email UNIQUE (email)
) COMMENT = '회원';

CREATE TABLE address (
  address_id     BIGINT       NOT NULL AUTO_INCREMENT COMMENT '배송지번호',
  member_id      BIGINT       NOT NULL COMMENT '회원번호',
  recipient_name VARCHAR(50)  NOT NULL COMMENT '수령인',
  phone          VARCHAR(20)  NOT NULL COMMENT '연락처',
  zipcode        CHAR(5)      NOT NULL COMMENT '우편번호',
  address1       VARCHAR(200) NOT NULL COMMENT '기본주소',
  address2       VARCHAR(200) NULL     COMMENT '상세주소',
  is_default     BOOLEAN      NOT NULL DEFAULT FALSE COMMENT '기본배송지여부',
  PRIMARY KEY (address_id),
  CONSTRAINT fk_address_member FOREIGN KEY (member_id)
    REFERENCES member (member_id)
) COMMENT = '배송지';

CREATE TABLE category (
  category_id    BIGINT       NOT NULL AUTO_INCREMENT COMMENT '카테고리번호',
  parent_id      BIGINT       NULL     COMMENT '상위카테고리번호',
  name           VARCHAR(50)  NOT NULL COMMENT '카테고리명',
  sort_order     INT          NOT NULL DEFAULT 0 COMMENT '정렬순서',
  PRIMARY KEY (category_id),
  CONSTRAINT fk_category_parent FOREIGN KEY (parent_id)
    REFERENCES category (category_id)
) COMMENT = '카테고리';

CREATE TABLE product (
  product_id     BIGINT       NOT NULL AUTO_INCREMENT COMMENT '상품번호',
  category_id    BIGINT       NOT NULL COMMENT '카테고리번호',
  name           VARCHAR(200) NOT NULL COMMENT '상품명',
  price          INT          NOT NULL COMMENT '판매가',
  stock_qty      INT          NOT NULL DEFAULT 0 COMMENT '재고수량',
  description    TEXT         NULL     COMMENT '상품설명',
  status         VARCHAR(20)  NOT NULL DEFAULT 'ON_SALE' COMMENT '판매상태',
  created_at     DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '등록일시',
  PRIMARY KEY (product_id),
  CONSTRAINT fk_product_category FOREIGN KEY (category_id)
    REFERENCES category (category_id),
  CONSTRAINT ck_product_price CHECK (price >= 0),
  CONSTRAINT ck_product_stock CHECK (stock_qty >= 0)
) COMMENT = '상품';

CREATE TABLE cart_item (
  member_id      BIGINT       NOT NULL COMMENT '회원번호',
  product_id     BIGINT       NOT NULL COMMENT '상품번호',
  quantity       INT          NOT NULL DEFAULT 1 COMMENT '수량',
  created_at     DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '담은일시',
  PRIMARY KEY (member_id, product_id),
  CONSTRAINT fk_cart_item_member FOREIGN KEY (member_id)
    REFERENCES member (member_id) ON DELETE CASCADE,
  CONSTRAINT fk_cart_item_product FOREIGN KEY (product_id)
    REFERENCES product (product_id) ON DELETE CASCADE,
  CONSTRAINT ck_cart_item_qty CHECK (quantity > 0)
) COMMENT = '장바구니상품';

CREATE TABLE orders (
  order_id       BIGINT       NOT NULL AUTO_INCREMENT COMMENT '주문번호',
  member_id      BIGINT       NOT NULL COMMENT '회원번호',
  status         VARCHAR(20)  NOT NULL DEFAULT 'PENDING' COMMENT '주문상태',
  total_amount   INT          NOT NULL COMMENT '총주문금액',
  recipient_name VARCHAR(50)  NOT NULL COMMENT '수령인',
  phone          VARCHAR(20)  NOT NULL COMMENT '수령인연락처',
  zipcode        CHAR(5)      NOT NULL COMMENT '우편번호',
  address1       VARCHAR(200) NOT NULL COMMENT '기본주소',
  address2       VARCHAR(200) NULL     COMMENT '상세주소',
  ordered_at     DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '주문일시',
  PRIMARY KEY (order_id),
  CONSTRAINT fk_orders_member FOREIGN KEY (member_id)
    REFERENCES member (member_id),
  CONSTRAINT ck_orders_total CHECK (total_amount >= 0)
) COMMENT = '주문';

CREATE TABLE order_item (
  order_id       BIGINT       NOT NULL COMMENT '주문번호',
  product_id     BIGINT       NOT NULL COMMENT '상품번호',
  product_name   VARCHAR(200) NOT NULL COMMENT '주문당시상품명',
  unit_price     INT          NOT NULL COMMENT '주문당시단가',
  quantity       INT          NOT NULL COMMENT '주문수량',
  PRIMARY KEY (order_id, product_id),
  CONSTRAINT fk_order_item_orders FOREIGN KEY (order_id)
    REFERENCES orders (order_id),
  CONSTRAINT fk_order_item_product FOREIGN KEY (product_id)
    REFERENCES product (product_id),
  CONSTRAINT ck_order_item_price CHECK (unit_price >= 0),
  CONSTRAINT ck_order_item_qty CHECK (quantity > 0)
) COMMENT = '주문상품';

CREATE TABLE payment (
  payment_id     BIGINT       NOT NULL AUTO_INCREMENT COMMENT '결제번호',
  order_id       BIGINT       NOT NULL COMMENT '주문번호',
  method         VARCHAR(20)  NOT NULL COMMENT '결제수단',
  amount         INT          NOT NULL COMMENT '결제금액',
  status         VARCHAR(20)  NOT NULL DEFAULT 'READY' COMMENT '결제상태',
  paid_at        DATETIME     NULL     COMMENT '결제일시',
  PRIMARY KEY (payment_id),
  CONSTRAINT uq_payment_order UNIQUE (order_id),
  CONSTRAINT fk_payment_orders FOREIGN KEY (order_id)
    REFERENCES orders (order_id),
  CONSTRAINT ck_payment_amount CHECK (amount >= 0)
) COMMENT = '결제';

CREATE TABLE delivery (
  delivery_id    BIGINT       NOT NULL AUTO_INCREMENT COMMENT '배송번호',
  order_id       BIGINT       NOT NULL COMMENT '주문번호',
  courier        VARCHAR(50)  NULL     COMMENT '택배사',
  tracking_no    VARCHAR(50)  NULL     COMMENT '운송장번호',
  status         VARCHAR(20)  NOT NULL DEFAULT 'READY' COMMENT '배송상태',
  shipped_at     DATETIME     NULL     COMMENT '출고일시',
  delivered_at   DATETIME     NULL     COMMENT '배송완료일시',
  PRIMARY KEY (delivery_id),
  CONSTRAINT uq_delivery_order UNIQUE (order_id),
  CONSTRAINT fk_delivery_orders FOREIGN KEY (order_id)
    REFERENCES orders (order_id)
) COMMENT = '배송';

CREATE TABLE review (
  review_id      BIGINT       NOT NULL AUTO_INCREMENT COMMENT '리뷰번호',
  order_id       BIGINT       NOT NULL COMMENT '주문번호',
  product_id     BIGINT       NOT NULL COMMENT '상품번호',
  rating         TINYINT      NOT NULL COMMENT '별점',
  content        TEXT         NOT NULL COMMENT '리뷰내용',
  created_at     DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '작성일시',
  PRIMARY KEY (review_id),
  CONSTRAINT uq_review_item UNIQUE (order_id, product_id),
  CONSTRAINT fk_review_order_item FOREIGN KEY (order_id, product_id)
    REFERENCES order_item (order_id, product_id),
  CONSTRAINT ck_review_rating CHECK (rating BETWEEN 1 AND 5)
) COMMENT = '리뷰';

-- 카테고리별 판매중 상품을 최신순으로 조회
CREATE INDEX idx_product_category ON product (category_id, status, created_at);

-- 내 주문 목록을 최신순으로 조회
CREATE INDEX idx_orders_member ON orders (member_id, ordered_at);
