# note_v1.py — 혈압 건강 수첩 1단계: 기록을 리스트에 저장한다 (프로그램을 끄면 사라진다)
# 실행: 터미널에서  python note_v1.py

records = []   # 기록을 담을 빈 리스트. 기록 하나 = 딕셔너리 하나


def add_record():
    """날짜와 혈압을 입력받아 리스트에 넣는다"""
    day = input("날짜 (예: 2027-01-05): ")
    sys_bp = int(input("수축기 혈압 (위 숫자): "))     # input()은 글자를 주므로 int()로 숫자로 바꾼다
    dia_bp = int(input("이완기 혈압 (아래 숫자): "))
    records.append({"날짜": day, "수축기": sys_bp, "이완기": dia_bp})
    print("저장했습니다.")


def show_records():
    """지금까지의 기록을 한 줄씩 보여 준다"""
    if not records:
        print("아직 기록이 없습니다.")
        return
    for r in records:
        print(f'{r["날짜"]}  {r["수축기"]}/{r["이완기"]} mmHg')


def main():
    """메뉴를 보여 주고, 고른 번호에 맞는 함수를 부른다"""
    while True:                                     # 0을 고를 때까지 계속 돈다
        print("\n[혈압 건강 수첩]  1 기록하기  2 보기  0 끝내기")
        choice = input("번호: ")
        if choice == "1":
            add_record()
        elif choice == "2":
            show_records()
        elif choice == "0":
            print("끝냅니다.")
            break
        else:
            print("0, 1, 2 가운데 하나를 고르세요.")


if __name__ == "__main__":   # 이 파일을 직접 실행할 때만 main()을 부른다
    main()
