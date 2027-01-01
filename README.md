# abc-gia-tour
Tính giá tour cho nhân viên bán hàng ABC Travel.

Quy ước của nhóm:
- Mọi số tiền là số nguyên, đơn vị NGHÌN ĐỒNG (2500 = 2,5 triệu đồng).
- Dữ liệu sai thì raise LoiDonHang, không trả về None, không print.
- Tiền sau khi nhân phần trăm phải qua lam_tron().
- Không thêm thư viện ngoài.

## Mã giảm giá
```python
from abc_tour.bao_gia import bao_gia
bao_gia("HL01", 2, ma_giam="HE2026", ngay_dat="2026-07-01")
```
Mã, phần trăm, mức giảm tối đa và ngày hết hạn nằm trong `MA_GIAM` (`abc_tour/du_lieu.py`).

Chạy kiểm thử: `python -m pytest`
