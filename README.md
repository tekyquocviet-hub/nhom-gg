nhóm-gg 

# Dự án Quản lý điểm sinh viên

## 1. Mô tả bài toán

Chương trình giúp nhập danh sách sinh viên kèm điểm số, tự động tính điểm trung bình và xếp loại học lực.

- **Input (Đầu vào):** Tên sinh viên và điểm các môn học (Toán, Lý, Hóa) do người dùng nhập từ bàn phím.
- **Output (Đầu ra):** Điểm trung bình, xếp loại học lực (Giỏi/Khá/Trung bình/Yếu) và bảng tổng kết in ra màn hình.

## 2. Sơ đồ gọi hàm

Toàn bộ chương trình nằm trong file `du_an.py` với luồng thực thi như sau:

- `main()` (Hàm chính chạy chương trình)
  - `nhap_diem()` → Nhập danh sách sinh viên và điểm Toán, Lý, Hóa
  - `tinh_diem_tb(toan, ly, hoa)` → Tính điểm trung bình và xếp loại học lực.
  - `in_bang_diem(danh_sach_sv)` → In bảng tổng kết điểm ra màn hình.
