# 15일차 (1월 13일) 오후: 혈압 예측 모델을 만들어 API로 내보내기

| 파일 | 내용 |
|---|---|
| `guide.md` | 오늘 수업 안내: 분류와 회귀, 노트북 진행, 예측 API, 세미 프로젝트 미리 보기 |
| `01_bp_regression.ipynb` | 건강검진 자료로 수축기혈압 예측(선형회귀), 평가, 모델 저장 |
| `predict_api.py` | 저장한 모델을 불러와 `POST /predict`로 예측하는 FastAPI 서버 |
| `data/checkup_clean.csv` | 수업용 가상 건강검진 자료 (1/4와 같은 파일) |
| `images/` | 수업 그림 |

순서: 노트북을 끝까지 실행해 `model/bp_model.joblib`을 만든 뒤 → 이 폴더에서 `fastapi dev predict_api.py` → `http://127.0.0.1:8000/docs`

모델 파일은 각자 노트북으로 만들므로 저장소에는 올리지 않습니다. 수업용 연습 모델이며 진단에 쓰지 않습니다.
