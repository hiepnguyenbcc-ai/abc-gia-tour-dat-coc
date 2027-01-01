"""Soạn tin nhắn báo giá gửi khách."""
from abc_tour.du_lieu import TOUR
from abc_tour.ma_giam import ap_ma_giam
from abc_tour.tien import hien_thi
from abc_tour.tinh_gia import tinh_gia


def bao_gia(ma_tour, nguoi_lon, tre_em=0, ma_giam=None, ngay_dat=None):
    tong = tinh_gia(ma_tour, nguoi_lon, tre_em)
    dau = f"Tour {TOUR[ma_tour]['ten']}, {nguoi_lon} người lớn, {tre_em} trẻ em: "
    if ma_giam is None:
        return dau + hien_thi(tong)
    con_lai = ap_ma_giam(tong, ma_giam, ngay_dat)
    return f"{dau}{hien_thi(con_lai)} (đã áp mã {ma_giam}, giá gốc {hien_thi(tong)})"
