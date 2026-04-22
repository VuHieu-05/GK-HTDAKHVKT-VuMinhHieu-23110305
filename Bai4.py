import random
import os

MAX_TURN = 7
FILE_NAME = "highscore.txt"


def doc_ky_luc():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            try:
                return int(f.read())
            except:
                return None
    return None


def luu_ky_luc(score):
    with open(FILE_NAME, "w") as f:
        f.write(str(score))


def goi_y(number):
    if number % 2 == 0:
        return "Gợi ý: Số này là số CHẴN"
    else:
        return "Gợi ý: Số này là số LẺ"


def choi_game():
    so_may = random.randint(1, 100)
    ky_luc = doc_ky_luc()

    print("TRÒ CHƠI ĐOÁN SỐ (1-100)")
    
    if ky_luc:
        print(f"Kỷ lục hiện tại: {ky_luc} lượt")

    print(goi_y(so_may))

    for luot in range(1, MAX_TURN + 1):
        try:
            guess = int(input(f"Lượt {luot}/{MAX_TURN} - Nhập số bạn đoán: "))
        except ValueError:
            print("Vui lòng nhập số hợp lệ!")
            continue

        if guess == so_may:
            print(f"Chúc mừng! Bạn đoán đúng sau {luot} lượt.")

            # Kiểm tra kỷ lục
            if ky_luc is None or luot < ky_luc:
                print("🔥 Bạn đã lập kỷ lục mới!")
                luu_ky_luc(luot)
            return

        elif guess < so_may:
            print("Số cần tìm LỚN HƠN")
        else:
            print("Số cần tìm NHỎ HƠN")

    print(f"Bạn đã hết lượt! Số đúng là: {so_may}")


# ===== CHẠY GAME =====
choi_game()