# Báo cáo cá nhân — Triệu Hoàng Hiếu-2A202603294

## 1. Thông tin thành viên

- Họ tên: Triệu Hoàng Hiếu
- MSSV: 2A202603294
- Email: hieuwewe123@gmail.com
- Bí danh & vai trò trong nhóm: P2 · Người chạy lệnh (`labkit`, `fusion_checks_l2.py`, giữ tên tệp) và viết 2 luật nhánh B; giữ seq02 trên CVAT và xác nhận cờ đổi ID của seq05

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: `points_drop_ratio: 0.3` cho luật nhánh B `points_drop`. Trên seq 01–04, track thật có ít nhất 336 điểm LiDAR mỗi frame (trung vị mỗi track khoảng 360–600) và không frame nào rơi dưới 30% trung vị của chính track đó. Ngưỡng 0,3 vì vậy chỉ báo khi một xe gần như mất hết điểm, không báo nhầm khi số điểm dao động bình thường. Kèm theo `floating_m: 0.3`: đáy box seq 01–04 chỉ dao động trong 0,19 m (−1,90 đến −1,71 m).
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): seq05, cờ `implied_speed` track 3 và 8, frame 14→15, cam05, **đúng**. Ở frame 14, ID 3 nằm trên xe đỗ x ≈ 18,9 m, khung lệch ~1 px. Ở frame 15, ID 3 nhảy sang xe đang chạy x ≈ 13,6 m (95 m/s), còn ID 8 (xe chạy) dừng lại đúng chỗ xe đỗ. Cả hai khung vẫn ôm khít một xe thật, nên lỗi là đổi ID (LBL) chứ không phải box sai vị trí.
- Một lần đổi ý khi thấy số liệu mới: lúc đầu tôi nghĩ đoạn lỗi của cờ đổi ID chính là `frame_from`–`frame_to` mà script ghi (14–15). Khi xem frame 15 thấy ID 8 đứng yên tại chỗ xe đỗ, và số liệu cho thấy nó giữ nguyên tới frame 19, nên đơn vị cần Rework là track 3 và 8 trên **frame 15–19**. Seq03 track 4/6 cũng vậy: cờ báo 11→12, đoạn lỗi thật là 12–19.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: độ lệch có phụ thuộc tốc độ hay không. Lệch calibration thì xe đỗ và xe chạy đều có thể lệch cùng chiều (seq05 cam01: đỗ 19 px, chạy 11 px). Không cần hiệu "xe chạy − xe đỗ" bằng hoặc gần 0 để nhận ra dấu hiệu này; cần so sánh cùng camera, cùng frame và mốc trước bước nhảy. Lệch đồng bộ thì hiệu đó lớn vì chỉ xe chạy lệch (seq03 cam05: chạy − đỗ 9,7 px, ngưỡng `moving_only` là 6 px).

## 3. Bằng chứng

- `ket-qua/track_health_01..04.csv`: chạy `python -m labkit --health` cho 4 sequence thực hành.
- `ket-qua/flags_01..04.csv`: chạy `fusion_checks_l2.py` với `ket-qua/thresholds.yaml`, ra 2 / 0 / 4 / 2 cờ.
- `scripts/fusion_checks_l2.py`: thêm 2 luật nhánh B `floating` và `points_drop` (theo khuôn `rule_template()`), cho 0 cờ trên seq 01–05 và không báo sai trên seq02 sạch.
- `ket-qua/audit_log.csv`: lượt 25–27 (seq05 cam05, track 3 và 8, reviewer P2).
- `ket-qua/flags_holdout.csv`: điền `checked/correct` cho 2 cờ `implied_speed` của seq05.
- `ket-qua/present.pdf`: slide 2 (cờ đúng và cờ "gần sai") và slide 4 (kết quả seq05).

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Ảnh camera và point cloud được ghi ở hai thời điểm hơi khác nhau, tức là lệch đồng bộ thời gian. Mã `SNS` nếu lỗi nằm ở cảm biến/trigger, hoặc `PRC` nếu do bước xử lý gán sai timestamp. Dấu hiệu này ít phù hợp với lỗi calibration đơn thuần, vì calibration sai thường cũng làm xe đỗ lệch; cần đối chiếu thêm để kết luận. Để chắc chắn hơn, so thêm một xe chạy nhanh hơn: lệch đồng bộ thì xe nhanh hơn sẽ lệch nhiều hơn.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Ngưỡng chọn trên seq 01–04 luôn có nguy cơ "học thuộc" bốn sequence đó. Seq05 chỉ đo được khả năng tổng quát của bộ kiểm tra nếu ngưỡng không được sửa sau khi thấy kết quả. Tag `lock-d27` ghi lại đúng commit ngưỡng trước khi nhóm nhận seq05, nên coach kiểm được nhóm đã chạy một lần và không chỉnh cho khớp.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Có thể là đổi ID giữa hai xe, hoặc cuboid bị đặt nhầm vị trí trong một frame. Mở frame ngay sau bước nhảy và xem khung của track đó: nếu khung vẫn ôm khít một xe thật khác và track còn lại nhảy ngược lại (như seq05 track 3 ↔ 8) thì là đổi ID; nếu khung nằm ở chỗ trống, không có xe và không có điểm LiDAR thì là box đặt sai vị trí.
