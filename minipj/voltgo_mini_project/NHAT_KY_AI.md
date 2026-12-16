# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | GitHub Copilot / AI coding assistant | Không chia sẻ công khai | Hỗ trợ hoàn thiện code theo README và bộ test công khai |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | `[{"kwh":10},{"kwh":20}] -> 30` | Công thức đúng và không thay đổi dữ liệu |
| ai_bo_phien_xong | Sửa | Hai phiên xong liên tiếp; kết quả phải chỉ còn phiên chưa xong | Vòng lặp và remove làm bỏ sót phần tử và thay đổi danh sách gốc |
| ai_dem_luot | Giữ | `["A","B","A"] -> [("A",2),("B",1)]` | Kết quả đúng và giữ thứ tự xuất hiện; hiệu năng có thể tối ưu bằng dict |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

Hàm `ai_bo_phien_xong` dùng `for phien in ds_phien` đồng thời gọi `ds_phien.remove(phien)`. Với hai phiên `"xong"` liên tiếp, phần tử sau bị trượt qua vòng lặp nên có thể còn lại sai. Dữ liệu thử hai phiên xong liên tiếp lộ ra kết quả không như yêu cầu. Ngoài ra hàm làm thay đổi danh sách đầu vào. Bản sửa `bo_phien_xong` tạo danh sách mới bằng điều kiện `trang_thai != "xong"`, chạy O(n) và không sửa danh sách gốc.
