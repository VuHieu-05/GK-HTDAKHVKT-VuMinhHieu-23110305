def nhap_danh_sach():
    danh_sach = []
    while True:
        ten = input("Nhập tên món hàng (nhấn Enter để kết thúc): ")
        if ten == "":
            break
        try:
            gia = float(input("Nhập giá tiền: "))
            danh_sach.append({"ten": ten, "gia": gia})
        except ValueError:
            print("Giá không hợp lệ, vui lòng nhập lại!")
    return danh_sach


def tinh_tong(danh_sach):
    return sum(item["gia"] for item in danh_sach)


def tim_max(danh_sach):
    if not danh_sach:
        return None
    return max(danh_sach, key=lambda x: x["gia"])


def ghi_file(danh_sach, tong, max_item):
    with open("ketqua.txt", "w", encoding="utf-8") as f:
        f.write("DANH SÁCH CHI TIÊU:\n")
        for item in danh_sach:
            f.write(f"{item['ten']} - {item['gia']} VND\n")

        f.write("\nTổng chi tiêu: {:.2f} VND\n".format(tong))

        if max_item:
            f.write(f"Món đắt nhất: {max_item['ten']} - {max_item['gia']} VND\n")


ds = nhap_danh_sach()

tong = tinh_tong(ds)
max_item = tim_max(ds)

ghi_file(ds, tong, max_item)

print("Đã ghi kết quả vào file ketqua.txt")