# 26일차 (1월 28일) 배포하기 ④: 파이썬으로 만든 것을 올리기

| 파일 | 내용 |
|---|---|
| `guide.md` | 오늘 수업 안내: 배포 전에 고칠 네 가지, Render 배포, 무료 서버의 한계, Streamlit |
| `practice.md` | 실습지: 배포 전후 비교, 실제 배포, 사라지는 파일 확인, Streamlit 올리기, 확인 문제 |
| `deploy_api/main.py` | **올릴 API.** 1월 12일 `01_products_db.py`를 배포할 수 있게 고친 것 |
| `deploy_api/requirements.txt` | 배포 서버가 깔 것 |
| `deploy_api/.gitignore` | `shop.db`와 `.env`를 저장소에서 막는다 |
| `deploy_app/app.py` | **올릴 화면.** 파이썬만으로 만든 수검률 보기 (Streamlit) |
| `deploy_app/requirements.txt` | 〃 |
| `deploy_app/data/checkup.json` | 1월 26일에 쓰던 그 자료 |
| `practice_answers.md` | 강사용 풀이와 진행 메모 |

사흘 동안 브라우저에서 도는 것을 올렸습니다. 오늘은 **파이썬이 도는 것**을 올립니다. 1월 12일 상품 API를 `onrender.com` 주소에 실제로 띄우고, Streamlit 화면을 `streamlit.app` 주소에 올립니다.

**준비물: 깃허브 계정.** Render와 Streamlit 모두 카드 등록 없이 씁니다.

**오늘 꼭 짚는 것**

- 포트를 `--port 8000`으로 박아 두면 **모든 요청이 502**가 됩니다. 프로그램은 멀쩡히 도는데 아무도 닿지 못합니다. 배포가 안 될 때 제일 먼저 볼 곳입니다.
- 무료 서버의 디스크는 다시 시작하면 **초기화됩니다.** 등록한 상품이 사라지는 것을 직접 봅니다. 어제 파이어베이스를 쓴 이유가 여기서 분명해집니다.
- 발표 때는 **5분 전에 주소를 열어 서버를 깨워 두세요.**

나흘 블록의 마지막 날입니다. 다음 날부터는 세미 프로젝트이고, 오늘 만든 주소를 그대로 씁니다.
