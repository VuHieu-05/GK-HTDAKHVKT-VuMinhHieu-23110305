def chuan_hoa_ten(ten):
    tu = ten.strip().split()
    tu_chuan = [word.capitalize() for word in tu]
    return " ".join(tu_chuan)


def sap_xep_theo_ten(danh_sach):
    return sorted(danh_sach, key=lambda x: x.split()[-1])

ds = [
    " nguYen vaN a ",
    "tRAn   tHi b",
    "  le  van   c  ",
    "PHam   thi    d"
]

ds_chuan = [chuan_hoa_ten(ten) for ten in ds]

ds_sap_xep = sap_xep_theo_ten(ds_chuan)

print("Danh sách sau khi chuẩn hóa:")
for ten in ds_chuan:
    print(ten)

print("\nDanh sách sau khi sắp xếp theo tên:")
for ten in ds_sap_xep:
    print(ten)