# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): Nhom30
- Lớp / Level: L2
- Nhánh thực hiện: B
- Repo nhóm: `K5-L2-DAY27-Nhom30-FusionAudit`

## Thành viên

Điền đầy đủ thành viên (4–5 người). Ghi tên (Hương, Tùng, Việt, Huỳnh) vào cột `reviewer` trong `ket-qua/audit_log.csv`.

| STT | Họ tên | MSSV | Email | Vai trò |
| --: | ------ | ---- | ----- | ------- |
|   1 | Đặng Thu Hương | 2A202603047 | emdua24@gmail.com | Trưởng guideline (chốt ngưỡng `thresholds.yaml`, ghi lý do từ phân bố) |
|   2 | Đỗ Quang Tùng | 2A202603108 | doquangtung19@gmail.com | Người chạy lệnh (`labkit`, `fusion_checks_l2.py`, giữ tên tệp) |
|   3 | Nguyễn Quốc Việt | 2A202603224 | vietnguyen10022001@gmail.com | Trưởng nhật ký (`audit_log.csv`, giữ quỹ 30 lượt; kiêm Điều phối) |
|   4 | Phạm Huỳnh | 2A202603135 | phamhuynhmk1@gmail.com | Trưởng QC (`qc6.csv`, kiểm mỗi nhận định có một con số) |

Chia sequence 01–04 cho các máy: một sequence chỉ nằm trên một máy CVAT; ai mở ảnh của sequence nào thì sang máy đó. Trưởng nhật ký là người duy nhất ghi `audit_log.csv` để quỹ 30 lượt không bị đếm trùng.

## Phân công chi tiết

Mỗi người giữ một sequence trên máy CVAT của mình và là người duy nhất sửa các tệp mình phụ trách, để tránh xung đột Git.

| Mốc | Hương | Tùng | Việt | Huỳnh |
| --- | --- | --- | --- | --- |
| T1 (0–15′) | Nạp CVAT `sequence_01`, ghi nhận T1 vào `TEAM.md` | Nạp CVAT `sequence_02`, chạy mốc `team` | Nạp CVAT `sequence_03`, giữ giờ | Nạp CVAT `sequence_04` |
| T2 (15–40′) | Chốt 6 ngưỡng và lý do trong `thresholds.yaml` | Chạy `--health`, xuất `track_health_01..04.csv` | Đọc phân bố, đề xuất `moving_px`, `moving_speed_ms` và `calib_min_frames`; viết luật mới 1 (số điểm LiDAR trong box giảm đột ngột) | Đọc phân bố, đề xuất `size_cv`, `yaw_jump_deg`, `v_max_car_ms` và `no_support_frames`; viết luật mới 2 (chiều cao box bất thường theo lớp) |
| T3 (40–80′) | Xem cờ seq 01; viết `check_report.md`, gồm bảng độ lệch trung vị xe đỗ / xe chạy theo từng camera | Ghép 2 luật mới vào `scripts/fusion_checks_l2.py`, chạy luật, xem cờ seq 02; điền `checked`/`correct` trong `flags_01..04.csv`; gắn tag `lock-d27` | Xem cờ seq 03; ghi `audit_log.csv` cho cả nhóm | Xem cờ seq 04; đo độ lệch trung vị xe đỗ / xe chạy theo từng camera (px), gửi số cho Hương |
| T4 (80–95′) | Đối chiếu cờ seq 05 với lý do ngưỡng | Chạy `sequence_05` đúng một lần, nộp `flags_holdout.csv` | Phân lượt mở ảnh còn lại cho seq 05 | Kiểm số liệu seq 05 để đưa vào quyết định |
| T5 (95–135′) | Slide 1 (ngưỡng) và 3 (calibration hay đồng bộ) | Viết `group_report.md`, slide 4 (seq 05), chạy mốc `submit` | Slide 2 (cờ đúng / cờ sai), ghép `present.pdf` | Viết `qc6.csv`, `decision.md`, slide 5 (quyết định) |
| T6 (135–180′) | Trình bày slide 1, 3 | Trình bày slide 4 | Trình bày slide 2 | Trình bày slide 5 |

Quỹ 30 lượt mở ảnh: mỗi người 6 lượt cho sequence của mình, 6 lượt dự phòng cho seq 05 hoặc cờ khó. Muốn dùng lượt dự phòng thì hỏi Việt trước.

Việc mỗi người tự làm: báo cáo cá nhân kèm 3 câu Exit ticket và nộp URL fork lên LMS.

- Hương: `report/team/2A202603047_DangThuHuong.md`
- Tùng: `report/team/2A202603108_DoQuangTung.md`
- Việt: `report/team/2A202603224_NguyenQuocViet.md`
- Huỳnh: `report/team/2A202603135_PhamHuynh.md`

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

- Xe đỗ track: 4 (0,36 m/s). Cuboid khớp điểm LiDAR và khớp ảnh trên cả ba camera.
- Xe chạy track: 8 (10,74 m/s). Cuboid khớp điểm LiDAR và khớp ảnh trên cả ba camera.
- Nhân chứng đang bất đồng (nếu có): không có ở frame 0. Từ frame 8, ảnh cam03 bất đồng với LiDAR và cuboid (xem `ket-qua/check_report.md`).

## Cá nhân

Mỗi thành viên tạo một báo cáo riêng trong `report/team/` theo dạng:

```text
report/team/MSSV_HoTen.md
```

Ví dụ: `report/team/2A20260001_NguyenVanAn.md`.
