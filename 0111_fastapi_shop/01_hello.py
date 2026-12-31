# 01_hello.py - FastAPI 첫 서버
# 실행: 이 파일이 있는 폴더에서  fastapi dev 01_hello.py
# 확인: 브라우저에서 http://127.0.0.1:8000  과  http://127.0.0.1:8000/docs
# 끄기: 터미널에서 Ctrl + C

from fastapi import FastAPI

# 서버 프로그램 하나를 만든다. fastapi 명령은 app이라는 이름을 찾아 실행한다.
app = FastAPI(title="우리 쇼핑몰 API")


# GET /  : 누군가 주소 맨 앞(/)을 열면 아래 함수가 실행된다.
@app.get("/")
def home():
    # 파이썬 딕셔너리를 돌려주면 FastAPI가 JSON으로 바꿔서 보낸다.
    return {"message": "우리 쇼핑몰 API에 오신 것을 환영합니다"}


# GET /hello/{name} : 주소의 {name} 자리에 들어온 글자가 name 변수로 들어온다.
# 예) /hello/영희  →  {"message": "영희님 안녕하세요"}
@app.get("/hello/{name}")
def hello(name: str):
    return {"message": f"{name}님 안녕하세요"}
