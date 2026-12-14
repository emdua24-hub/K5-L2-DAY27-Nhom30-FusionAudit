# Bảng đúng/sai của bộ kiểm tra · Day 27 · Nhom30, nhánh B

Trạng thái: đã xem cả 8/8 cờ của sequence 01–04, cả 8 đều đúng. Các số px, độ và m/s dưới đây do script tính. Cột Đã xem, Đúng, Sai chỉ cập nhật sau khi xem trong CVAT.

**Quỹ lượt mở ảnh:** ở sequence 01, người xem đã lướt ảnh camera qua cả 20 frame, vượt mức 10 lượt mỗi sequence. `audit_log.csv` mới ghi 3 lượt đại diện cho sequence này, chưa phản ánh hết số ảnh đã mở, chờ coach hướng dẫn cách tính.

## 1. Cờ theo luật

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | 01 | 1 | 1 | 1 | 0 | 1/1 | cam03, frame 8–19, 1,10°; trên ảnh mọi xe lệch trái từ frame 8, cam01 và cam05 khớp |
| moving_only | 03 | 1 | 1 | 1 | 0 | 1/1 | cam05, frame 0–9, xe chạy lệch hơn xe đỗ 9,7 px; lỗi kéo dài cả 20 frame (mục 3); `SNS` hoặc `PRC` |
| size_plausible | 04 | 1 | 1 | 1 | 0 | 1/1 | track 5, frame 0–19; hộp dài 9,50 m, điểm LiDAR của xe chỉ dài khoảng 4,8 m; ảnh cam01 frame 6 là xe con; `LBL` |
| size_drift | 01 | 1 | 1 | 1 | 0 | 1/1 | track 3, frame 10–19, kích thước đổi 25%; hộp dài 5,44 m, cụm điểm LiDAR vẫn dài 4,35 m |
| size_drift (cờ `yaw_flip`) | 03 | 1 | 1 | 1 | 0 | 1/1 | track 2, frame 6–9, hướng từ −180° sang 0° rồi về −180° dù xe đỗ; khung trên ảnh không đổi vì cuboid đối xứng, nên xác nhận bằng giá trị yaw; `LBL` |
| implied_speed | 03 | 2 | 2 | 2 | 0 | 2/2 | track 4 và 6, frame 11–12, 84 m/s; hai ID đổi xe cho nhau; `LBL` |
| no_support | 04 | 1 | 1 | 1 | 0 | 1/1 | track 90, frame 4–11; ở frame 10, cả 40 điểm trong hộp cao không quá khoảng 2 cm, tức mặt đường; ảnh cam05 frame 10 là đường trống; box ma, `LBL` hoặc `MDL` |
| point_drop (nhánh B) | 01–04 | 0 | 0 | 0 | 0 | 0/0 | không có cờ; chỉ thử bằng lỗi cấy trong `tests/test_rules_b.py` |
| height_outlier (nhánh B) | 01–04 | 0 | 0 | 0 | 0 | 0/0 | như trên |
| **Tổng** | | **8** | **8** | **8** | **0** | **8/8** | |

Luật nào cũng có dưới 3 cờ, nên phải xem cả 8 cờ.

## 2. Sequence không có cờ và ngưỡng đã chỉnh

Sequence 02 không có cờ. Số đo của sequence này so với ngưỡng:

- Độ lệch camera theo frame tối đa 0,24°, ngưỡng 0,5°.
- Hiệu trung vị xe chạy − xe đỗ theo frame tối đa 4,5 px, ngưỡng 5,5 px.
- `size_cv` và `max_yaw_jump_deg` của cả 10 track bằng 0.

Hiệu 4,5 px là mức cao nhất trên 11 camera × sequence không bị `moving_only` báo. Nhóm dùng số này để đặt `moving_px` = 5,5 thay cho 6,0 của mẫu. `moving_speed_ms` đổi từ 1,0 sang 2,0 vì 1,0 nằm gần xe đỗ nhanh nhất (0,75 m/s). Hai thay đổi này không làm đổi cờ nào trên sequence 01–04.

## 3. Phân biệt đồng bộ và calibration

Độ lệch trung vị (px) giữa tâm cuboid chiếu lên ảnh và detection 2D gần nhất, trong ngoặc là số cặp track × frame. Các dòng in đậm là camera có cờ.

