# Đặc tả: đặt cọc và hạn thanh toán

**Mục tiêu:** nhân viên nhập tổng tiền, ngày đặt và ngày khởi hành; nhận số tiền cọc, số còn lại, hạn trả nốt và tin nhắn gửi khách.

**Ngoài phạm vi:** thu tiền thật, nhắc nợ tự động, trả góp nhiều đợt, hoàn cọc khi hủy.

Các con số 30%, 1 triệu và 7 ngày là giả định cho bài tập, phòng kinh doanh phải duyệt trước khi dùng thật.

## Quy tắc
- QT1. Số ngày còn lại = ngày khởi hành - ngày đặt.
- QT2. Còn từ 8 ngày trở lên: cọc 30% tổng tiền, qua `lam_tron()`.
- QT3. Tiền cọc tối thiểu 1000 nghìn đồng, nhưng không vượt quá tổng tiền.
- QT4. Còn từ 0 đến 7 ngày: trả đủ 100% ngay khi đặt, số còn lại là 0.
- QT5. Hạn trả nốt = ngày khởi hành trừ 7 ngày. Không còn tiền phải trả thì hạn là `None`.
- QT6. Tiền cọc + số còn lại luôn đúng bằng tổng tiền.
- QT7. Ngày đặt sau ngày khởi hành, ngày sai định dạng, hoặc tổng tiền không lớn hơn 0: raise `LoiDonHang`. Kiểm tra trước mọi quy tắc khác.
- QT8. Tin nhắn ghi tên tour, tiền cọc, số còn lại và hạn trả dạng ngày/tháng/năm. Trả đủ ngay thì dùng mẫu thứ hai.

## Hợp đồng giữa các thành phần
1. Trong `abc_tour/du_lieu.py`: `DAT_COC = {"phan_tram": 30, "toi_thieu": 1000, "han_truoc_ngay": 7}`
2. `tinh_dat_coc(tong_tien, ngay_dat, ngay_khoi_hanh)` trong `abc_tour/dat_coc.py`
   - Vào: tong_tien là số nguyên, nghìn đồng; ngày là chuỗi "2026-07-01".
   - Ra: dict có đúng 3 khóa `coc` (int), `con_lai` (int), `han_tra` (chuỗi "2026-07-24" hoặc `None`).
3. `soan_tin_dat_coc(ma_tour, ket_qua)` trong `abc_tour/tin_dat_coc.py`
   - Vào: ket_qua là dict do `tinh_dat_coc` trả về. Mã tour không có trong TOUR thì raise `LoiDonHang`.
   - Ra: chuỗi theo đúng một trong hai mẫu:
     - `Tour Hạ Long 2 ngày: đặt cọc 1.500.000đ, còn lại 3.500.000đ, trả trước ngày 24/07/2026`
     - `Tour Hạ Long 2 ngày: thanh toán đủ 5.000.000đ khi đặt`

## Tiêu chí nghiệm thu
| Mã | Quy tắc | Khi | Thì |
|---|---|---|---|
| NT1 | QT1, QT2, QT5, QT6 | tổng 5000, đặt 01/07, đi 31/07 | cọc 1500, còn 3500, hạn 2026-07-24 |
| NT2 | QT2, QT5 | còn đúng 8 ngày (đi 09/07) | cọc 1500, còn 3500, hạn 2026-07-02 |
| NT3 | QT4, QT5 | còn đúng 7 ngày (đi 08/07) | cọc 5000, còn 0, hạn None |
| NT4 | QT4 | đi ngay trong ngày đặt | cọc 5000, còn 0, hạn None |
| NT5 | QT3 | tổng 2500, 30% là 750 | cọc 1000, còn 1500 |
| NT6 | QT3 | tổng 800, nhỏ hơn mức tối thiểu | cọc 800, còn 0, hạn None |
| NT7 | QT2, QT6 | tổng 8880, 30% là 2664 | cọc 2660, còn 6220 |
| NT8 | QT7 | ngày đặt sau ngày đi | báo LoiDonHang |
| NT9 | QT7 | tổng tiền 0 | báo LoiDonHang |
| NT10 | QT7 | ngày viết "31/07/2026" | báo LoiDonHang |
| NT11 | QT8 | kết quả của NT1, tour HL01 | đúng mẫu tin thứ nhất |
| NT12 | QT8 | kết quả của NT3, tour HL01 | đúng mẫu tin thứ hai |
| NT13 | QT8 | mã tour XX99 | báo LoiDonHang |
