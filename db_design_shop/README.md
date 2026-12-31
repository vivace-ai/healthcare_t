# 쇼핑몰로 배우는 DB 설계

요구사항 분석부터 ERD, 정규화, MySQL 테이블 생성과 검증까지 쇼핑몰 하나로 따라가는 DB 설계 실습 자료입니다.

- 교안: `shop_db_design.pdf` (교안 안의 GitHub 주소 대신 이 폴더를 씁니다)
- 실습 SQL: `sql/` 폴더 (교안 9쪽 폴더 그림의 `sql/`과 같습니다)
- 교안 그림: `images/` 폴더 (노션 수업 페이지에서 불러 씁니다)
- 실습 준비(MySQL·Workbench 설치, ERDCloud 로그인): 노션 「DB 실습 준비」 페이지

## sql 폴더

| 파일 | 하는 일 | 교안 |
| --- | --- | --- |
| `00_first_practice.sql` | 첫 테이블 두 개 만들기 (비교용) | 7-2 |
| `01_schema.sql` | 쇼핑몰 데이터베이스 `shop`과 테이블 10개 만들기 | 7-3 |
| `02_sample_data.sql` | 연습용 가상 데이터 넣기 | 7-3 |
| `03_check_queries.sql` | 요구사항대로 조회되는지 확인 | 7-4 |
| `04_constraint_test.sql` | 잘못된 데이터를 막는지 확인 (오류가 나야 정상) | 7-6 |
| `05_challenge_answer.sql` | 찜하기·쿠폰 예시 답안 | 8-2 |
| `06_key_experiment.sql` | 이메일 기본키와 회원번호 기본키 비교 | 7-8 |
| `07_option_answer.sql` | 상품 옵션 예시 답안 | 8-2 |
| `08_library_answer.sql` | 작은 도서관 예시 답안 | 8-1 |
| `erdcloud_import.sql` | ERDCloud 가져오기용 | 6-6 |

## 받는 곳

**Windows** (PowerShell)

```powershell
cd C:/healthcare
git pull
```

**macOS** (터미널)

```bash
cd ~/healthcare
git pull
```

받은 뒤 `C:\healthcare\db_design_shop\sql`(맥은 `~/healthcare/db_design_shop/sql`)에 파일 10개가 있으면 됩니다.

<sub>원본: [sinaboro/shopping-mall-erd](https://github.com/sinaboro/shopping-mall-erd)</sub>
