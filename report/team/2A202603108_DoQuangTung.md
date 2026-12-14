# Báo cáo cá nhân — Đỗ Quang Tùng-2A202603108

## 1. Thông tin thành viên

- Họ tên: Đỗ Quang Tùng
- MSSV: 2A202603108
- Email: doquangtung19@gmail.com
- Vai trò trong nhóm: Người chạy lệnh

## 2. Phần việc phụ trách và đóng góp cụ thể

- Phần việc được phân công: sequence 02; chạy `labkit` và `fusion_checks_l2.py`; ghép 2 luật mới; tag `lock-d27`; chạy sequence 05; `group_report.md`; slide 4.
- Ngưỡng đã đề xuất và con số làm căn cứ: `moving_speed_ms: 2.0` (từ `track_health_01..04.csv`: 25 track xe đỗ có `speed_ms <= 0.75 m/s`, 16 track xe chạy `>= 6.77 m/s`, không có track nào ở giữa) và `point_drop_frac: 0.5` (mức giữ điểm thấp nhất bình thường là 73% ở `sequence_02` track 7).
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): Đã mở đối chứng 2 lượt trên `sequence_02` (Task 33, 0 cờ): (1) `sequence_02` / frame `10` / `track 8` / `cam03` (residual số liệu `18.7 px` — cao nhất `seq02`): hộp bám đúng thân xe chạy, độ lệch số liệu là do xe rất gần nên đáy hộp bị cắt mép dưới ảnh (`y2 = 1416 > 1020`), không phải lỗi calib/sync; (2) `sequence_02` / frame `11` / `track 1` / `cam05` (`7.6 px`): hộp ôm khớp thân xe đỗ → xác nhận `sequence_02` sạch, không bị lọt lỗi.
- Một lần đổi ý khi thấy số liệu mới: Ban đầu thấy `flags_02.csv` có 0 cờ nên định kết luận ngay `sequence_02` sạch hoàn toàn; sau khi kiểm tra sâu residual theo từng frame thấy `track 8` trên `cam03` frame 10 lệch 18,7 px nên quyết định vẫn mở CVAT đối chứng 1–2 lượt để chắc chắn không bị lọt lỗi (hoặc chỉ là méo mép ảnh / nhiễu cục bộ).
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: So sánh độ lệch hình chiếu trung vị (px) giữa **xe đỗ** và **xe chạy** trên cùng một camera — nếu cả xe đỗ và xe chạy lệch gần như nhau và tạo bước nhảy giữ ổn định từ một frame trở đi thì là **calibration** (`SNS`); nếu xe đỗ vẫn khớp còn chỉ xe chạy lệch (tăng theo vận tốc) thì là **lệch đồng bộ thời gian** (`SNS`/`PRC`).

## 3. Bằng chứng

- Tệp phụ trách trong `ket-qua/`: `track_health_01..04.csv`, `flags_01..04.csv`, `flags_holdout.csv`, `present.pdf` (slide 4).
- Các dòng đã ghi / phụ trách trong `ket-qua/`: Đã xuất đủ 4 file `track_health_01..04.csv` (41 track); 2 lượt đối chứng `sequence_02` trong `audit_log.csv` (dòng 12–13); gắn tag `lock-d27`; chạy hold-out `sequence_05` đúng 1 lần xuất `flags_holdout.csv` (3 cờ: `calib_step cam01 f12–19 0.75 deg`, `implied_speed track 3 & 8 f14–15 95 & 91 m/s`).

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi nhiều khả năng là **lệch đồng bộ thời gian (time-sync)** giữa camera và LiDAR/nhãn 3D, vì xe đỗ đứng yên nên không bị trượt vị trí khi lệch timestamp, trong khi xe đang chạy đã di chuyển thêm một quãng trong khoảng trễ thời gian đó khiến hộp chiếu bị lệch khỏi thân xe. Mã nguyên nhân gốc: **`SNS`** (cảm biến/đồng hồ đồng bộ) hoặc **`PRC`** (quy trình xử lý/ghép timestamp).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để giữ **`sequence_05` là tập kiểm tra độc lập (hold-out)**, tránh hiện tượng tự điều chỉnh ngưỡng theo dữ liệu kiểm tra (overfitting / data leakage). Khóa ngưỡng bằng tag `lock-d27` giúp đánh giá trung thực khả năng tổng quát hóa của bộ ngưỡng và bộ luật trên dữ liệu mới chưa từng thấy.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Hai nguyên nhân có thể là **(1) Nhầm ID (ID switch/swap)** giữa hai xe ở gần nhau trong hai frame liên tiếp, hoặc **(2) Cuboid bị vẽ sai/nhảy vị trí (bad box)** ở một frame. Cách phân biệt trong **1 lượt mở ảnh** (hoặc xem cặp frame liên tiếp của track đó trên CVAT): kiểm tra xem ở frame sau, cuboid mang `track_id` đó có đang ôm gọn **một chiếc xe thật khác** (→ ID switch) hay đang nằm **lơ lửng/sai vị trí, không khớp thân xe ban đầu** (→ bad box).
