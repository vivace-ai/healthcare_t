-- extra_ai_answer.sql — 「AI에게 표 설계 맡기기」 프롬프트로 받은 답의 예 (SQLite)
CREATE TABLE 혈압기록 (
    기록번호 INTEGER PRIMARY KEY AUTOINCREMENT,  -- 기록마다 자동으로 붙는 번호
    날짜     TEXT NOT NULL,                      -- '2027-01-05' 모양의 글자
    수축기   INTEGER NOT NULL,                   -- 위 숫자 (mmHg)
    이완기   INTEGER NOT NULL,                   -- 아래 숫자 (mmHg)
    메모     TEXT                                -- 비워 둬도 된다
);
INSERT INTO 혈압기록 (날짜, 수축기, 이완기, 메모) VALUES ('2027-01-05', 128, 82, '아침');
INSERT INTO 혈압기록 (날짜, 수축기, 이완기, 메모) VALUES ('2027-01-06', 122, 79, NULL);
INSERT INTO 혈압기록 (날짜, 수축기, 이완기, 메모) VALUES ('2027-01-07', 135, 88, '운동 후');
SELECT * FROM 혈압기록 ORDER BY 날짜;
