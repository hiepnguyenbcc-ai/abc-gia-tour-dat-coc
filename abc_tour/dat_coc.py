"""Tính tiền đặt cọc và hạn trả nốt. Đơn vị: nghìn đồng."""
from datetime import date, timedelta

from abc_tour.du_lieu import DAT_COC
from abc_tour.loi import LoiDonHang
from abc_tour.tien import lam_tron


def _doc_ngay(chuoi):
    try:
        return date.fromisoformat(chuoi)
    except (TypeError, ValueError):
        raise LoiDonHang(f"Ngày không hợp lệ: {chuoi}") from None


def tinh_dat_coc(tong_tien, ngay_dat, ngay_khoi_hanh):
    """Trả về dict coc, con_lai, han_tra theo docs/dac_ta_dat_coc.md."""
    dat, di = _doc_ngay(ngay_dat), _doc_ngay(ngay_khoi_hanh)
    if tong_tien <= 0:
        raise LoiDonHang("Tổng tiền phải lớn hơn 0")
    so_ngay = (di - dat).days                                    # QT1
    if so_ngay < 0:
        raise LoiDonHang("Ngày đặt sau ngày khởi hành")
    han_truoc = DAT_COC["han_truoc_ngay"]
    if so_ngay <= han_truoc:                                     # QT4
        coc = tong_tien
    else:                                                        # QT2, QT3
        coc = lam_tron(tong_tien * DAT_COC["phan_tram"] / 100)
        coc = min(max(coc, DAT_COC["toi_thieu"]), tong_tien)
    con_lai = tong_tien - coc                                    # QT6
    han = (di - timedelta(days=han_truoc)).isoformat() if con_lai else None      # QT5
    return {"coc": coc, "con_lai": con_lai, "han_tra": han}
