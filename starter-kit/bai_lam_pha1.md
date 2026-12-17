# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên:** Nguyễn Võ Gia Hân
- **Lớp:** CNTT5
- **Link repository:** https://github.com/NgVoGiaHan/HCM-K25-CNTT5_CTDL-GT_H01
- **Hệ điều hành (Windows/macOS):** Windows
- **Phiên bản Python (gõ `python --version`):**3.10.11

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_khach_tiem | O(n) |Vòng lặp for duyệt từng khách, trường hợp xấu nhất là không có mã nên phải duyệt hết n khách |
| loc_trung | O(n^2) |Vòng for chạy n lần, mỗi lần 'not in ket_qua' quét list mất O(n) |
| goi_het | O(n^2) |While chạy n lần, mỗi lần chạy pop(O) phải dồn cả list trên mất O(n) |

## 4.2. Hàng khách tiêm chờ tiêm

> Chấm trực tiếp trên file vaxpoint/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [X] enqueue
- [X] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [X] size

## 4.3. Lịch tiêm có nút Hoàn tác

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [X] huy_tiem
- [X] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [X] hoan_tac đẩy thao tác vào _lam_lai
- [X] lam_lai
- [X] dat_tiem, huy_tiem xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file vaxpoint/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
la_doi_xung("abba")
```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range
```

### b) Nguyên nhân

(Viết 1-2 câu – xoá dòng này)
