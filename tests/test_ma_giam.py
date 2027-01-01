"""Ca nghiệm thu cho mã giảm giá, viết trước khi viết code. Đơn vị: nghìn đồng."""
import pytest
from abc_tour.bao_gia import bao_gia
from abc_tour.loi import LoiDonHang
from abc_tour.ma_giam import ap_ma_giam


@pytest.mark.parametrize("tong, ma, ngay, can", [
    (2500, "HE2026", "2026-07-01", 2250),      # giảm 10%, chưa chạm mức tối đa
    (5000, "HE2026", "2026-07-01", 4500),      # đúng bằng mức tối đa 500
    (13980, "HE2026", "2026-07-01", 13480),    # 10% là 1398, chỉ được giảm 500
    (8880, "HE2026", "2026-07-01", 8380),
    (3290, "HE2026", "2026-07-01", 2960),      # giảm 329, làm tròn còn 2960
    (2500, "HE2026", "2026-08-31", 2250),      # ngày cuối vẫn dùng được
    (2500, "TET2027", "2027-02-10", 2130),     # giảm 15% còn 2125, làm tròn 2130
])
def test_tinh_dung(tong, ma, ngay, can):
    assert ap_ma_giam(tong, ma, ngay) == can


@pytest.mark.parametrize("tong, ma, ngay", [
    (2500, "HE2026", "2026-09-01"),            # quá hạn một ngày
    (2500, "KHONGCO", "2026-07-01"),           # mã không có
    (2500, "HE2026", "01/07/2026"),            # ngày sai định dạng
    (-100, "HE2026", "2026-07-01"),            # tổng tiền âm
])
def test_bao_loi(tong, ma, ngay):
    with pytest.raises(LoiDonHang):
        ap_ma_giam(tong, ma, ngay)


def test_bao_gia_co_ma():
    assert bao_gia("HL01", 2, ma_giam="HE2026", ngay_dat="2026-07-01") == (
        "Tour Hạ Long 2 ngày, 2 người lớn, 0 trẻ em: 4.500.000đ (đã áp mã HE2026, giá gốc 5.000.000đ)")


def test_bao_gia_thieu_ngay_dat():
    with pytest.raises(LoiDonHang):
        bao_gia("HL01", 2, ma_giam="HE2026")
