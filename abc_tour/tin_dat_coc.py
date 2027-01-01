"""Soạn tin nhắn đặt cọc gửi khách."""
from datetime import date

from abc_tour.du_lieu import TOUR
from abc_tour.loi import LoiDonHang
from abc_tour.tien import hien_thi


def soan_tin_dat_coc(ma_tour, ket_qua):
    """ket_qua là dict do tinh_dat_coc trả về."""
    if ma_tour not in TOUR:
        raise LoiDonHang(f"Không có tour {ma_tour}")
    ten = TOUR[ma_tour]["ten"]
    if ket_qua["con_lai"] == 0:
        return f"Tour {ten}: thanh toán đủ {hien_thi(ket_qua['coc'])} khi đặt"
    han = date.fromisoformat(ket_qua["han_tra"]).strftime("%d/%m/%Y")
    return (f"Tour {ten}: đặt cọc {hien_thi(ket_qua['coc'])}, "
            f"còn lại {hien_thi(ket_qua['con_lai'])}, trả trước ngày {han}")
