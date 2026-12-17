"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("DG-1")
    q.enqueue("DG-2")
    q.enqueue("DG-3")

    assert q.roi_hang("DG-3") is True
    q.enqueue("DG-4")

    assert q.to_list() == ["DG-1", "DG-2", "DG-4"]
    assert q.size() == 3


def test_roi_don_giat_dau_hang():
    q = LinkedQueue()
    q.enqueue("DG-1")
    q.enqueue("DG-2")

    assert q.roi_hang("DG-1") is True
    assert q.dequeue() == "DG-2"
    assert q.is_empty() is True
