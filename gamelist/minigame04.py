# 나라별 수도 퀴즈 함수분리

def minigame04():
    print("==============================")
    print("       🌎 수도 맞히기 퀴즈")
    print("==============================")

    countries = {
        "대한민국": "서울",
        "일본": "도쿄",
        "중국": "베이징",
        "미국": "워싱턴",
        "영국": "런던",
        "프랑스": "파리",
        "독일": "베를린",
        "이탈리아": "로마",
        "호주": "캔버라",
        "캐나다": "오타와"
    }

    score = 0

    for country, capital in countries.items():
        print()
        print("문제:", country, "의 수도는?")

        answer = input("정답을 입력하세요: ")

        if answer == capital:
            print("정답입니다! 🎉")
            score += 1
        else:
            print("틀렸습니다!")
            print("정답은", capital, "입니다.")

    print()
    print("==============================")
    print("       퀴즈 종료!")
    print("       최종 점수:", score, "/", len(countries))
    print("==============================")


if __name__ == "__main__":
    minigame04()