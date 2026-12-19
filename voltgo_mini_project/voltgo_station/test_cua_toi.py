"""Phần 1 (AI-0): bộ kiểm thử tự viết cho FR-01, FR-02, FR-03 tập trung vào các trường hợp biên.
Chỉ dùng assert và try/except để kiểm tra ngoại lệ.
"""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


# ---------- Kiểm thử FR-01: LinkedQueue ----------
def test_queue_rong_va_ngoai_le():
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.to_list() == []
    assert q.roi_hang("51K-111.11") is False

    # dequeue trên hàng đợi rỗng phải báo IndexError("hàng đợi rỗng")
    try:
        q.dequeue()
        assert False, "Đáng lẽ phải báo IndexError khi dequeue hàng rỗng"
    except IndexError as e:
        assert str(e) == "hàng đợi rỗng"

    # peek trên hàng đợi rỗng phải báo IndexError("hàng đợi rỗng")
    try:
        q.peek()
        assert False, "Đáng lẽ phải báo IndexError khi peek hàng rỗng"
    except IndexError as e:
        assert str(e) == "hàng đợi rỗng"


def test_queue_mot_phan_tu_lay_het_roi_them_lai():
    q = LinkedQueue()
    q.enqueue("A")
    assert q.is_empty() is False
    assert q.size() == 1
    assert q.peek() == "A"
    assert q.dequeue() == "A"

    # Sau khi lấy phần tử cuối cùng: head và tail đều phải về None
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.head is None
    assert q.tail is None
    assert q.to_list() == []

    # Lấy thêm khi đã rỗng phải báo lỗi
    try:
        q.dequeue()
        assert False, "Đáng lẽ phải báo IndexError sau khi lấy hết"
    except IndexError as e:
        assert str(e) == "hàng đợi rỗng"

    # Thêm lại sau khi lấy hết phải hoạt động bình thường
    q.enqueue("B")
    q.enqueue("C")
    assert q.size() == 2
    assert q.peek() == "B"
    assert q.to_list() == ["B", "C"]
    assert q.dequeue() == "B"
    assert q.dequeue() == "C"
    assert q.head is None and q.tail is None


def test_queue_roi_hang_duy_nhat_va_dau():
    # Rời hàng khi chỉ có 1 phần tử
    q = LinkedQueue()
    q.enqueue("A")
    assert q.roi_hang("A") is True
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.head is None
    assert q.tail is None
    assert q.to_list() == []

    # Thêm lại sau khi rời phần tử duy nhất
    q.enqueue("B")
    q.enqueue("C")
    q.enqueue("D")
    assert q.to_list() == ["B", "C", "D"]

    # Rời phần tử đầu hàng
    assert q.roi_hang("B") is True
    assert q.size() == 2
    assert q.peek() == "C"
    assert q.to_list() == ["C", "D"]
    q.enqueue("E")
    assert q.to_list() == ["C", "D", "E"]
    assert q.dequeue() == "C"


def test_queue_roi_hang_cuoi_va_them_tiep():
    q = LinkedQueue()
    for x in ["A", "B", "C"]:
        q.enqueue(x)

    # Rời phần tử cuối hàng phải cập nhật lại tail
    assert q.roi_hang("C") is True
    assert q.size() == 2
    assert q.to_list() == ["A", "B"]
    assert q.tail is not None and q.tail.value == "B"

    # Thêm tiếp sau khi xoá tail phải nối đúng vào sau "B"
    q.enqueue("D")
    assert q.size() == 3
    assert q.to_list() == ["A", "B", "D"]
    assert [q.dequeue(), q.dequeue(), q.dequeue()] == ["A", "B", "D"]
    assert q.is_empty() is True and q.tail is None


def test_queue_roi_hang_khong_co_va_trung_lap():
    q = LinkedQueue()
    for x in ["A", "B", "A", "C"]:
        q.enqueue(x)

    # Không có trong hàng -> False, giữ nguyên hàng và kích thước
    assert q.roi_hang("Z") is False
    assert q.size() == 4
    assert q.to_list() == ["A", "B", "A", "C"]

    # Chỉ bỏ node đầu tiên khớp giá trị
    assert q.roi_hang("A") is True
    assert q.size() == 3
    assert q.to_list() == ["B", "A", "C"]


# ---------- Kiểm thử FR-02: LinkedStack ----------
def test_stack_rong_va_ngoai_le():
    s = LinkedStack()
    assert s.is_empty() is True
    assert s.size() == 0

    try:
        s.pop()
        assert False, "Đáng lẽ phải báo IndexError khi pop ngăn xếp rỗng"
    except IndexError as e:
        assert str(e) == "ngăn xếp rỗng"

    try:
        s.peek()
        assert False, "Đáng lẽ phải báo IndexError khi peek ngăn xếp rỗng"
    except IndexError as e:
        assert str(e) == "ngăn xếp rỗng"


