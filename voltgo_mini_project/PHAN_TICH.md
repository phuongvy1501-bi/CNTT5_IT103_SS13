# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** [Điền họ tên của bạn]
- **Lớp:** [Điền tên lớp của bạn]
- **Link repository:** [Điền link repository GitHub của bạn]
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Intel64 Family 6 Model 170 Stepping 4 (GenuineIntel), Windows 11 (10.0.26300), Python 3.14.5

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | Hàng đợi liên kết đơn `LinkedQueue` (quản lý `head`, `tail`, `_size`) | `enqueue`: `O(1)`, `dequeue`: `O(1)`, `size`: `O(1)`, kiểm tra trùng: `O(n)` | Đáp ứng đúng nguyên tắc FIFO (vào sau ra sau ở cuối, gọi ra ở đầu) với chi phí `O(1)` cho cả thêm và lấy mà không cần dịch chuyển mảng, thoả ràng buộc C-02. | Dùng `list` (`append` + `pop(0)`): bị loại vì `pop(0)` tốn `O(n)` do phải dịch chuyển toàn bộ phần tử còn lại. |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` (`hang_uu_tien`, `hang_thuong`) kết hợp biến đếm `_lien_tiep` | `goi_xe`: `O(1)` (`is_empty`, `dequeue`, cập nhật `_lien_tiep`) | Tách riêng hai mức ưu tiên giúp giữ nguyên thứ tự FIFO trong từng nhóm và điều phối chống bỏ đói xe thường (tối đa 3 xe ưu tiên liên tiếp) chỉ trong `O(1)`. | Dùng một danh sách duy nhất rồi tìm xe ưu tiên nhất mỗi lần gọi: bị loại vì mỗi lần gọi phải duyệt `O(n)` và xoá giữa hàng tốn `O(n)`. |
| Xe rời hàng chờ (FR-07) | Duyệt và ngắt nối `Node` trong `LinkedQueue.roi_hang` | `roi_hang`: `O(n)` tìm node, `O(1)` cập nhật con trỏ `head`/`tail`/`next` | Khi tìm thấy node, chỉ cần nối `prev.next = current.next` và cập nhật `head`/`tail` mà không phải dồn các phần tử phía sau như mảng; không dùng `dict`/`set` theo C-03. | Dùng `dict`/`set` để tra cứu `O(1)`: bị loại vì vi phạm ràng buộc C-03; dùng `list.remove()`: vẫn tốn `O(n)` và thêm chi phí dịch chuyển mảng. |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` cho `ds_lich` kết hợp hai ngăn xếp `LinkedStack` (`_lich_su`, `_lam_lai`) | `push`/`pop`/`clear`: `O(1)`; `dat_lich`: `O(n)` (kiểm tra trùng); `huy_lich` và hoàn tác huỷ: `O(n)` | Cơ chế Undo/Redo có bản chất LIFO (thao tác gần nhất được hoàn tác trước), nên hai ngăn xếp `LinkedStack` khớp tự nhiên và `clear()` nhánh làm lại chỉ tốn `O(1)`; `list` giúp chèn/xoá lại đúng chỉ số `vi_tri` dễ dàng. | Lưu bản sao toàn bộ `ds_lich` sau mỗi thao tác: bị loại vì tốn bộ nhớ `O(m·n)` và sao chép `O(n)` cho mọi thao tác kể cả khi chỉ đặt lịch. |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | `append`: `O(1)`, duyệt hiển thị: `O(1)` (tối đa 5 phần tử) | Tự động giữ đúng 5 xe gần nhất theo thứ tự cũ trước mới sau và tự loại phần tử cũ nhất khi đầy trong `O(1)`, mã gọn và ít lỗi. | Dùng `list` cắt lát (`ds[-5:]` hoặc `pop(0)`): bị loại vì phải quản lý thủ công giới hạn kích thước và có thao tác sao chép/dịch chuyển phần tử. |
| Tính tiền theo bậc (FR-08) | Danh sách các bậc `[(gioi_han, don_gia), ..., (None, don_gia)]` xử lý bằng đệ quy | Đệ quy trên `k` bậc giá: `O(k)` (với `k = 3` là hằng số `O(1)` theo `kwh`) | Cấu trúc dữ liệu tách biệt bảng giá khỏi hàm tính, dễ mở rộng cho mọi bảng giá bất kỳ và tự nhiên khi áp dụng đệ quy (xử lý bậc đầu, đệ quy phần kWh dư trên phần còn lại). | Viết cứng chuỗi `if/elif` cho 3 bậc cố định: bị loại vì không tổng quát được cho các bảng giá tuỳ biến theo FR-08. |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | `O(1)` | Chỉ tạo một `Node` mới, gắn vào `tail.next` và cập nhật `tail` cùng `_size` mà không duyệt danh sách. |
| LinkedQueue.dequeue | `O(1)` | Chỉ lấy giá trị tại `head`, dời `head` sang `head.next` (cập nhật `tail = None` nếu rỗng) và giảm `_size`. |
| LinkedQueue.roi_hang | `O(n)` | Trường hợp xấu nhất (phần tử ở cuối hoặc không tồn tại) phải duyệt tuần tự qua toàn bộ `n` node từ `head` đến `tail`. |
| LichSac.huy_lich | `O(n)` | Phải tìm vị trí `bien_so` trong `ds_lich` (`O(n)`) và `pop(vi_tri)` làm dịch chuyển tối đa `n - 1` phần tử phía sau. |
| LichSac.hoan_tac (thao tác huỷ) | `O(n)` | Lấy thao tác từ `_lich_su` mất `O(1)` nhưng `ds_lich.insert(vi_tri, bien_so)` phải dịch chuyển tối đa `n` phần tử khi chèn về đầu danh sách. |
| TramSac.xe_den | `O(n)` | Phải duyệt tuyến tính toàn bộ `n` xe đang chờ ở cả hai hàng để kiểm tra trùng biển số trước khi `enqueue` mất `O(1)`. |
| TramSac.goi_xe | `O(1)` | Chỉ kiểm tra rỗng, so sánh biến đếm `_lien_tiep`, gọi `dequeue()` (`O(1)`) và thêm vào `deque(maxlen=5)` (`O(1)`). |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 431.3 | 2.7 | 0.6
40000 | 1846.6 | 4.5 | 1.1
80000 | 7151.6 | 12.0 | 2.8
```

Nhận xét: Khi `n` gấp đôi (20.000 → 40.000 → 80.000), thời gian của `list.pop(0)` tăng xấp xỉ **4 lần** mỗi bước (431.3 → 1846.6 ms tăng ~4,3×; 1846.6 → 7151.6 ms tăng ~3,9×) vì mỗi lần `pop(0)` tốn `O(n)` để dịch chuyển mảng, khiến việc lấy hết `n` phần tử có độ phức tạp `O(n²)`. Ngược lại, `LinkedQueue.dequeue()` và `deque.popleft()` chỉ tăng xấp xỉ tuyến tính **~2 lần** (độ phức tạp tổng `O(n)` vì mỗi lần lấy đầu chỉ tốn `O(1)`). Trong hai cấu trúc `O(n)`, `collections.deque` nhanh hơn `LinkedQueue` khoảng 4 lần do được cài đặt bằng ngôn ngữ C và lưu theo khối liên tiếp giúp tối ưu bộ nhớ đệm, không tốn chi phí cấp phát đối tượng `Node` trong Python. Vì vậy, **không bao giờ dùng `list.pop(0)` cho hàng đợi**; với hệ thống thực tế của VoltGo nên dùng `collections.deque` (hoặc `LinkedQueue` khi cần tự cài đặt cấu trúc dữ liệu không dùng thư viện như yêu cầu học phần).

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | `O(n)` | Duyệt đúng một lượt qua `ds_phien` để cộng dồn `phien["kwh"]`, xử lý đúng cả danh sách rỗng (trả về `0`) và không làm thay đổi dữ liệu đầu vào. |
| ai_bo_phien_xong | Sai | `O(n²)` | Vừa duyệt vừa gọi `ds_phien.remove(phien)` khiến trình duyệt bỏ sót phần tử ngay sau phần tử bị xoá (sai khi có 2 phiên `"xong"` liên tiếp), đồng thời làm biến đổi trực tiếp list đầu vào và tốn `O(n)` cho mỗi lần `remove()` nên tổng là `O(n²)`. |
| ai_dem_luot | Đúng kết quả, kém hiệu năng | `O(n²)` | Trả đúng thứ tự và số lượt xuất hiện nhưng mỗi vòng lặp tạo lại list `[cap[0] for cap in ket_qua]` (`O(n)`) và gọi `ds_bien_so.count(bs)` (`O(n)`), khiến thời gian tăng bậc hai khi số lượt sạc lớn. |
