"""Áp mã giảm giá cho một đơn."""
from datetime import date

from abc_tour.du_lieu import MA_GIAM
from abc_tour.loi import LoiDonHang
from abc_tour.tien import lam_tron


def ap_ma_giam(tong_tien, ma, ngay_dat):
    """Số tiền còn phải trả sau khi giảm, đơn vị nghìn đồng. ngay_dat dạng "2026-07-01"."""
    if tong_tien < 0:
        raise LoiDonHang("Tổng tiền không được âm")
    if ma not in MA_GIAM:
        raise LoiDonHang(f"Không có mã {ma}")
    try:
        ngay = date.fromisoformat(ngay_dat)
    except (TypeError, ValueError):
        raise LoiDonHang(f"Ngày đặt không hợp lệ: {ngay_dat}") from None
    chi_tiet = MA_GIAM[ma]
    if ngay > date.fromisoformat(chi_tiet["het_han"]):
        raise LoiDonHang(f"Mã {ma} đã hết hạn")
    giam = min(tong_tien * chi_tiet["phan_tram"] / 100, chi_tiet["toi_da"])
    return lam_tron(tong_tien - giam)
