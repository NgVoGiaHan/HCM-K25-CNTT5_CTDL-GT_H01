"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục vaxpoint: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_khach_tiem_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("KT-111")
    q.enqueue("KT-222")
    q.enqueue("KT-333")

    assert q.roi_hang("KT-333") is True
    q.enqueue("KT-444")

    assert q.to_list() == ["KT-111", "KT-222", "KT-444"]
    assert q.size() == 3


def test_roi_khach_tiem_dau_hang():
    q = LinkedQueue()
    q.enqueue("KT-111")
    q.enqueue("KT-222")

    assert q.roi_hang("KT-111") is True
    assert q.dequeue() == "KT-222"
    assert q.is_empty() is True