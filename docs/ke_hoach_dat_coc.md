# Kế hoạch giao cho AI: đặt cọc và hạn thanh toán

Mỗi nhiệm vụ chỉ sửa một tệp. Làm xong, chấm đạt rồi mới ghi nhận và sang nhiệm vụ sau.

| Mã | Việc | Tệp | Quy tắc | Cần có trước | Xong khi đạt |
|---|---|---|---|---|---|
| NV0 | Viết 13 tiêu chí thành kiểm thử | `tests/test_dat_coc.py` | tất cả | đặc tả đã duyệt | chạy ra, đang hỏng hết |
| NV1 | Thêm bảng `DAT_COC` | `abc_tour/du_lieu.py` | QT2, QT3, QT5 | NV0 | khớp hợp đồng 1, không xóa dòng cũ |
| NV2 | Viết `tinh_dat_coc` | `abc_tour/dat_coc.py` | QT1 đến QT7 | NV1 | NT1 đến NT10 |
| NV3 | Viết `soan_tin_dat_coc` | `abc_tour/tin_dat_coc.py` | QT8 | NV2 | NT11 đến NT13 và toàn bộ kiểm thử cũ |

## Câu lệnh mẫu cho mỗi nhiệm vụ
Gửi kèm: `README.md`, `du_lieu.py`, `loi.py`, `tien.py`, toàn bộ đặc tả.

> Làm đúng nhiệm vụ NV2 trong kế hoạch: viết tệp `abc_tour/dat_coc.py` có hàm `tinh_dat_coc` theo QT1 đến QT7 và hợp đồng 2. Không sửa tệp khác, không thêm thư viện, không định nghĩa lại dữ liệu đã có trong `du_lieu.py`. Chỗ nào đặc tả chưa rõ thì hỏi lại, không tự đoán.

## Khi AI làm hỏng
1. Gửi lại đúng các ca hỏng, kèm kết quả cần có và kết quả nhận được.
2. Sau mỗi lần sửa chạy lại toàn bộ kiểm thử, không chỉ ca vừa hỏng.
3. Hai lần chưa xong thì dừng, người đọc code và sửa.

## Điểm người rà soát phải xem
- Mốc 7 và 8 ngày (NT2, NT3): dấu `>` hay `>=`.
- Mức tối thiểu không được làm tiền cọc lớn hơn tổng tiền (NT6).
- Số còn lại phải lấy tổng trừ cọc, không tính riêng 70% rồi làm tròn, vì sẽ lệch tổng.
