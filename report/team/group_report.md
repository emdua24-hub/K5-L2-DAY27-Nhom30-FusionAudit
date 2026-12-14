# Báo cáo nhóm · Day 27

## 1. Thông tin nhóm

- Tên nhóm: Nhom30
- Nhánh thực hiện: B
- Danh sách thành viên, MSSV và phân công vai: xem [TEAM.md](../../TEAM.md)

## 2. Tóm tắt ngưỡng và kết quả kiểm định

Nhóm chạy 8 luật (6 luật có sẵn và 2 luật nhánh B) trên sequence 01–04. Kết quả có 8 cờ; nhóm đã xem cả 8 và cả 8 đều đúng (8/8). Sequence 02 không có cờ.

**Ngưỡng.** Mỗi ngưỡng nằm giữa giá trị bình thường cao nhất và giá trị bất thường thấp nhất trên 41 track. Lý do từng ngưỡng ở [thresholds.yaml](../../ket-qua/thresholds.yaml).

| Ngưỡng | Giá trị | Bình thường, cao nhất | Bất thường, thấp nhất |
| --- | ---: | ---: | ---: |
| `calib_deg` | 0,5° | tiêu chí lô, không đổi | |
| `calib_min_frames` | 3 | 1 frame lẻ | 10 frame liền |
| `moving_px` | 5,5 px | 4,5 px | 6,3 px |
| `moving_speed_ms` | 2,0 m/s | xe đỗ 0,75 m/s | xe chạy 6,77 m/s |
| `size_cv` (luật báo khi lệch quá 2 lần) | 0,05 | 4,4% | 25% |
| `yaw_jump_deg` | 120° | 0° | 180° |
| `v_max_car_ms` | 50 m/s | 14,1 m/s | 84 m/s |
| `no_support_frames` | 3 | 0 frame | 8 frame liền |

So với mẫu, nhóm đổi `moving_px` từ 6,0 xuống 5,5 và `moving_speed_ms` từ 1,0 lên 2,0. Hai thay đổi này không làm đổi cờ nào trên sequence 01–04.

**Calibration hay đồng bộ.** Bảng đầy đủ theo từng camera ở [check_report.md](../../ket-qua/check_report.md).

| Vị trí | Xe đỗ | Xe chạy | Kết luận |
| --- | ---: | ---: | --- |
| Sequence 01 cam03, frame 8–19 | 18,7 px | 20,5 px | Calibration (`SNS`). Đã xem: mọi hộp lệch trái từ frame 8, cam01 và cam05 khớp |
| Sequence 03 cam05, frame 0–19 (cờ 0–9) | 1,9 px | 12,5 px | Đồng bộ (`SNS`/`PRC`), ảnh và nhãn lệch khoảng 0,2 s trên cả 20 frame. Đã xem frame 2 và 15 |

**Quỹ lượt mở ảnh.** Ở sequence 01, người xem đã lướt ảnh camera qua cả 20 frame, vượt mức 10 lượt mỗi sequence. `audit_log.csv` mới ghi 3 lượt đại diện cho sequence này, chưa phản ánh hết số ảnh đã mở, chờ coach hướng dẫn cách tính. Hai lượt đối chứng ở sequence 02 (`frame 10 cam03 track 8` và `frame 11 cam05 track 1`, Tùng mở) đang chờ Việt bổ sung vào `audit_log.csv`.

## 3. Kết quả sequence kiểm tra (sequence 05)

Chưa chạy. Điền số cờ, camera hoặc track, khoảng frame và số cờ đã xem từ `ket-qua/flags_holdout.csv` sau tag `lock-d27`:

...

## 4. Quyết định bàn giao và điều kiện

Đây là quyết định tạm, chờ coach trả lời về các cặp hộp trùng và chờ kết quả sequence 05. Chi tiết ở [qc6.csv](../../ket-qua/qc6.csv) và [decision.md](../../ket-qua/decision.md).

| Sequence | Đơn vị | Quyết định | Điều kiện |
| --- | --- | --- | --- |
| 01 | cam03, frame 8–19 | Rework · `SNS` | Hiệu chuẩn lại, độ lệch trung vị mỗi frame không quá 0,5° |
| 01 | track 3, frame 10–19 | Rework · `LBL` | Sửa chiều dài hộp từ 5,44 m về 4,35 m |
| 01 | track 8 và 10, frame 11–19 | Hold | Coach xác nhận hộp trùng là lỗi hay do dữ liệu mô phỏng |
| 01 | Phần còn lại | Release | — |
| 02 | track 7 và 9, frame 0–17 | Hold | Coach xác nhận hộp trùng là lỗi hay do dữ liệu mô phỏng |
| 02 | cam01 | Hold | Chưa mở ảnh đối chứng; xem ít nhất 1 ảnh cam01 |
| 02 | cam03, cam05 (trừ track 7, 9 f0–17) | Release | 0 cờ; đã mở đối chứng 2 lượt đều khớp |
| 03 | cam05, frame 0–19 | Rework · `SNS` | Bù lệch thời gian khoảng 0,20 s; hiệu xe chạy − xe đỗ mỗi frame dưới 5,5 px |
| 03 | track 2, frame 6–9 | Rework · `LBL` | Sửa yaw về −180°, hết cờ `yaw_flip` |
| 03 | track 4 và 6, từ frame 12 | Rework · `LBL` | Tách lại ID, hết cờ `implied_speed` |
| 03 | cam03 | Hold | Xem ít nhất 1 ảnh |
| 03 | cam01, trừ các track trên | Release | — |
| 04 | track 5, frame 0–19 | Rework · `LBL` | Sửa chiều dài hộp 9,50 m về theo cụm điểm, khoảng 4,8 m |
| 04 | track 90, frame 4–11 | Rework · `LBL`/`MDL` | Xóa box ma |
| 04 | track 8 và 10, frame 0–19 | Hold | Coach xác nhận hộp trùng là lỗi hay do dữ liệu mô phỏng |
| 04 | cam03 | Hold | Xem ít nhất 1 ảnh |
| 04 | cam01, cam05, trừ các track trên | Release | — |

**Hộp trùng nhau.** Không luật nào báo, nhưng khi xem CVAT nhóm thấy hai xe chạy trùng hộp ở sequence 01 (track 8 và 10). Quét lại bằng số cho thấy hiện tượng này cũng có ở sequence 02 (track 7 và 9) và sequence 04 (track 8 và 10). Nhóm chưa kết luận đây là lỗi nhãn, vì các hộp vẫn chứa đủ điểm LiDAR.

## 5. Tổng hợp đóng góp và phần nâng cao (nếu có)

- **Nhánh B, hai luật mới** trong `scripts/fusion_checks_l2.py`: `point_drop` (số điểm LiDAR trong hộp tụt dưới 50%) và `height_outlier` (chiều cao hộp lệch quá 15% so với trung vị của lớp). Hai luật không báo cờ nào trên sequence 01–04. Khi cấy lỗi thử, cả hai bắt đúng track và đúng khoảng frame trên cả 4 sequence; chưa đánh giá được trên lỗi thật.
- **Nhánh B, bảng xe đỗ / xe chạy theo camera:** mục 3 của `check_report.md`.
- **Dùng AI:** nhóm dùng Claude Code để viết mã hai luật, tính số liệu và soạn nháp hồ sơ. Không đưa ảnh vào AI. Cả 8 cờ được thành viên kiểm lại trong CVAT.
- **Xưởng tính năng CVAT:** không làm.
- Chi tiết đóng góp cá nhân và Exit ticket nằm trong từng tệp `report/team/<MSSV>_<HoTen>.md`.
