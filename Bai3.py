def c_to_f(c):
    return (c * 9/5) + 32


def f_to_c(f):
    return (f - 32) * 5/9


def usd_to_vnd(usd, rate):
    return usd * rate


def nhap_so(thong_bao):
    while True:
        try:
            return float(input(thong_bao))
        except ValueError:
            print("Vui lòng nhập số hợp lệ!")


def menu():
    while True:
        print("\n===== MENU =====")
        print("1. Đổi C -> F")
        print("2. Đổi F -> C")
        print("3. Đổi USD -> VND")
        print("0. Thoát")

        choice = input("Chọn chức năng: ")

        if choice == "1":
            c = nhap_so("Nhập độ C: ")
            print("Kết quả: {:.2f} °F".format(c_to_f(c)))

        elif choice == "2":
            f = nhap_so("Nhập độ F: ")
            print("Kết quả: {:.2f} °C".format(f_to_c(f)))

        elif choice == "3":
            usd = nhap_so("Nhập số tiền USD: ")
            rate = nhap_so("Nhập tỷ giá (VND/USD): ")
            print("Kết quả: {:.2f} VND".format(usd_to_vnd(usd, rate)))

        elif choice == "0":
            print("Thoát chương trình.")
            break

        else:
            print("Lựa chọn không hợp lệ!")


menu()