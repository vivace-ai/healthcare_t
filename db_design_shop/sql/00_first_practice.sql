-- 첫 실습: 회원과 주문 테이블만 직접 만들어 보기 (교안 7-2)
-- 다시 실행하려면 먼저 DROP DATABASE shop_practice; 를 실행한다 (부록 A-2)
CREATE DATABASE shop_practice DEFAULT CHARACTER SET utf8mb4;
USE shop_practice;

CREATE TABLE member (
  member_id BIGINT       NOT NULL AUTO_INCREMENT,
  email     VARCHAR(100) NOT NULL,
  name      VARCHAR(50)  NOT NULL,
  PRIMARY KEY (member_id),
  UNIQUE (email)
);

CREATE TABLE orders (
  order_id   BIGINT   NOT NULL AUTO_INCREMENT,
  member_id  BIGINT   NOT NULL,
  ordered_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (order_id),
  FOREIGN KEY (member_id) REFERENCES member (member_id)
);

INSERT INTO member (email, name) VALUES ('test@example.com', '홍길동');
INSERT INTO orders (member_id) VALUES (1), (1);

SELECT m.name, o.order_id
FROM member m
JOIN orders o ON o.member_id = m.member_id
ORDER BY o.order_id;
