# Báo cáo cá nhân — Đỗ Thị Huyền-2A202604048

## 1. Thông tin thành viên

- Họ tên: Đỗ Thị Huyền
- MSSV: 2A202604048
- Email: hdo110194@gmail.com
- Bí danh & vai trò trong nhóm: P3 · Trưởng nhật ký (`audit_log.csv`) kiêm Điều phối (giữ giờ, `present.pdf`); giữ seq03 trên CVAT

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: `moving_px: 6.0` cho luật `moving_only`. Trên 10 camera sạch của seq 01–04, hiệu "xe chạy − xe đỗ" theo từng frame tối đa 4,5 px (p95 2,3 px); trên seq03 cam05, hiệu này là 6,3–15 px ở frame 0–9. Ngưỡng 6 px nằm giữa hai nhóm: cao hơn mức nhiễu lớn nhất của camera sạch và thấp hơn mức lệch nhỏ nhất của camera lỗi.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): seq03, cờ `moving_only` cam05 frame 0–9, **đúng**. Ở frame 0 trên cam05, xe đỗ track 5 lệch ~1 px còn xe chạy track 7 lệch ~18 px (hộp trượt khỏi thân xe). Cùng xe 7 trên cam01 chỉ lệch ~2 px. Chỉ xe chạy lệch và chỉ trên một camera, nên đây là lỗi đồng bộ thời gian của cam05 (SNS/PRC), không phải calibration hay lỗi nhãn.
- Một lần đổi ý khi thấy số liệu mới: lúc đầu tôi định ghi Rework cả 20 frame của seq03 cam05 vì nghĩ lệch đồng bộ thì kéo dài suốt sequence. Bảng độ lệch theo frame cho thấy xe chạy lệch 15 px ở frame 0–4 rồi giảm dần, và lượt 11 ở frame 15 chỉ còn ~5 px, dưới ngưỡng 6 px. Vì vậy nhóm ghi đoạn bị cờ là frame 0–9, còn điều kiện mở lại vẫn yêu cầu `moving_only` < 6 px trên cả 20 frame sau khi đồng bộ lại.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: xe đỗ có lệch hay không. Xe đỗ đứng yên nên lệch thời gian không ảnh hưởng tới nó. Nếu xe đỗ khớp mà xe chạy lệch thì là đồng bộ (seq03 cam05: 1 / 18 px). Nếu xe đỗ cũng lệch như xe chạy thì là calibration (seq01 cam03: 16 / 24 px).

## 3. Bằng chứng

- `ket-qua/audit_log.csv`: người duy nhất ghi nhật ký cho cả nhóm, 27/30 lượt (seq01 5, seq02 2, seq03 9, seq04 4, seq05 7); giữ giới hạn ≤ 3 lượt mỗi track và ≤ 10 lượt mỗi sequence. Các lượt của tôi: lượt 8–16 trên seq03 (reviewer P3).
- `ket-qua/flags_03.csv`: xác nhận 4 cờ seq03 (`moving_only` cam05, `yaw_flip` track 2, `implied_speed` track 4 và 6), đều đúng.
- `ket-qua/check_report.md`: số px cho phần phân biệt đồng bộ và calibration của seq03 cam05.
- `ket-qua/present.pdf`: slide 3 (calibration hay đồng bộ) và slide 5 (quyết định và điều kiện); ghép 5 slide và giữ giờ trình bày.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Nhiều khả năng là lệch đồng bộ thời gian giữa camera và LiDAR, mã `SNS` (có thể ghi `PRC` nếu lỗi do khâu xử lý timestamp). Xe đỗ khớp nghĩa là calibration của camera vẫn đúng. Trong khoảng trễ, xe chạy đã đi thêm một đoạn nên hộp chiếu tụt lại sau thân xe, giống seq03 cam05 của nhóm (đỗ 1 px, chạy 18 px).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để kết quả trên seq05 phản ánh đúng bộ kiểm tra sẽ hoạt động thế nào trên dữ liệu mới. Nếu được nhìn kết quả rồi mới chỉnh ngưỡng, nhóm sẽ vô tình chỉnh cho khớp với lỗi đã thấy và đánh giá quá cao bộ kiểm tra. Tag `lock-d27` trên GitHub cho coach thấy ngưỡng đã cố định trước khi nhóm nhận seq05.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: (1) Đổi ID giữa hai xe; (2) cuboid bị đặt nhầm chỗ trong một frame. Một lượt mở ảnh ở frame ngay sau bước nhảy là đủ: nếu hộp của track đó vẫn ôm đúng một xe khác (ở seq03, ID 4 chuyển từ xe x ≈ 23,0 m sang xe x ≈ 31,5 m, ID 6 chuyển ngược lại) thì là đổi ID; nếu hộp nằm trên đường trống, không có xe và không có điểm LiDAR thì là cuboid đặt sai vị trí.
