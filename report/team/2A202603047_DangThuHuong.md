# Báo cáo cá nhân — Đặng Thu Hương-2A202603047

## 1. Thông tin thành viên

- Họ tên: Đặng Thu Hương
- MSSV: 2A202603047
- Email: emdua24@gmail.com
- Vai trò trong nhóm: Trưởng guideline

## 2. Phần việc phụ trách và đóng góp cụ thể

- Phần việc được phân công: sequence 01; chốt 6 ngưỡng và lý do; `check_report.md` và bảng độ lệch trung vị xe đỗ / xe chạy; mục T1 trong `TEAM.md`; slide 1 và 3.
- Ngưỡng đã đề xuất và con số làm căn cứ: tôi phụ trách chốt `thresholds.yaml`. Ngưỡng tiêu biểu là `moving_px: 5.5` (mẫu 6,0): hiệu trung vị xe chạy − xe đỗ ở 11 camera × sequence bình thường cao nhất là 4,5 px, còn sequence 03 cam05 frame 0–9 thấp nhất là 6,3 px, nên 5,5 nằm giữa hai mức. Số liệu được tính bằng script với hỗ trợ của Claude Code.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): sequence 01, từ frame 8, cam03, cờ `calib_step`. **Đúng**: mọi xe, cả đỗ và chạy, đều có hộp lệch sang trái trên cam03, trong khi cam01, cam05 và điểm LiDAR vẫn khớp. Số đo cùng hướng: xe đỗ lệch 18,7 px, xe chạy 20,5 px.
- Một cờ khác đã xem: sequence 01, track 3, từ frame 10, cờ `size_drift`. **Đúng**: hộp dư nhiều so với xe, dài 5,44 m trong khi cụm điểm LiDAR dài 4,35 m.
- Phát hiện ngoài các luật: từ frame 11 của sequence 01, hộp track 8 và track 10 trùng lên nhau. Không luật nào báo. Quét lại bằng số thấy thêm hai cặp ở sequence 02 và 04, nhóm để Hold chờ coach xác nhận.
- Một lần đổi ý khi thấy số liệu mới: lúc đầu tôi nghĩ hai hộp track 8 và 10 trùng nhau do vẽ dư, vì thấy điểm LiDAR của hai xe như còn cách nhau. Số liệu cho thấy từ frame 11 không còn khoảng trống giữa hai cụm điểm. Tôi xem lại trong CVAT và thấy đúng như vậy, nên không coi đây là lỗi vẽ dư nữa.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: xe đỗ. Ở sequence 01 cam03, xe đỗ cũng lệch như xe chạy nên là calibration. Ở sequence 03 cam05, xe đỗ chỉ lệch 1,9 px còn xe chạy lệch 12,5 px nên là đồng bộ.

## 3. Bằng chứng

- Tệp phụ trách trong `ket-qua/`: `thresholds.yaml`, `check_report.md`, `present.pdf` (slide 1, 3).
- Các dòng đã ghi / phụ trách trong `ket-qua/`: toàn bộ `thresholds.yaml` và `check_report.md`; 2 dòng của `flags_01.csv` (đã xem 2, đúng 2); mục T1 trong `TEAM.md`.
- Lượt mở ảnh: tôi đã lướt ảnh camera qua cả 20 frame của sequence 01, vượt mức 10 lượt mỗi sequence. `audit_log.csv` mới ghi 3 lượt đại diện dưới tên tôi, chờ coach hướng dẫn cách tính.
- Dùng AI: Claude Code hỗ trợ tính số liệu và soạn nháp báo cáo này, gồm cả phần trả lời Exit ticket. Phần quan sát trên CVAT do tôi tự xem.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Nhiều khả năng ảnh và nhãn lệch nhau về thời gian (lỗi đồng bộ), mã `SNS` hoặc `PRC`. Xe đỗ đứng yên nên ảnh chụp sớm hay muộn một chút vẫn khớp, còn xe chạy đã đi thêm một đoạn nên hộp trượt khỏi xe. Nếu là calibration thì xe đỗ cũng phải lệch, như cam03 của sequence 01 mà tôi đã xem: mọi xe đều lệch trái. Trường hợp trong câu hỏi giống cam05 của sequence 03.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Ngưỡng được chọn từ phân bố của sequence 01–04, nên kết quả tốt trên bốn sequence đó chưa chứng minh được gì cho dữ liệu mới. Sequence 05 là phép thử cho việc này. Nếu xem kết quả rồi mới chỉnh, ví dụ hạ `moving_px` để bắt thêm cờ, thì ngưỡng đã được chỉnh theo đáp án và phép thử mất giá trị. Tag `lock-d27` cho người chấm thấy ngưỡng có trước kết quả.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: 80 m/s là 288 km/h, xe con không chạy được như vậy, nên lỗi nằm ở nhãn. Nguyên nhân 1: hai xe bị đổi ID cho nhau. Nguyên nhân 2: vẫn là xe đó nhưng hộp bị đặt sai chỗ ở một frame. Tôi mở một ảnh ở frame ngay sau cú nhảy, trên camera thấy được vị trí mới của hộp. Nếu hộp ôm khít một xe khác thì là đổi ID; nếu hộp nằm ở chỗ không có xe thì là đặt sai hộp. Track 4 và 6 của sequence 03 là trường hợp đầu: cả hai cùng nhảy 84 m/s và đổi đúng vị trí cho nhau.
