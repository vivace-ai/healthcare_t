-- 04_sqlite_online.sql — SQLite Online(https://sqliteonline.com/)에 붙여 넣어 실행하는 SQL
-- ① 표 만들기 (DDL)
CREATE TABLE 환자 (
    환자번호 TEXT PRIMARY KEY,   -- 기본키: 겹치지 않는 번호
    이름     TEXT NOT NULL,      -- 비어 있으면 안 된다
    나이     INTEGER
);

-- ② 넣기 (DML)
INSERT INTO 환자 VALUES ('P001', '김하나', 45);
INSERT INTO 환자 VALUES ('P002', '이두리', 62);
INSERT INTO 환자 VALUES ('P003', '박세나', 38);

-- ③ 꺼내 보기 (DML)
SELECT * FROM 환자;
SELECT 이름, 나이 FROM 환자 WHERE 나이 >= 40 ORDER BY 나이 DESC;

-- ④ 고치기와 지우기 (맛보기): 먼저 같은 WHERE로 SELECT 해 보고 실행한다
UPDATE 환자 SET 나이 = 46 WHERE 환자번호 = 'P001';
DELETE FROM 환자 WHERE 환자번호 = 'P003';
SELECT * FROM 환자;
