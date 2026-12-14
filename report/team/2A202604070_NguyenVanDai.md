# Báo cáo cá nhân — Nguyễn Văn Đại-2A202604070

## 1. Thông tin thành viên

- Họ tên: Nguyễn Văn Đại
- MSSV: 2A202604070
- Email: vdai20204@gmail.com
- Bí danh & vai trò trong nhóm: P1 · Trưởng guideline (chốt `thresholds.yaml`) kiêm chủ repo; giữ seq01 và seq05 trên CVAT; gắn tag `lock-d27` và chạy seq05

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: `moving_speed_ms: 2.0`. 24 track đỗ có tốc độ 0,36–0,75 m/s (nhiễu vị trí), 16 track chạy có 6,77–13,36 m/s. Ngưỡng 2,0 nằm giữa khoảng trống 0,75 → 6,77 m/s, nên đổi ngưỡng trong khoảng này không làm xe nào đổi nhóm. Ngoài ra `v_max_car_ms: 30`: track thật nhanh nhất 14,1 m/s giữa hai frame, bước nhảy đổi ID 84 m/s.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): seq01, cờ `calib_step` cam03 frame 8–19, **đúng**. Frame 7 track 2 (xe đỗ) lệch ~1 px; frame 8 cùng xe lệch sang trái ~16 px, xe chạy track 7 cũng lệch trái ~24 px. Mọi khung trên cam03 dời cùng chiều từ một frame rồi giữ nguyên, nên đây là calibration chứ không phải đồng bộ.
- Một lần đổi ý khi thấy số liệu mới: kế hoạch ban đầu dùng track 4 làm xe đỗ cho lượt 1–2 trên cam03. Khi dựng lại khung hình, track 4 bị xe tím (track 8) che gần hết nên không nhìn được mép xe. Tôi đổi sang track 2 (lộ rõ mép trái), vẫn trong giới hạn 3 lượt mỗi track. Cùng lý do, lượt 8 trên seq03 cam05 đổi từ track 4 sang track 5.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: so xe đỗ với xe chạy trên cùng camera và cùng frame. Nếu xe đỗ cũng lệch như xe chạy và lệch bắt đầu từ một frame rồi giữ nguyên thì là calibration (seq01 cam03: 16 / 24 px). Nếu xe đỗ khớp mà chỉ xe chạy lệch thì là đồng bộ (seq03 cam05: 1 / 18 px).

## 3. Bằng chứng

- `TEAM.md`: điền thông tin nhóm và mục T1 (frame 0 seq01, track 4 và track 7 khớp ở cả 3 camera).
- `ket-qua/thresholds.yaml`: chốt 6 ngưỡng kèm lý do; khóa bằng tag `lock-d27`.
- `ket-qua/audit_log.csv`: lượt 1–5 (seq01, reviewer P1) và lượt 21–24 (seq05 cam01, reviewer P1).
- `ket-qua/flags_01.csv`: xác nhận 2 cờ seq01 (`calib_step`, `size_drift`), đều đúng.
- `ket-qua/flags_holdout.csv`: chạy seq05 đúng một lần sau tag; xác nhận cờ `calib_step` cam01 frame 12–19 (0,71–0,75°).
- `ket-qua/present.pdf`: slide 1 (ngưỡng và lý do).

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi đồng bộ thời gian giữa camera và LiDAR, mã `SNS` (hoặc `PRC` nếu do bước xử lý gán timestamp). Xe đỗ không di chuyển nên lệch thời gian không làm nó lệch. Xe chạy đã đi thêm một đoạn trong khoảng trễ, nên hộp tụt lại sau thân xe, và xe càng nhanh càng lệch nhiều. Nếu là calibration thì xe đỗ cũng phải lệch như vậy.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để seq05 là phép thử thật trên dữ liệu chưa thấy. Nếu được chỉnh ngưỡng sau khi xem kết quả seq05, nhóm có thể vô tình chỉnh cho khớp với đáp án và con số precision/recall sẽ đẹp giả. Tag `lock-d27` chứng minh ngưỡng nhóm dùng cho seq05 đã có từ trước khi nhận dữ liệu đó.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: (1) Đổi ID: track bị gán sang một xe khác ở vị trí khác. (2) Box sai vị trí ở một frame: người gán nhãn đặt nhầm cuboid ra chỗ trống rồi frame sau trả về. Mở frame ngay sau bước nhảy: nếu khung vẫn ôm khít một xe thật nhưng đó là xe khác (và track kia nhảy ngược lại) thì là đổi ID; nếu khung nằm ở chỗ không có xe (0 điểm LiDAR) thì là box sai vị trí. Seq03 track 4 ↔ 6 và seq05 track 3 ↔ 8 đều là trường hợp đổi ID.
