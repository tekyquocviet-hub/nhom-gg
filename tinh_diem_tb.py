def nhap_diem():
    danh_sach = []
    so_luong = int(input("Nhập số lượng sinh viên: "))

    for i in range(so_luong):
        print(f"\n--- Sinh viên thứ {i + 1} ---")
        ten = input("Nhập họ tên: ")
        toan = float(input("Điểm Toán: "))
        ly = float(input("Điểm Lý: "))
        hoa = float(input("Điểm Hóa: "))

        danh_sach.append({
            "ten": ten,
            "toan": toan,
            "ly": ly,
            "hoa": hoa,
        })
    return danh_sach


def tinh_diem_tb(toan, ly, hoa):
    dtb = round((toan + ly + hoa) / 3, 2)
    if dtb >= 8:
        xep_loai = "Giỏi"
    elif dtb >= 6.5:
        xep_loai = "Khá"
    elif dtb >= 5:
        xep_loai = "Trung bình"
    else:
        xep_loai = "Yếu"
    return dtb, xep_loai


def in_bang_diem(danh_sach_sv):
    print("\n================ BẢNG TỔNG KẾT ĐIỂM ================")
    print(f"{'Họ tên':<20} {'Toán':<6} {'Lý':<6} {'Hóa':<6} {'ĐTB':<6} {'Xếp loại'}")
    print("-" * 60)
    for sv in danh_sach_sv:
        print(
            f"{sv['ten']:<20} {sv['toan']:<6} {sv['ly']:<6} "
            f"{sv['hoa']:<6} {sv['dtb']:<6} {sv['xep_loai']}"
        )
    print("====================================================")


def main():
    danh_sach_sv = nhap_diem()
    for sv in danh_sach_sv:
        dtb, xep_loai = tinh_diem_tb(sv["toan"], sv["ly"], sv["hoa"])
        sv["dtb"] = dtb
        sv["xep_loai"] = xep_loai
    in_bang_diem(danh_sach_sv)


if __name__ == "__main__":
    main()