# Quyết định bàn giao · Day 27 · Nhom30

**Bản tạm.** Sequence 01 đã xem xong cờ. Sequence 02, 03, 04 chưa xem ảnh nên giữ **Hold**. Sequence 05 chưa chạy.

| Sequence | Đơn vị (camera/track/đoạn) | Quyết định | Con số làm bằng chứng | Điều kiện |
| --- | --- | --- | --- | --- |
| 01 | cam03, frame 8–19 | **Rework** · `SNS` | Lệch 1,10° (ngưỡng 0,5°); xe đỗ 18,7 px, xe chạy 20,5 px; trước frame 8 là 1,4 px và 2,9 px. Đã xem: mọi hộp lệch trái | Hiệu chuẩn lại cam03; độ lệch trung vị mỗi frame không quá 0,5° |
| 01 | track 3, frame 10–19 | **Rework** · `LBL` | Hộp dài 5,44 m, cụm điểm LiDAR dài 4,35 m (dư 25%). Đã xem trong CVAT | Sửa chiều dài hộp về 4,35 m; chạy lại không còn cờ `size_drift` |
| 01 | track 8 và 10, frame 11–19 | **Hold** | Hai hộp trùng nhau tới 2,29 m theo chiều dài; không luật nào báo | Coach xác nhận đây là lỗi hay do dữ liệu mô phỏng |
| 01 | Phần còn lại: cam01, cam05 và cam03 frame 0–7 | **Release** | cam01, cam05: trung vị cả sequence tối đa 2,4 px; cam03 frame 0–7: tối đa 2,9 px. Đã xem: hộp khớp | — |
| 02 | Cả sequence | **Hold** | 0 cờ; độ lệch camera tối đa 0,24°; xe chạy lệch hơn xe đỗ tối đa 4,5 px (ngưỡng 5,5) | Xem ít nhất 1 ảnh mỗi camera; coach trả lời về track 7 và 9 trùng hộp ở frame 0–17 (tới 3,19 m) |
| 03 | cam05, frame 0–19 | **Hold** (nghi đồng bộ) | Frame 0–9: xe đỗ 1,9 px, xe chạy 12,5 px. Frame 10–19: 2,1 px và 5,0 px. Ước lượng lệch 0,20–0,22 s ở cả hai đoạn | Xem frame 2 và 15. Nếu chỉ xe chạy lệch: Rework · `SNS` hoặc `PRC` |
| 03 | track 2, frame 6–9 | **Hold** (nghi yaw lật) | Hướng hộp nhảy 180° | Xem frame 7, cam01. Nếu hướng ngược đầu xe: Rework · `LBL` |
| 03 | track 4 và 6, từ frame 12 | **Hold** (nghi đổi ID) | Cả hai nhảy 84 m/s giữa frame 11 và 12, đổi vị trí cho nhau | Xem frame 11 và 12, cam01. Nếu hai ID đổi xe: Rework · `LBL` |
| 03 | Phần còn lại: cam01, cam03 | **Hold** | Trung vị tối đa 2,2 px | Xem ít nhất 1 ảnh mỗi camera |
| 04 | track 5, frame 0–19 | **Hold** (nghi sai kích thước) | Hộp dài 9,50 m, khoảng hợp lý 3,0–6,0 m; cụm điểm LiDAR ở frame 6 chỉ dài 4,77 m | Xem frame 6, cam01. Nếu là xe con: Rework · `LBL` |
| 04 | track 90, frame 4–11 | **Hold** (nghi box ma) | 0 điểm LiDAR trong cả 8 frame | Xem frame 10, cam05. Nếu chỗ đó không có xe: Rework · `LBL` hoặc `MDL` |
| 04 | track 8 và 10, frame 0–19 | **Hold** | Hai hộp trùng nhau tới 4,23 m theo chiều dài | Coach xác nhận đây là lỗi hay do dữ liệu mô phỏng |
| 04 | Phần còn lại: cam01, cam03, cam05 | **Hold** | Trung vị tối đa 3,1 px | Xem ít nhất 1 ảnh mỗi camera |

`qc6.csv` ghi theo camera × sequence nên cột `flags_confirmed` chỉ đếm cờ của camera. Cờ của track nằm trong bảng trên.

Mã nguyên nhân: `LBL` (người gán nhãn; box ma chấp nhận cả `MDL`), `MDL` (mô hình tiền gán nhãn / box ma), `SNS` (cảm biến/calib; đồng bộ chấp nhận cả `PRC`), `PRC` (quy trình/xử lý dữ liệu; đồng bộ chấp nhận cả `SNS`).
