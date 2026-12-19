# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Antigravity (Google DeepMind) | [Dán link chia sẻ cuộc trò chuyện AI của bạn tại đây] | Phần 2 (FR-05 – FR-11): `tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `main.py`, đánh giá và sửa `ai_thong_ke.py` |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | `[] -> 0`; `[{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 25, "trang_thai": "dang_sac"}] -> 35` | Tính tổng chính xác, không làm thay đổi `ds_phien`, độ phức tạp tối ưu `O(n)` thời gian và `O(1)` bộ nhớ phụ. |
| ai_bo_phien_xong | Sửa | `ds = [{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 20, "trang_thai": "xong"}, {"bien_so": "51K-333.33", "kwh": 15, "trang_thai": "dang_sac"}]` → hàm AI trả về `["51K-222.22", "51K-333.33"]` (bỏ sót xe `"51K-222.22"` có trạng thái `"xong"`) và làm `len(ds)` bị giảm từ 3 xuống 2. Bản sửa `bo_phien_xong(ds)` trả về đúng `["51K-333.33"]` và giữ nguyên `ds`. | Vi phạm 3 yêu cầu: sai logic khi có hai phiên `"xong"` đứng cạnh nhau do vừa duyệt vừa `remove`, làm thay đổi list đầu vào, và có độ phức tạp `O(n²)`. Đã viết lại thành `bo_phien_xong` chạy `O(n)` bằng cách tạo list mới. |
| ai_dem_luot | Loại bỏ | Thử với `n` biển số khác nhau (`[f"51K-{i:03d}.{i%100:02d}" for i in range(n)]`): `n = 1000` mất `25.1 ms`, `n = 2000` mất `80.4 ms`, `n = 4000` mất `377.2 ms` (tăng ~4× khi `n` gấp đôi). | Tuy kết quả đúng nhưng độ phức tạp `O(n²)` (mỗi vòng lặp vừa dựng list `[cap[0] for cap in ket_qua]` vừa gọi `ds_bien_so.count(bs)`), không phù hợp cho báo cáo cuối ngày với dữ liệu lớn nên cần loại bỏ bản cài đặt này (trong thực tế nên thay bằng bảng băm `dict`/`Counter` chạy `O(n)`). |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

**Trường hợp 1 – Điều kiện chống bỏ đói xe thường trong `TramSac.goi_xe()`:**
- **Vấn đề tiềm ẩn:** Nếu viết điều kiện kiểm tra bằng phép so sánh bằng `self._lien_tiep == TOI_DA_UU_TIEN_LIEN_TIEP` thay vì `>=`: khi hàng thường đang rỗng mà liên tiếp có 4 xe ưu tiên được gọi vào sạc, biến `_lien_tiep` tăng lên `4`. Sau đó, khi có xe thường mới đến cùng lúc với xe ưu tiên mới, điều kiện `4 == 3` bị sai nên hệ thống tiếp tục gọi xe ưu tiên mãi mãi mà không nhường lượt cho xe thường.
- **Dữ liệu thử phát hiện:** Cho 4 xe ưu tiên `51K-000.01`..`04` đến và gọi hết cả 4 xe (hàng thường rỗng, `_lien_tiep = 4`), sau đó cho `51K-000.05` (pin 5%) và `30A-000.01` (pin 50%) đến rồi gọi `goi_xe()`. Kỳ vọng phải gọi `30A-000.01` trước, nhưng dùng `==` lại gọi `51K-000.05`.
- **Cách sửa:** Đổi điều kiện thành `self._lien_tiep >= TOI_DA_UU_TIEN_LIEN_TIEP and not self.hang_thuong.is_empty()` và đưa `_lien_tiep = 0` khi gọi xe thường.

**Trường hợp 2 – Các trường hợp biên đã dùng để kiểm chứng thêm ở Phần 2:**
- Kiểm tra nhập chuỗi có dấu gạch dưới như `"1_0"` cho phần trăm pin và số kWh (vì `int("1_0")` trong Python mặc định hợp lệ trả về `10`, nên đã chặn `"_"` để từ chối đầu vào không phải số nguyên chuẩn).
- Kiểm tra nhập `pin = "0"`, `"19"`, `"20"`, `"100"`, `"-1"`, `"101"`, `"15.5"`, `""`, `"abc"` và nhập `kwh = "0"`, `"1"`, `"200"`, `"201"`, `"abc"`, `""`.
- Kiểm tra chức năng 1 khi biển số sai vẫn đọc đủ cả 2 dòng nhập (`Biển số:` và `Phần trăm pin:`) rồi mới báo lỗi để không làm lệch luồng nhập liệu của kịch bản kiểm thử tự động; kiểm tra chức năng 6 khi biển số hợp lệ nhưng không có lịch vẫn in kèm dòng `Lịch sạc: <ds>` đúng theo mục 3.2 của SRS.
