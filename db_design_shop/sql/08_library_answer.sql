-- 8-1 함께 설계하기: 작은 도서관 예시 답안
-- 다시 실행하려면 먼저 DROP DATABASE library_practice; 를 실행한다 (부록 A-2)
CREATE DATABASE library_practice DEFAULT CHARACTER SET utf8mb4;
USE library_practice;

CREATE TABLE member (
  member_id BIGINT      NOT NULL AUTO_INCREMENT,
  name      VARCHAR(50) NOT NULL,
  phone     VARCHAR(20) NOT NULL,
  PRIMARY KEY (member_id),
  UNIQUE (phone)
);

CREATE TABLE book (
  book_id BIGINT       NOT NULL AUTO_INCREMENT,
  title   VARCHAR(200) NOT NULL,
  author  VARCHAR(100) NOT NULL,
  isbn    CHAR(13)     NULL,
  PRIMARY KEY (book_id),
  UNIQUE (isbn)
);

CREATE TABLE book_copy (
  copy_id BIGINT NOT NULL AUTO_INCREMENT,
  book_id BIGINT NOT NULL,
  PRIMARY KEY (copy_id),
  FOREIGN KEY (book_id) REFERENCES book (book_id)
);

CREATE TABLE loan (
  loan_id     BIGINT NOT NULL AUTO_INCREMENT,
  member_id   BIGINT NOT NULL,
  copy_id     BIGINT NOT NULL,
  loan_date   DATE   NOT NULL,
  due_date    DATE   NOT NULL,
  return_date DATE   NULL,
  PRIMARY KEY (loan_id),
  FOREIGN KEY (member_id) REFERENCES member (member_id),
  FOREIGN KEY (copy_id)   REFERENCES book_copy (copy_id),
  CHECK (due_date >= loan_date)
);

INSERT INTO member (name, phone) VALUES ('김하나', '010-0000-0001'), ('이두리', '010-0000-0002');
INSERT INTO book (title, author, isbn) VALUES ('데이터베이스 첫걸음', '예시저자', NULL);
INSERT INTO book_copy (book_id) VALUES (1), (1);
INSERT INTO loan (member_id, copy_id, loan_date, due_date, return_date) VALUES
  (1, 1, '2026-03-02', '2026-03-16', '2026-03-10'),
  (2, 1, '2026-03-11', '2026-03-25', NULL);

-- 확인: 아직 반납하지 않은 책
SELECT m.name, b.title, l.copy_id, l.due_date
FROM loan l
JOIN member m    ON m.member_id = l.member_id
JOIN book_copy c ON c.copy_id = l.copy_id
JOIN book b      ON b.book_id = c.book_id
WHERE l.return_date IS NULL;
