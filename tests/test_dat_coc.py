"""13 tiêu chí nghiệm thu trong docs/dac_ta_dat_coc.md."""
import pytest
from abc_tour.loi import LoiDonHang

DAT = "2026-07-01"


def goi(*a):
    from abc_tour.dat_coc import tinh_dat_coc
    return tinh_dat_coc(*a)


def tin(*a):
    from abc_tour.tin_dat_coc import soan_tin_dat_coc
    return soan_tin_dat_coc(*a)


@pytest.mark.parametrize("tong, di, coc, con_lai, han", [
    pytest.param(5000, "2026-07-31", 1500, 3500, "2026-07-24", id="NT1"),
    pytest.param(5000, "2026-07-09", 1500, 3500, "2026-07-02", id="NT2"),
    pytest.param(5000, "2026-07-08", 5000, 0, None, id="NT3"),
    pytest.param(5000, "2026-07-01", 5000, 0, None, id="NT4"),
    pytest.param(2500, "2026-07-31", 1000, 1500, "2026-07-24", id="NT5"),
    pytest.param(800, "2026-07-31", 800, 0, None, id="NT6"),
    pytest.param(8880, "2026-07-31", 2660, 6220, "2026-07-24", id="NT7"),
])
def test_so_tien(tong, di, coc, con_lai, han):
    assert goi(tong, DAT, di) == {"coc": coc, "con_lai": con_lai, "han_tra": han}


@pytest.mark.parametrize("tong, dat, di", [
    pytest.param(5000, "2026-07-02", "2026-07-01", id="NT8"),
    pytest.param(0, DAT, "2026-07-31", id="NT9"),
    pytest.param(5000, DAT, "31/07/2026", id="NT10"),
])
def test_bao_loi(tong, dat, di):
    with pytest.raises(LoiDonHang):
        goi(tong, dat, di)


def test_NT11():
    assert tin("HL01", {"coc": 1500, "con_lai": 3500, "han_tra": "2026-07-24"}) == (
        "Tour Hạ Long 2 ngày: đặt cọc 1.500.000đ, còn lại 3.500.000đ, trả trước ngày 24/07/2026")


def test_NT12():
    assert tin("HL01", {"coc": 5000, "con_lai": 0, "han_tra": None}) == (
        "Tour Hạ Long 2 ngày: thanh toán đủ 5.000.000đ khi đặt")


def test_NT13():
    with pytest.raises(LoiDonHang):
        tin("XX99", {"coc": 5000, "con_lai": 0, "han_tra": None})
