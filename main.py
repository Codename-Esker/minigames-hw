from gamelist.minigame01 import minigame01
from gamelist.minigame02 import minigame02
from gamelist.minigame03 import minigame03
from gamelist.minigame04 import minigame04

while True:
    print()
    print("===== 🎮 미니게임 모음 =====")
    print("1. 미니게임 1")
    print("2. 미니게임 2")
    print("3. 미니게임 3")
    print("4. 미니게임 4")
    print("0. 게임 종료")
    print("============================")

    choice = input("게임을 선택하세요: ")

    if choice == "1":
        minigame01()

    elif choice == "2":
        minigame02()

    elif choice == "3":
        minigame03()

    elif choice == "4":
        minigame04()

    elif choice == "0":
        print("게임을 종료합니다.")
        break

    else:
        print("❌ 잘못된 번호입니다.")