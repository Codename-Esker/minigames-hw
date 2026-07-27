# 가위바위보 게임 함수분리
import random


# 컴퓨터의 선택
def computer_choice():
    return random.choice(["가위", "바위", "보"])


# 사용자의 선택
def user_choice():
    return input("가위, 바위, 보 중 하나를 입력하세요: ")


# 승부 판정
def check_winner(user, computer):
    if user == computer:
        return "무승부!"

    elif (user == "가위" and computer == "보") or \
         (user == "바위" and computer == "가위") or \
         (user == "보" and computer == "바위"):
        return "당신이 이겼습니다!"

    elif user in ["가위", "바위", "보"]:
        return "컴퓨터가 이겼습니다!"

    else:
        return "잘못 입력했습니다."


# 게임 실행
def minigame01():
    print()
    print("===== 가위바위보 게임 =====")

    user = user_choice()
    computer = computer_choice()

    print("컴퓨터:", computer)
    print("나:", user)

    result = check_winner(user, computer)
    print(result)


# 이 파일을 직접 실행했을 때만 게임 실행
if __name__ == "__main__":
    minigame01()