-- 7-8 실습: 기본키를 바꿔 보며 비교하기 (쇼핑몰 shop 과 다른 연습용 데이터베이스 사용)
-- 한 문장씩 실행한다. [오류] 표시가 있는 문장은 오류가 나야 정상이다.
-- 다시 실행하려면 먼저 DROP DATABASE key_practice; 를 실행한다 (부록 A-2)
CREATE DATABASE key_practice DEFAULT CHARACTER SET utf8mb4;
USE key_practice;

-- 실험 1. 이메일을 기본키로 쓴 경우
CREATE TABLE member_a (
  email VARCHAR(100) NOT NULL,
  name  VARCHAR(50)  NOT NULL,
  PRIMARY KEY (email)
);
CREATE TABLE orders_a (
  order_id BIGINT       NOT NULL AUTO_INCREMENT,
  email    VARCHAR(100) NOT NULL,
  PRIMARY KEY (order_id),
  FOREIGN KEY (email) REFERENCES member_a (email)
);
INSERT INTO member_a VALUES ('old@example.com', '홍길동');
INSERT INTO orders_a (email) VALUES ('old@example.com');

-- [오류] 주문이 이메일을 참조하고 있어 바꿀 수 없다
UPDATE member_a SET email = 'new@example.com' WHERE email = 'old@example.com';

-- 실험 2. 회원번호를 기본키로 쓴 경우
CREATE TABLE member_b (
  member_id BIGINT       NOT NULL AUTO_INCREMENT,
  email     VARCHAR(100) NOT NULL,
  name      VARCHAR(50)  NOT NULL,
  PRIMARY KEY (member_id),
  UNIQUE (email)
);
CREATE TABLE orders_b (
  order_id  BIGINT NOT NULL AUTO_INCREMENT,
  member_id BIGINT NOT NULL,
  PRIMARY KEY (order_id),
  FOREIGN KEY (member_id) REFERENCES member_b (member_id)
);
INSERT INTO member_b (email, name) VALUES ('old@example.com', '홍길동');
INSERT INTO orders_b (member_id) VALUES (1);

UPDATE member_b SET email = 'new@example.com' WHERE member_id = 1;

SELECT o.order_id, m.member_id, m.email
FROM orders_b o
JOIN member_b m ON m.member_id = o.member_id;

-- 실험 3. UUID 는 글자로 저장할 때와 BINARY 로 저장할 때 크기가 다르다
SELECT LENGTH(UUID()) AS 글자로저장, LENGTH(UUID_TO_BIN(UUID())) AS 바이너리로저장;

-- 실험 4. 주소창에는 공개용 번호를 쓰고, 내부에서는 숫자 기본키를 쓴다
ALTER TABLE orders_b
  ADD public_id BINARY(16) NULL,
  ADD UNIQUE (public_id);
UPDATE orders_b
SET public_id = UUID_TO_BIN('019535d9-3df7-79fb-b466-fa907fa17f9e')
WHERE order_id = 1;

SELECT order_id, BIN_TO_UUID(public_id) AS 공개번호
FROM orders_b
WHERE public_id = UUID_TO_BIN('019535d9-3df7-79fb-b466-fa907fa17f9e');
