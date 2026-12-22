"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_hang_dau_va_cuoi():
    q = LinkedQueue()
    q.enqueue("DG-101")
    q.enqueue("DG-102")
    q.enqueue("DG-103")

    assert q.roi_hang("DG-101") is True
    assert q.peek() == "DG-102"
    assert q.roi_hang("DG-103") is True
    assert q.size() == 1


def test_roi_hang_rong_va_phan_tu_duy_nhat():
    q = LinkedQueue()
    assert q.roi_hang("DG-999") is False

    q.enqueue("DG-200")
    assert q.roi_hang("DG-200") is True
    assert q.is_empty() is True
    assert q.size() == 0
