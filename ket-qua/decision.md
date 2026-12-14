# Quyết định bàn giao · Day 27 · Nhom30

**Bản tạm.** Sequence 01–04 đã xem xong 8/8 cờ, cả 8 đều đúng. Sequence 05 (chạy 1 lần tại tag `lock-d27`): 3/3 cờ đúng. Còn Hold: ba cặp hộp trùng chờ coach. Mọi camera × sequence đã mở ít nhất 1 ảnh. Sequence 05 chưa chạy.

| Sequence | Đơn vị (camera/track/đoạn) | Quyết định | Con số làm bằng chứng | Điều kiện |
| --- | --- | --- | --- | --- |
| 01 | cam03, frame 8–19 | **Rework** · `SNS` | Lệch 1,10° (ngưỡng 0,5°); xe đỗ 18,7 px, xe chạy 20,5 px; trước frame 8 là 1,4 px và 2,9 px. Đã xem: mọi hộp lệch trái | Hiệu chuẩn lại cam03; độ lệch trung vị mỗi frame không quá 0,5° |
| 01 | track 3, frame 10–19 | **Rework** · `LBL` | Hộp dài 5,44 m, cụm điểm LiDAR dài 4,35 m (dư 25%). Đã xem trong CVAT | Sửa chiều dài hộp về 4,35 m; chạy lại không còn cờ `size_drift` |
| 01 | track 8 và 10, frame 11–19 | **Hold** | Hai hộp trùng nhau tới 2,29 m theo chiều dài; không luật nào báo | Coach xác nhận đây là lỗi hay do dữ liệu mô phỏng |
| 01 | Phần còn lại: cam01, cam05 và cam03 frame 0–7 | **Release** | cam01, cam05: trung vị cả sequence tối đa 2,4 px; cam03 frame 0–7: tối đa 2,9 px. Đã xem: hộp khớp | — |
| 02 | track 7 và 9, frame 0–17 | **Hold** | Hai hộp trùng nhau tới 3,19 m theo chiều dài; không luật nào báo | Coach xác nhận đây là lỗi hay do dữ liệu mô phỏng |
| 02 | Phần còn lại: cam03, cam05 | **Release** | 0 cờ; ngoại tham số không đổi 20/20 frame, lệch tối đa 0,24°; trung vị xe đỗ 1,60–2,07 px, xe chạy 2,31–3,06 px (theo frame tối đa 4,5 px, ngưỡng 5,5); 10/10 track size_cv = 0, yaw nhảy 0°; 336–618 điểm LiDAR/box. Đã xem cam03 frame 10 và cam05 frame 11: hộp khớp | — |
| 02 | cam01 | **Release** | Số đo sạch như trên. Đã xem frame 10: hộp khớp, xe đỗ 1,6–5,8 px, xe chạy 0,2–1,5 px | — |
| 03 | cam05, frame 0–19 | **Rework** · `SNS` | Frame 0–9: xe đỗ 1,9 px, xe chạy 12,5 px. Frame 10–19: 2,1 px và 5,0 px. Ước lượng lệch 0,20–0,22 s ở cả hai đoạn. Đã xem f2: xe chạy track 7 lệch 13,6 px, xe đỗ track 3 lệch 3,5 px; f11: xe chạy track 8 lệch 58,2 px, dịch 0,20 s còn 3,2 px. Bỏ số 118,5 px ở f15 vì script ghép nhầm với xe đỗ | Bù lệch thời gian khoảng 0,20 s cho cả 20 frame; hiệu xe chạy − xe đỗ mỗi frame dưới 5,5 px |
| 03 | track 2, frame 6–9 | **Rework** · `LBL` | Hướng hộp từ −180° sang 0° ở frame 6–9 rồi về −180°, dù xe đỗ (0,48 m/s). Đã xem frame 7, cam01: khung trên ảnh không đổi vì cuboid đối xứng, nên kết luận dựa trên giá trị yaw trong nhãn | Sửa yaw frame 6–9 về −180°; chạy lại không còn cờ `yaw_flip` |
| 03 | track 4 và 6, từ frame 12 | **Rework** · `LBL` | Cả hai nhảy 84 m/s (tối đa thực tế 14,1 m/s), tâm nhảy khoảng 8,4 m giữa frame 11 và 12 dù xe đứng yên. Đã xem frame 11 và 12, cam01: hai ID đổi xe | Tách lại ID từ frame 12; chạy lại không còn cờ `implied_speed` |
| 03 | Phần còn lại: cam01 | **Release** | Trung vị tối đa 2,2 px; đã xem 3 ảnh cam01 | — |
| 03 | cam03 | **Release** | Trung vị tối đa 2,2 px. Đã xem frame 2: hộp khớp, xe đỗ 1,0–2,7 px, xe chạy 0,8–2,9 px (cùng frame cam05 xe chạy lệch 13,6 px) | — |
| 04 | track 5, frame 0–19 | **Rework** · `LBL` | Hộp dài 9,50 m, khoảng hợp lý 3,0–6,0 m; cụm điểm LiDAR ở frame 6 chỉ dài 4,77 m. Đã xem frame 6, cam01: xe con | Sửa chiều dài hộp về theo cụm điểm; chạy lại không còn cờ `size_plausible` |
| 04 | track 90, frame 4–11 | **Rework** · `LBL`/`MDL` | 0 điểm LiDAR trên mặt đường trong cả 8 frame (điểm trong hộp đều cao 0–2 cm). Đã xem frame 10, cam05: đường trống | Xóa track 90; chạy lại không còn cờ `no_support` |
| 04 | track 8 và 10, frame 0–19 | **Hold** | Hai hộp trùng nhau tới 4,23 m theo chiều dài | Coach xác nhận đây là lỗi hay do dữ liệu mô phỏng |
| 04 | Phần còn lại: cam01, cam05 | **Release** | Trung vị tối đa 3,1 px; đã xem 1 ảnh mỗi camera | — |
| 04 | cam03 | **Release** | Trung vị tối đa 1,8–2,9 px. Đã xem frame 6: hộp khớp, xe đỗ 0,9–3,6 px, xe chạy 0,5–3,5 px | — |
| 05 | cam01, frame 12–19 | **Rework** · `SNS` | Lệch 0,75° (ngưỡng 0,5°); xe đỗ 2,3 → 13,4 px, xe chạy 2,1 → 12,4 px, hai nhóm lệch như nhau. Đã xem frame 8 (khớp) và frame 14 (mọi hộp lệch trái khoảng 12–14 px) | Hiệu chuẩn lại cam01 từ frame 12; độ lệch mỗi frame không quá 0,5° |
| 05 | track 3 và 8, từ frame 15 | **Rework** · `LBL` | Nhảy 95 và 91 m/s giữa frame 14 và 15: track 3 (xe đỗ, 0,66 m/s) nhảy từ (18,9; −6,0) sang làn xe chạy, track 8 (xe chạy, 6,18 m/s) nhảy vào đúng chỗ xe đỗ. Đã xem cam05 frame 14 và 15: hai ID tráo xe | Tách lại ID từ frame 15; chạy lại không còn cờ `implied_speed` |
| 05 | Phần còn lại: cam01 frame 0–11, cam03, cam05 | **Release** | cam03, cam05: trung vị 1,7–2,9 px cả 20 frame; cam01 frame 0–11: 2,1–2,3 px | — |

`qc6.csv` ghi theo camera × sequence nên cột `flags_confirmed` chỉ đếm cờ của camera. Cờ của track nằm trong bảng trên.

Mã nguyên nhân: `LBL` (người gán nhãn; box ma chấp nhận cả `MDL`), `MDL` (mô hình tiền gán nhãn / box ma), `SNS` (cảm biến/calib; đồng bộ chấp nhận cả `PRC`), `PRC` (quy trình/xử lý dữ liệu; đồng bộ chấp nhận cả `SNS`).
