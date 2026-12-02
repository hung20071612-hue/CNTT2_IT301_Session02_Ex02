import timeit

SAMPLE_SYSTEM = [["VP1001", 150000], ["VP1002", 2300000], ["VP1003", 89000], ["VP1005", 560000], ["VP1006", 1200000]]
SAMPLE_BANK = [["VP1006", 1200000], ["VP1001", 150000], ["VP1003", 98000], ["VP1004", 45000], ["VP1002", 2300000]]


def make_books():
    return [tx[:] for tx in SAMPLE_SYSTEM], [tx[:] for tx in SAMPLE_BANK]


def make_big_books(n):
    system = [[f"VP{(k * 7919) % (n + 17):07d}", 10000 + k] for k in range(n)]
    bank = [[code, amount + (1 if k % 97 == 0 else 0)] for k, (code, amount) in enumerate(system) if k % 50]
    bank.reverse()
    return system, bank


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def add_tx(book, code_text, amount_text):
    ma = code_text.strip().upper()
    if not ma.startswith("VP") or len(ma) < 6 or not ma[2:].isdigit():
        raise ValueError("Mã giao dịch phải gồm VP và 4 chữ số trở lên")

    for tx in book:
        if tx[0] == ma:
            raise ValueError(f"Mã {ma} đã có trong sổ")

    chuoi_tien = amount_text.strip()
    if not chuoi_tien.isdigit() or int(chuoi_tien) <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    giao_dich_moi = [ma, int(chuoi_tien)]
    book.append(giao_dich_moi)
    return giao_dich_moi


def summary(book):
    tong_tien = 0
    for tx in book:
        tong_tien += tx[1]
    return len(book), tong_tien


def reconcile_v1(system, bank):
    chi_he_thong = []
    chi_ngan_hang = []
    lech_tien = []

    for tx_sys in system:
        tim_thay = False
        for tx_bank in bank:
            if tx_sys[0] == tx_bank[0]:
                tim_thay = True
                if tx_sys[1] != tx_bank[1]:
                    lech_tien.append((tx_sys[0], tx_sys[1], tx_bank[1]))
                break
        if not tim_thay:
            chi_he_thong.append(tx_sys[0])

    for tx_bank in bank:
        tim_thay = False
        for tx_sys in system:
            if tx_bank[0] == tx_sys[0]:
                tim_thay = True
                break
        if not tim_thay:
            chi_ngan_hang.append(tx_bank[0])

    chi_he_thong.sort()
    chi_ngan_hang.sort()
    lech_tien.sort()
    return chi_he_thong, chi_ngan_hang, lech_tien


def reconcile_v2(system, bank):
    map_sys = dict(system)
    map_bank = dict(bank)

    chi_he_thong = []
    chi_ngan_hang = []
    lech_tien = []

    for ma, tien_sys in map_sys.items():
        if ma not in map_bank:
            chi_he_thong.append(ma)
        elif tien_sys != map_bank[ma]:
            lech_tien.append((ma, tien_sys, map_bank[ma]))

    for ma in map_bank:
        if ma not in map_sys:
            chi_ngan_hang.append(ma)

    chi_he_thong.sort()
    chi_ngan_hang.sort()
    lech_tien.sort()
    return chi_he_thong, chi_ngan_hang, lech_tien


def benchmark(sizes, number=1):
    ket_qua = []
    for n in sizes:
        s, b = make_big_books(n)
        ms1 = timeit.timeit(lambda: reconcile_v1(s, b), number=number) / number * 1000
        ms2 = timeit.timeit(lambda: reconcile_v2(s, b), number=number) / number * 1000
        ket_qua.append((n, ms1, ms2))
    return ket_qua