def test_stack_mot_phan_tu_peek_va_them_lai():
    s = LinkedStack()
    s.push("X")
    assert s.is_empty() is False
    assert s.size() == 1
    # peek không được làm thay đổi ngăn xếp
    assert s.peek() == "X"
    assert s.peek() == "X"
    assert s.size() == 1

    assert s.pop() == "X"
    assert s.is_empty() is True
    assert s.size() == 0

    # Thêm lại sau khi rỗng
    s.push(10)
    s.push(20)
    assert s.size() == 2
    assert s.peek() == 20
    assert s.pop() == 20
    assert s.pop() == 10
    assert s.is_empty() is True


def test_stack_clear_va_dung_lai():
    s = LinkedStack()
    # clear trên ngăn xếp rỗng không lỗi
    s.clear()
    assert s.is_empty() is True
    assert s.size() == 0

    for x in [1, 2, 3, 4]:
        s.push(x)
    assert s.size() == 4

    s.clear()
    assert s.is_empty() is True
    assert s.size() == 0
    try:
        s.pop()
        assert False, "Đáng lẽ phải báo IndexError sau clear()"
    except IndexError as e:
        assert str(e) == "ngăn xếp rỗng"

    # Dùng lại sau clear
    s.push(99)
    assert s.size() == 1
    assert s.peek() == 99
    assert s.pop() == 99


# ---------- Kiểm thử FR-03: LichSac ----------
def test_lich_rong_trung_va_huy_khong_co():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.huy_lich("51K-111.11") is False
    assert lich.ds_lich == []

    lich.dat_lich("51K-111.11")
    # Đặt trùng phải báo ValueError và không ghi vào lịch sử
    try:
        lich.dat_lich("51K-111.11")
        assert False, "Đáng lẽ phải báo ValueError khi đặt trùng lịch"
    except ValueError as e:
        assert str(e) == "Xe đã có lịch sạc"

    assert lich.ds_lich == ["51K-111.11"]
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == []
    assert lich.hoan_tac() is None


def test_lich_huy_va_hoan_tac_dung_vi_tri_dau_giua_cuoi():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    lich.dat_lich("51K-333.33")

    # Huỷ phần tử giữa và hoàn tác -> về đúng vị trí giữa
    assert lich.huy_lich("51K-222.22") is True
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]

    # Huỷ phần tử đầu và hoàn tác -> về đúng vị trí đầu
    assert lich.huy_lich("51K-111.11") is True
    assert lich.ds_lich == ["51K-222.22", "51K-333.33"]
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]

    # Huỷ phần tử cuối và hoàn tác -> về đúng vị trí cuối
    assert lich.huy_lich("51K-333.33") is True
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]
    assert lich.hoan_tac() == "51K-333.33"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]


def test_lich_hoan_tac_lam_lai_nhieu_buoc():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    lich.dat_lich("51K-333.33")
    assert lich.huy_lich("51K-222.22") is True
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]

    # Hoàn tác liên tiếp 4 bước về rỗng
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]
    assert lich.hoan_tac() == "51K-333.33"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11"]
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == []
    assert lich.hoan_tac() is None

    # Làm lại liên tiếp cả 4 bước
    assert lich.lam_lai() == "51K-111.11"
    assert lich.lam_lai() == "51K-222.22"
    assert lich.lam_lai() == "51K-333.33"
    assert lich.lam_lai() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]
    assert lich.lam_lai() is None

    # Hoàn tác lại sau khi đã làm lại (kiểm tra lam_lai có đẩy về _lich_su)
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]


def test_lich_thao_tac_moi_sau_hoan_tac_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.hoan_tac() == "51K-222.22"

    # Thao tác thất bại KHÔNG được làm mất lịch sử chờ làm lại
    try:
        lich.dat_lich("51K-111.11")
        assert False, "Đáng lẽ phải báo ValueError khi đặt trùng"
    except ValueError as e:
        assert str(e) == "Xe đã có lịch sạc"
    assert lich.huy_lich("51K-999.99") is False

    # Vẫn làm lại được sau các thao tác thất bại
    assert lich.lam_lai() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]

    # Thao tác đặt lịch mới thành công sau hoàn tác phải xoá _lam_lai
    assert lich.hoan_tac() == "51K-222.22"
    lich.dat_lich("51K-333.33")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]

    # Thao tác huỷ lịch thành công sau hoàn tác cũng phải xoá _lam_lai
    assert lich.hoan_tac() == "51K-333.33"
    assert lich.huy_lich("51K-111.11") is True
    assert lich.lam_lai() is None
    assert lich.ds_lich == []
