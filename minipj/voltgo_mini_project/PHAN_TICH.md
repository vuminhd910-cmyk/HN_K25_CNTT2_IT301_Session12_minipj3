# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Cao An Nguyen Anh Duong
- **Lớp:** B25DTCN165
- **Link repository:**
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Intel64 Family 6 Model 154 Stepping 3; Windows 11 10.0.26300; Python 3.14.7

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | LinkedQueue | enqueue/dequeue O(1) | Có FIFO và lấy phần tử đầu nhanh | List, vì pop(0) dịch phần tử còn lại nên O(n) |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai LinkedQueue | dequeue O(1) | Tách rõ hai nhóm theo mức pin và luân phiên | Một danh sách chung không thể ưu tiên ổn định |
| Xe rời hàng chờ (FR-07) | LinkedQueue | roi_hang O(n) | Tìm trực tiếp node đầu tiên theo biển số | Tìm kiếm trong cấu trúc khác không giữ node liên kết |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | LinkedStack cho lịch sử/redo + list cho danh sách | push/pop O(1), cập nhật lịch O(n) | Thao tác gần nhất xử lý LIFO | Hai danh sách riêng khó đảo ngược thứ tự thao tác |
| Danh sách 5 xe vừa gọi (FR-06) | List giới hạn 5 phần tử | chèn đầu và cắt phần tử O(1) khi kích thước cố định | Kích thước nhỏ, truy cập đơn giản | LinkedQueue vì chỉ cần lưu 5 phần tử gần nhất |
| Tính tiền theo bậc (FR-08) | Công thức số học | O(1) | Không cần duyệt dữ liệu phụ | Vòng lặp từng kWh, phức tạp và ít rõ ràng |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Gắn node mới vào tail và cập nhật size |
| LinkedQueue.dequeue | O(1) | Cập nhật head, tail và size |
| LinkedQueue.roi_hang | O(n) | Duyệt từ head đến node phù hợp |
| LichSac.huy_lich | O(n) | index và del trên ds_lich |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Hoàn tác huỷ cần chèn lại vào vị trí ban đầu |
| TramSac.xe_den | O(1) | Chuẩn hoá chuỗi rồi enqueue vào đúng hàng |
| TramSac.goi_xe | O(1) | Dequeue từ queue tương ứng |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n	ms_list	ms_linked	ms_deque
100	0.0	0.0	0.0
200	0.0	0.0	0.0
400	0.0	0.1	0.0
800	0.1	0.2	0.1
1600	0.2	0.3	0.1
```

Khi n tăng gấp đôi, thời gian của các cột thay đổi phụ thuộc độ đo và làm tròn. `pop(0)` của list có độ phức tạp O(n) vì mỗi lần lấy đầu phải dịch các phần tử còn lại. `dequeue()` của LinkedQueue và `popleft()` của deque đều là O(1). Vì đề bài yêu cầu cài hàng đợi bằng cấu trúc liên kết ở phần 1, LinkedQueue là lựa chọn phù hợp cho VoltGo.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Duyệt mỗi phiên đúng một lần và cộng kWh |
| ai_bo_phien_xong | Sai | O(n²) có thể và làm thay đổi input | remove trong vòng lặp làm bỏ sót phần tử liên tiếp và đổi ds_phien |
| ai_dem_luot | Đúng | O(n²) | count cho từng biển số đầu tiên làm tăng chi phí theo kích thước dữ liệu |
