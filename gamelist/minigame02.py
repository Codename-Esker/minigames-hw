# 업다운 게임 함수 분리
import random


# 정답 숫자 생성
def make_answer():
    return random.randint(1, 50)


# 정답 확인
def check_answer(answer, guess):
    if guess < answer:
        return "Up"
    elif guess > answer:
        return "Down"
    else:
        return "정답입니다!"


# 게임 실행
def minigame02():
    print()
    print("================================")
    print("        🔢 Up & Down 게임")
    print("================================")
    print("1부터 50 사이의 숫자를 맞춰보세요!")

    answer = make_answer()

    while True:
        guess = int(input("숫자를 입력하세요: "))

        result = check_answer(answer, guess)
        print(result)

        if result == "정답입니다!":
            break


# 이 파일을 직접 실행했을 때만 게임 실행
if __name__ == "__main__":
    minigame02()