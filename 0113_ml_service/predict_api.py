# predict_api.py - 저장한 혈압 예측 모델을 API로 내보내기
# 먼저: 01_bp_regression.ipynb 를 끝까지 실행해 model/bp_model.joblib 을 만든다
# 실행: 이 폴더에서  fastapi dev predict_api.py
# 확인: http://127.0.0.1:8000/docs 에서 POST /predict
# 주의: 수업용 가상 자료로 만든 연습 모델이다. 진단에 쓰지 않는다.

from pathlib import Path
from typing import Literal

import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="혈압 예측 API (수업용)")

MODEL_PATH = Path(__file__).parent / "model" / "bp_model.joblib"

# 서버가 켜질 때 모델을 한 번만 읽어 둔다. 요청마다 읽으면 느리다.
model = joblib.load(MODEL_PATH)


# 받을 값: 사람이 알아보기 쉬운 키·몸무게·성별로 받고, 모델이 쓰는 모양(BMI, 0/1)은 서버가 만든다
class PersonIn(BaseModel):
    age: int = Field(ge=20, le=90, description="나이 (20~90)")
    height_cm: float = Field(gt=100, lt=230, description="키 cm")
    weight_kg: float = Field(gt=20, lt=250, description="몸무게 kg")
    sex: Literal["남", "여"] = Field(description="성별: 남 또는 여")
    smoker: bool = Field(default=False, description="흡연 여부")


@app.get("/")
def home():
    return {"message": "POST /predict 로 나이, 키, 몸무게, 성별, 흡연 여부를 보내면 수축기혈압을 예측합니다"}


# POST /predict : 한 사람의 수축기혈압 예측
@app.post("/predict")
def predict(p: PersonIn):
    # ① 노트북에서 한 것과 똑같이 BMI를 만들고 글자를 0/1로 바꾼다
    bmi = p.weight_kg / (p.height_cm / 100) ** 2
    # ② 학습할 때와 같은 열 이름, 같은 순서로 한 줄짜리 표를 만든다
    row = pd.DataFrame([{
        "나이": p.age,
        "BMI": bmi,
        "남자": 1 if p.sex == "남" else 0,
        "흡연": 1 if p.smoker else 0,
    }])
    # ③ 예측. 결과는 배열이라 [0]으로 첫 값을 꺼낸다
    pred = float(model.predict(row)[0])
    return {
        "bmi": round(bmi, 1),
        "predicted_systolic": round(pred, 1),
        "note": "수업용 연습 모델의 예측값입니다. 실제 혈압은 측정해야 알 수 있습니다.",
    }
