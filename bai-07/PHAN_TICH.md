# Phân tích và thiết kế: đối soát VNPAY

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không nhập | `Hệ thống: <n> giao dịch, tổng <tiền>`<br>`Ngân hàng: <m> giao dịch, tổng <tiền>` | Sổ rỗng: `0 giao dịch, tổng 0đ` |
| 2 | `book_choice` (`"1"`/`"2"`), `code_text` (`str`), `amount_text` (`int > 0`) | `Đã thêm <MÃ> <tiền>. Sổ có <n> giao dịch.` | `Lỗi: Mã giao dịch phải gồm VP và 4 chữ số trở lên`<br>`Lỗi: Mã <MÃ> đã có trong sổ`<br>`Lỗi: Số tiền phải là số nguyên dương` |
| 3 | `sol_choice` (`"1"`/`"2"`) | 3 dòng: `Chỉ có ở hệ thống: ...`, `Chỉ có ở ngân hàng: ...`, `Lệch số tiền: ...` | Nhóm/sổ rỗng in `(không có)` |
| 4 | Không nhập | Bảng `n | giải pháp 1 (ms) | giải pháp 2 (ms)` | Không có |
| Menu chính, menu phụ | `choice` (`str`) | Chính `1`..`5` (`5`: `Đã lưu biên bản đối soát. Tạm biệt!`); Phụ `1`/`2` | Chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`<br>Phụ: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình
Khởi tạo `system, bank = make_books()` -> lặp in menu chính, đọc `choice` (`1-5`) -> gọi hàm chức năng (`summary`, `add_menu`, `reconcile_menu`, `benchmark_menu`), bắt `ValueError` khi nhập sai -> chọn `5` thì thoát.

## 3. Hai giải pháp đối soát

### Giải pháp 1
Duyệt từng giao dịch ở sổ này và tìm kiếm tuyến tính trong toàn bộ sổ kia để phân loại thiếu/lệch tiền, sau đó sắp xếp 3 nhóm kết quả.
- *Mẫu:* `VP1005` không có ở `bank` -> `only_sys`; `VP1004` không có ở `system` -> `only_bank`; `VP1003` lệch `89.000đ` vs `98.000đ` -> `diff`.
- *Mã giả:* `for tx in system: tìm tuyến tính trong bank` -> `for tx in bank: tìm tuyến tính trong system` -> `sort 3 list`.

### Giải pháp 2
Chuyển `system` và `bank` thành 2 `dict` (`mã -> tiền`) để tra cứu $O(1)$, duyệt khóa phân loại sai lệch rồi sắp xếp đầu ra.
- *Mẫu:* Tạo `sys_map`, `bank_map` -> kiểm tra `code not in bank_map` (`VP1005`), `code not in sys_map` (`VP1004`), `sys_map[c] != bank_map[c]` (`VP1003`).
- *Mã giả:* `sys_map = dict(system); bank_map = dict(bank)` -> lọc `only_sys`, `only_bank`, `diff` theo khóa `dict` -> `sorted(...)`.

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | Chậm: $O(n^2)$ | Rất nhanh: $O(n \log n)$ (đối soát $O(n)$ + sort) |
| Bộ nhớ phụ | $O(k)$ | $O(n + m)$ (lưu thêm 2 `dict`) |
| Độ dễ đọc | Vòng lặp lồng nhau dài | Ngắn gọn, trực quan |
| Dễ bảo trì | Khó mở rộng | Dễ mở rộng quy tắc đối chiếu |
| Phù hợp ngày sale | Không đạt (quá giờ chốt sổ) | Đạt (< 0.1s cho 100.000 GD) |

Phiên bản Python, máy đo: Python 3.10

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 69.29 | 0.74 |
| 2.000 | 288.76 | 1.59 |
| 4.000 | 1234.43 | 8.73 |

Lựa chọn và lý do: Chọn **Giải pháp 2** vì tốc độ $O(n \log n)$ nhanh hơn hàng trăm lần so với $O(n^2)$, xử lý 100.000 giao dịch dưới 2 giây giúp chốt sổ đúng hạn.