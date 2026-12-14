# Báo cáo cá nhân — Triệu Hoàng Hiếu — 2A202603294

## 1. Thông tin thành viên

- Họ tên: Triệu Hoàng Hiếu.
- MSSV: 2A202603294 (khớp TEAM.md).
- Email: hieuwewe123@gmail.com (theo TEAM.md).
- Bí danh và vai trò: P2, người chạy lệnh; phụ trách seq02 và seq05.
- Trạng thái: Đã chạy dữ liệu thực hành seq01–04; cập nhật kết quả xác nhận và seq05 theo hồ sơ nhóm trên origin/main, commit e9d4a25.

## 2. Phần việc phụ trách và đóng góp cụ thể

- Chuẩn bị hai luật nhánh B trong scripts/fusion_checks_l2.py: floating và points_drop.
- floating so sánh đáy box với trung vị đáy các box cùng frame; báo khi lệch quá floating_m trong ít nhất hai frame liên tiếp. Mốc mặc định là 0,3 m, lấy từ kế hoạch; đã kiểm đáy box thực hành từ -1,90 đến -1,71 m; luật cho 0 cờ. Trung vị này là ước lượng, có thể sai khi nhiều box cùng lệch.
- points_drop đếm điểm LiDAR bên trong box, loại vùng sát đáy 0,2 m; báo khi số điểm dưới points_drop_ratio lần trung vị của track trong ít nhất hai frame liên tiếp. Mặc định là 0,3; trên seq01–04 tỷ lệ thấp nhất ở track có trung vị điểm dương là 0,663, luật cho 0 cờ. Track có trung vị 0 được bỏ qua để tránh trùng chức năng no_support.
- Ngưỡng đề xuất: moving_speed_ms=2,0 và v_max_car_ms=30 theo kế hoạch nhóm. Đã tính từ dữ liệu: 25/41 track có tốc độ 0–0,75 m/s, 16/41 track có tốc độ 6,77–13,36 m/s; bước vận tốc dưới 30 lớn nhất 14,1 m/s, bước bất thường lớn nhất 84,5 m/s. Đại cần duyệt trước khi khóa.
- Cờ xác nhận theo nhật ký nhóm: seq05, track 3, cam05, frame 14→15 có bước nhảy 95 m/s; audit_log ghi P2 thấy ID 3 chuyển từ xe đỗ x≈18,9 m sang xe chạy x≈13,6 m, box vẫn ôm xe. Track 8 chuyển ngược lại: lỗi đổi ID, đúng theo flags_holdout.csv; phạm vi Rework frame 15–19. Đây là thông tin từ nhật ký nhóm, AI không trực tiếp xem ảnh.
- Một lần đổi ý khi thấy số liệu mới: Kế hoạch ghi 40 track, nhưng bốn CSV thực tế có 41 track, trong đó seq04 có track 90. Dùng tổng thực tế 41 khi mô tả phân bố; không chép nguyên số 40 trong kế hoạch.
- Dấu hiệu phân biệt: xe đỗ và xe chạy cùng lệch gợi ý calibration; chỉ xe chạy lệch gợi ý đồng bộ thời gian. Cần so sánh cùng camera, cùng frame và ghi số px thực tế.

## 3. Bằng chứng và việc còn lại

- Đã chuẩn bị CVAT 2.85.0 và task seq02 (task 77, job 88): 20 frame, 10 track, 60 bản ghi camera-frame đủ calibration; check_setup trả về Sẵn sàng.
- Mã hai luật nằm trong scripts/fusion_checks_l2.py; đã chạy trên seq01–04; cần đưa vào commit mang tag lock-d27.
- Đã tạo đủ track_health_01..04.csv và flags_01..04.csv: lần lượt 2/0/4/2 cờ, tổng 8. Cả hai luật mới cho 0 cờ. Số tổng hợp và bảng px nằm ở ket-qua/hieu_run.md.
- Các CSV hiện trên repo nhóm đã có checked=yes, correct=yes: 8/8 cờ thực hành và 3/3 cờ holdout. Giữ nguyên bản nhóm, không ghi đè bằng CSV chưa xác nhận của lượt chạy local.
- Nhóm đã đưa kết quả seq05 lên commit e71619d sau tag lock-d27: calib_step cam01 frame 12–19, 0,75 độ; implied_speed track 3 và 8 bước 14→15, 95 và 91 m/s. Lượt làm việc này chỉ đọc kết quả đã có, không chạy lại seq05 hoặc sửa ngưỡng.
- Slide 2 và 4: xem ket-qua/hieu_slides.md; đã cập nhật từ flags và audit_log của nhóm.
- Có sử dụng AI hỗ trợ soạn mã và bản nháp. RULES.md bản nhóm đã bổ sung cho phép AI. AI chỉ đọc số liệu/mã nguồn; phần quan sát ảnh dẫn từ audit_log và check_report của nhóm.

## 4. Exit ticket (bản nháp để Hiếu tự đọc và diễn đạt lại)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Nhiều khả năng lệch đồng bộ thời gian camera–LiDAR, mã SNS hoặc PRC. Cần so sánh xe đỗ và xe chạy cùng camera/frame và kiểm tra camera khác để củng cố kết luận.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Để đánh giá khả năng áp dụng lên dữ liệu chưa dùng chọn ngưỡng, tránh sửa ngưỡng theo kết quả kiểm tra và làm đánh giá thiếu khách quan.
3. **Cờ implied_speed báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Có thể đổi ID giữa hai xe hoặc box bị đặt sai vị trí. Mở frame ngay sau bước nhảy, chọn track bị báo và đối chiếu xe trong ảnh: nếu box theo một xe khác thì nghi đổi ID; nếu box nằm lệch hoặc ở vùng trống thì nghi vị trí box sai. Đối chiếu thêm frame trước nếu cần và còn quỹ lượt.
