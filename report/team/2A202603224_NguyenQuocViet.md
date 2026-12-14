# Báo cáo cá nhân — Nguyễn Quốc Việt-2A202603224

## 1. Thông tin thành viên

- Họ tên: Nguyễn Quốc Việt
- MSSV: 2A202603224
- Email: vietnguyen10022001@gmail.com
- Vai trò trong nhóm: Trưởng nhật ký, kiêm Điều phối

## 2. Phần việc phụ trách và đóng góp cụ thể

- Phần việc được phân công: sequence 03; `audit_log.csv` và quỹ 30 lượt; luật mới 1 (số điểm LiDAR trong box giảm đột ngột); giữ giờ; ghép `present.pdf`; slide 2.
- Ngưỡng đã đề xuất và con số làm căn cứ:
  - `moving_px: 5.5` (mặc định 6.0). Trên 11 camera × sequence không bị cờ, hiệu trung vị xe chạy − xe đỗ cao nhất là 4,5 px; riêng sequence 03 cam05 frame 0–9 là 6,3–13,8 px. Đặt 5,5 nằm giữa hai mức nên tách được đuôi phân bố mà không bắt nhầm.
  - `moving_speed_ms: 2.0` (mặc định 1.0). Phân bố `speed_ms` lưỡng cực: 25 track ≤ 0,75 m/s (xe đỗ) và 16 track ≥ 6,77 m/s (xe chạy), không có track nào ở giữa; 2,0 tách hai nhóm và cách xa 0,75.
  - `calib_min_frames: 3`. Hai đoạn lệch calibration thật kéo dài 12 frame (seq01 cam03) và 10 frame (seq03 cam05); 3 frame = 0,3 s đủ loại điểm vượt lẻ 1 frame.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): sequence_03 · frame 2 · track 7 · cam05, cờ `moving_only`. **Đúng**: xe chạy track 7 lệch ~13,6 px trong khi xe đỗ track 3 cùng frame chỉ lệch ~3,5 px — chỉ xe chạy lệch nên là lỗi đồng bộ thời gian, không phải calibration.
- Một cờ tưởng sai nhưng kiểm kỹ lại là ĐÚNG: sequence_03 · frame 6–9 · track 2 · cam01, cờ `yaw_flip`. **Đúng**: xe đứng yên 0,48 m/s mà yaw lật −180°↔0° ở frame 6–9; cuboid đối xứng nên hình chiếu lệch 0 px, nhưng giá trị yaw/đầu xe lật 180° là lỗi hướng nhãn (LBL). Ban đầu tôi tưởng cờ sai vì ảnh không đổi, sau kiểm theo giá trị yaw/3D mới xác nhận đúng — phải chấm bằng yaw, không bằng pixel. Kết quả: 8/8 cờ đúng.
- Một lần đổi ý khi thấy số liệu mới: ban đầu định giữ `moving_speed_ms` mặc định 1,0; sau khi vẽ phân bố `speed_ms` thấy trống hoàn toàn giữa 0,75 và 6,77, tôi đổi sang 2,0 để không phân loại nhầm xe đỗ nhanh (0,75 m/s) thành xe chạy.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: **xe đỗ**. Calibration thì xe đỗ và xe chạy lệch như nhau (không phụ thuộc vận tốc); đồng bộ thì xe đỗ khớp còn xe chạy lệch, mức lệch tăng theo tốc độ.

## 3. Bằng chứng

- Tệp phụ trách trong `ket-qua/`: `audit_log.csv` (19 lượt), `present.pdf` (slide 2), và luật `point_drop` trong `scripts/fusion_checks_l2.py`.
- Các dòng đã ghi / phụ trách trong `ket-qua/`: toàn bộ 19 dòng `audit_log.csv` (đã ghi 19 lượt — chưa chốt tổng vì sequence 01 cần đếm lại; trần theo RUBRIC 3 lượt/track, 10 lượt/sequence); 5 dòng sequence 03 thuộc máy CVAT của tôi (track 2, 4, 6, 7, 8), 2 dòng sequence 02 của Tùng, 9 dòng của Huỳnh (2 cờ seq04 + 3 dòng đối chứng cam03 seq04, cam01 seq02, cam03 seq03 + 4 dòng sequence 05 xem trên CVAT task 75: calib cam01 và đổi ID track 3/8); luật `point_drop` đã kiểm bằng `tests/test_rules_b.py`. Precision ghi dạng đúng/đã xem: **8/8** trên sequence 01–04.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi **đồng bộ thời gian** giữa ảnh/cuboid và khung LiDAR (timestamp lệch một độ trễ nào đó). Xe đỗ không di chuyển nên lệch bao nhiêu thời gian cũng vẫn khớp; xe chạy đã đi thêm một đoạn trong độ trễ nên hộp trượt khỏi thân xe. Mã nguyên nhân: `SNS` (cảm biến) hoặc `PRC` (quy trình/xử lý dữ liệu). Ở dữ liệu này là sequence 03 cam05, độ trễ ước lượng ~0,2 s.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để hold-out đánh giá công bằng, không bị "rò rỉ" dữ liệu. Nếu chỉnh ngưỡng sau khi thấy sequence 05 thì ngưỡng đã bị khớp theo chính bộ kiểm tra, mất ý nghĩa kiểm định độc lập. Gắn tag `lock-d27` cố định ngưỡng tại một commit để coach chấm hold-out đúng trạng thái đã khóa, chỉ chạy sequence 05 đúng một lần.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Hai nguyên nhân: (a) **ID swap** — `track_id` nhảy sang một xe/vật khác ở frame kế tiếp nên tâm box "dịch chuyển" một quãng lớn; (b) **box sai vị trí** — cùng một xe nhưng cuboid bị gán lệch/teleport do lỗi nhãn hoặc lỗi frame. Một lượt mở ảnh tại frame chuyển (ví dụ sequence 03 cam01, frame 11→12): nếu thấy hai xe khác nhau đổi ID cho nhau thì là ID swap; nếu vẫn đúng một xe mà hộp nhảy thì là box sai vị trí (`LBL`).
