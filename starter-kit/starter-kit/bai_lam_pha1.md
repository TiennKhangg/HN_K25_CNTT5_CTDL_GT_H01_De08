# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên:** Ngô Tiến Khang
- **Lớp:** CNTT5
- **Link repository:** https://github.com/TiennKhangg/HN_K25_CNTT5_CTDL_GT_H01_De08
- **Hệ điều hành (Windows/macOS):** Windows
- **Phiên bản Python (gõ `python --version`):**Python 3.14.5

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
| tim_don_giat | O(n) | Vòng lặp for duyệt qua tối đa toàn bộ n phần tử của ds_don_giat khi mã đơn giặt ở cuối danh sách hoặc không có|
| loc_trung | O(n^2) | Vòng lặp ngoài chạy n lần, mỗi lần kiểm tra kết quả phải duyệt tuyến tính qua danh sách tối đa n phần tử. |
| goi_het | O(n^2) | Vòng lặp while chạy n lần, mỗi lần gọi ds_cho.pop(0) trên list mất O(n) để dịch chuyển các phần tử còn lại. |

## 4.2. Hàng đơn giặt chờ giặt

> Chấm trực tiếp trên file cleanpro/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x] size

## 4.3. Lịch nhận đồ có nút Hoàn tác

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [x] huy_nhan
- [x] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [x] hoan_tac đẩy thao tác vào _lam_lai
- [x] lam_lai
- [x] dat_nhan, huy_nhan xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file cleanpro/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi


### b) Tên lỗi Python báo

```text
IndexError: string index out of range
```

### b) Nguyên nhân

Điều kiện dừng ban đầu chỉ kiểm tra len(ma) == 1, nên với chuỗi đối xứng độ dài chẵn hoặc chuỗi rỗng, đệ quy cắt dần đến chuỗi rỗng có len(ma) == 0 rồi truy cập ma[0] gây ra IndexError.
