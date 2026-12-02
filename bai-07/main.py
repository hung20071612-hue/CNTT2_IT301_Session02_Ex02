from doi_soat import make_books, money, add_tx, summary, reconcile_v1, reconcile_v2, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    print()
    print("===== VNPAY - ĐỐI SOÁT CUỐI NGÀY =====")
    print("1. Xem tóm tắt hai sổ")
    print("2. Thêm giao dịch")
    print("3. Đối soát")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def print_result(result):
    chi_sys, chi_bank, lech_tien = result

    if len(chi_sys) > 0:
        print("Chỉ có ở hệ thống:", ", ".join(chi_sys))
    else:
        print("Chỉ có ở hệ thống: (không có)")

    if len(chi_bank) > 0:
        print("Chỉ có ở ngân hàng:", ", ".join(chi_bank))
    else:
        print("Chỉ có ở ngân hàng: (không có)")

    if len(lech_tien) > 0:
        ds_lech = []
        for ma, tien_s, tien_b in lech_tien:
            ds_lech.append(f"{ma} hệ thống {money(tien_s)}, ngân hàng {money(tien_b)}")
        print("Lệch số tiền:", ", ".join(ds_lech))
    else:
        print("Lệch số tiền: (không có)")


def add_menu(system, bank):
    print("1. Sổ hệ thống 2. Sao kê ngân hàng")
    chon = input("Chọn sổ: ").strip()
    if chon != "1" and chon != "2":
        print("Lựa chọn không hợp lệ.")
        return

    so_chon = system if chon == "1" else bank
    ma = input("Mã giao dịch: ")
    tien = input("Số tiền (đồng): ")
    try:
        tx = add_tx(so_chon, ma, tien)
        print(f"Đã thêm {tx[0]} {money(tx[1])}. Sổ có {len(so_chon)} giao dịch.")
    except ValueError as loi:
        print(f"Lỗi: {loi}")


def reconcile_menu(system, bank):
    print("1. Giải pháp 1 2. Giải pháp 2")
    chon = input("Chọn giải pháp: ").strip()
    if chon == "1":
        print_result(reconcile_v1(system, bank))
    elif chon == "2":
        print_result(reconcile_v2(system, bank))
    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    p1 = None
    p2 = None
    for n, m1, m2 in benchmark(SIZES):
        r1 = f" (x{m1 / p1:.1f})" if p1 is not None else ""
        r2 = f" (x{m2 / p2:.1f})" if p2 is not None else ""
        print(f"{n} | {m1:.1f}{r1} | {m2:.1f}{r2}")
        p1 = m1
        p2 = m2


def main():
    system, bank = make_books()
    while True:
        show_menu()
        chon = input("Chọn chức năng (1-5): ").strip()
        if chon == "1":
            so_gd_sys, tong_sys = summary(system)
            so_gd_bank, tong_bank = summary(bank)
            print(f"Hệ thống: {so_gd_sys} giao dịch, tổng {money(tong_sys)}")
            print(f"Ngân hàng: {so_gd_bank} giao dịch, tổng {money(tong_bank)}")
        elif chon == "2":
            add_menu(system, bank)
        elif chon == "3":
            reconcile_menu(system, bank)
        elif chon == "4":
            benchmark_menu()
        elif chon == "5":
            print("Đã lưu biên bản đối soát. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()