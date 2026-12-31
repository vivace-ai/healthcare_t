-- 01_mysql_first.sql
-- 9일차 2교시: 어제 SQLite로 만든 환자 표를 MySQL에서 다시 만들어 본다
-- 실행 방법: Workbench에서 문장 안을 클릭하고 Ctrl + Shift + Enter (한 문장씩 실행)

-- ① 연습용 데이터베이스 만들기
--    SQLite는 파일 하나가 데이터베이스였다. MySQL은 서버 하나 안에 데이터베이스를 여러 개 만든다.
--    utf8mb4는 한글과 이모지까지 저장할 수 있는 글자 방식이다.
CREATE DATABASE IF NOT EXISTS clinic_practice DEFAULT CHARACTER SET utf8mb4;

-- ② 지금부터 이 데이터베이스를 쓰겠다고 알린다 (안 하면 오류 1046: No database selected)
USE clinic_practice;

-- ③ 표 만들기: 현업에서는 표 이름과 열 이름을 영어로 쓴다
--    VARCHAR(10)은 "최대 10글자", INT는 정수. SQLite의 TEXT, INTEGER에 해당한다.
DROP TABLE IF EXISTS patient;
CREATE TABLE patient (
    patient_id VARCHAR(10) PRIMARY KEY,   -- 환자번호: 겹치지 않는 값 (기본키)
    name       VARCHAR(50) NOT NULL,      -- 이름: 비어 있으면 안 된다
    age        INT                        -- 나이
);

-- ④ 넣기: 여러 줄을 한 문장으로 넣을 수 있다
INSERT INTO patient VALUES ('P001', '김하나', 45), ('P002', '이두리', 62), ('P003', '박세나', 38);

-- ⑤ 꺼내기
SELECT * FROM patient;
SELECT name, age FROM patient WHERE age >= 40 ORDER BY age DESC;

-- ⑥ 고치기: Workbench는 실행할 때마다 자동으로 확정한다 (commit을 따로 하지 않는다)
UPDATE patient SET age = 46 WHERE patient_id = 'P001';
SELECT * FROM patient;

-- ⑦ 규칙 확인: 같은 환자번호를 또 넣으면 오류가 나야 정상이다
--    MySQL Error (1062): Duplicate entry 'P001' for key 'patient.PRIMARY'
INSERT INTO patient VALUES ('P001', '최다른', 50);

-- ⑧ (선택) 다 했으면 연습용 데이터베이스를 지운다
-- DROP DATABASE clinic_practice;
