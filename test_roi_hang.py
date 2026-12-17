"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục phonedoc: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_may_cuoi_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("BH-111")
    q.enqueue("BH-222")
    q.enqueue("BH-333")

    kq = q.roi_hang("BH-333")

    assert kq == True
    assert q.to_list() == ["BH-111", "BH-222"]
    assert q.size() == 2
    assert q.tail.value == "BH-222"

    # Kiểm tra tail sau khi xóa vẫn thêm được máy mới
    q.enqueue("BH-444")
    assert q.to_list() == ["BH-111", "BH-222", "BH-444"]


def test_roi_may_dau_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("BH-111")
    q.enqueue("BH-222")
    q.enqueue("BH-333")

    kq = q.roi_hang("BH-111")

    assert kq == True
    assert q.to_list() == ["BH-222", "BH-333"]
    assert q.size() == 2
    assert q.head.value == "BH-222"
    