| Sequence | Camera | Frame | Xe đỗ | Xe chạy | Dấu hiệu |
| --- | --- | --- | ---: | ---: | --- |
| 01 | cam01 | 0–19 | 2,4 (120) | 2,0 (69) | không |
| 01 | cam03 | 0–7 | 1,4 (32) | 2,9 (32) | không |
| **01** | **cam03** | **8–19** | **18,7 (48)** | **20,5 (37)** | **calibration: hai nhóm lệch gần như nhau, bắt đầu từ frame 8** |
| 01 | cam05 | 0–19 | 2,4 (100) | 2,2 (60) | không |
| 02 | cam01 | 0–19 | 1,7 (100) | 2,3 (70) | không |
| 02 | cam03 | 0–19 | 1,6 (60) | 3,1 (71) | không |
| 02 | cam05 | 0–19 | 2,1 (80) | 2,5 (60) | không |
| 03 | cam01 | 0–19 | 2,2 (120) | 1,7 (69) | không |
| 03 | cam03 | 0–19 | 2,1 (80) | 2,2 (69) | không |
| **03** | **cam05** | **0–9** | **1,9 (50)** | **12,5 (35)** | **đồng bộ: chỉ xe chạy lệch** |
| **03** | **cam05** | **10–19** | **2,1 (50)** | **5,0 (26)** | **đồng bộ, luật không báo đoạn này** |
| 04 | cam01 | 0–19 | 2,6 (120) | 2,1 (76) | không |
| 04 | cam03 | 0–19 | 1,8 (60) | 2,9 (76) | không |
| 04 | cam05 | 0–19 | 3,1 (80) | 2,3 (63) | không |

**Calibration, sequence 01 cam03.** Ở frame 12, xe đỗ track 4 lệch 16,4 px, xe chạy track 8 lệch 20,1 px.

**Đồng bộ, sequence 03 cam05.** Ở frame 2, xe đỗ track 3 lệch 3,5 px, xe chạy track 7 lệch 13,6 px. Ở frame 11, xe chạy track 8 lệch 58,2 px; dịch hộp theo vận tốc 0,20 s thì còn 3,2 px. Số của track 8 chỉ tính bằng script, chưa mở ảnh frame 11.

Không dùng số của track 8 từ frame 12 trở đi trên cam05. Độ lệch thật khi đó vượt giới hạn ghép 120 px (`match_gate_px`) hoặc có detection khác gần hơn, nên script ghép nhầm với xe đỗ track 4 và 6. Ví dụ ở frame 15 script báo 118,5 px, nhưng đó là khoảng cách tới detection của track 6.

**Lệch đồng bộ kéo dài cả 20 frame, dù cờ chỉ báo frame 0–9.** Dịch cuboid xe chạy theo vận tốc của nó rồi tìm độ dịch thời gian cho độ lệch nhỏ nhất, kết quả là 0,20 s ở frame 0–9 (còn 2,6 px) và 0,22 s ở frame 10–19 (còn 1,9 px). Các camera không có cờ đều cho kết quả trong khoảng ±0,04 s. Độ lệch px ở đoạn sau nhỏ hơn vì phần lớn xe chạy còn trong khung đã đi xa, không phải vì lỗi đã hết. Vì vậy khoảng frame của `moving_only` là mức tối thiểu.

## 4. Các ảnh dùng để xác nhận cờ

Cả 10 ảnh đã xem. Kết quả từng ảnh ở `audit_log.csv`.

| # | Seq | Frame | Camera | Track | Cần trả lời |
| ---: | --- | ---: | --- | ---: | --- |
| 1 | 01 | 12 | cam03 | 4 | Xe đỗ track 4 và xe chạy track 8 có cùng lệch không? |
| 2 | 01 | 4 | cam03 | 4 | Trước frame 8 hộp có khớp không? |
| 3 | 01 | 12 | cam01 | 3 | Hộp dài hơn thân xe không? |
| 4 | 03 | 2 | cam05 | 7 | Xe chạy track 7 lệch, xe đỗ track 3 khớp không? |
| 5 | 03 | 15 | cam05 | 8 | Đoạn sau frame 9 xe chạy còn lệch không? |
| 6 | 03 | 7 | cam01 | 2 | Hướng cuboid có ngược đầu xe không? |
| 7 | 03 | 11 | cam01 | 4 | Xe mang ID 4 và ID 6 trước khi nhảy |
| 8 | 03 | 12 | cam01 | 6 | Hai ID có đổi chỗ cho nhau không? |
| 9 | 04 | 6 | cam01 | 5 | Xe con bị vẽ hộp dài hay là xe lớn thật? |
| 10 | 04 | 10 | cam05 | 90 | Chỗ hộp track 90 có vật gì không? |

Tổng 10 lượt: sequence 01 ba lượt, sequence 03 năm lượt, sequence 04 hai lượt.
