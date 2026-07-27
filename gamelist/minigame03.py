# 로또번호 미니게임 함수 분리
import random


# 사용자 번호 입력
def get_user_numbers():
    numbers = []

    print("1부터 45까지 숫자 6개를 입력하세요.")

    while len(numbers) < 6:
        num = int(input(f"{len(numbers) + 1}번째 번호: "))

        if num < 1 or num > 45:
            print("⚠️ 1부터 45 사이의 숫자를 입력하세요.")

        elif num in numbers:
            print("⚠️ 이미 입력한 번호입니다.")

        else:
            numbers.append(num)

    return numbers


# 당첨 번호 생성
def make_lotto_numbers():
    return random.sample(range(1, 46), 6)


# 맞은 번호 개수 확인
def count_matching_numbers(user_numbers, lotto_numbers):
    count = 0

    for num in user_numbers:
        if num in lotto_numbers:
            count += 1

    return count


# 결과 판정
def check_result(count):
    if count == 6:
        return "🎉 1등입니다!"

    elif count == 5:
        return "🥳 2등입니다!"

    elif count == 4:
        return "😊 3등입니다!"

    elif count == 3:
        return "🙂 4등입니다!"

    else:
        return "😢 아쉽네요. 다음 기회에!"


# 게임 실행
def minigame03():
    print()
    print("======================")
    print("     🎰 로또 게임")
    print("======================")

    user_numbers = get_user_numbers()
    lotto_numbers = make_lotto_numbers()

    user_numbers.sort()
    lotto_numbers.sort()

    matching_count = count_matching_numbers(
        user_numbers,
        lotto_numbers
    )

    print("\n내 번호:", user_numbers)
    print("당첨 번호:", lotto_numbers)
    print("맞은 번호:", matching_count, "개")
    print(check_result(matching_count))


# 이 파일을 직접 실행했을 때만 게임 실행
if __name__ == "__main__":
    minigame03()