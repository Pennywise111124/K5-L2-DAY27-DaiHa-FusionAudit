# Nội dung slide 2 và 4 — Hiếu (P2)

Nguồn: flags_01..04.csv, flags_holdout.csv, audit_log.csv, check_report.md và decision.md sau khi đồng bộ origin/main tại e9d4a25. Kết luận quan sát ảnh do nhóm ghi; AI không xem ảnh.

## Slide 2 — Cờ đúng và giới hạn kết quả

| Nội dung | Kết quả |
| --- | --- |
| Cờ đúng minh họa | Seq01 track 3, frame 10–19: chiều dài 4,35 → 5,44 m (+25%); theo nhật ký, điểm LiDAR vẫn trải 4,35 m trong box dài hơn |
| Precision thực hành | 8/8 cờ đã xem đúng, 0 cờ sai; số cờ seq01–04: 2/0/4/2 |
| Trường hợp dễ nhầm | Seq03 track 2, yaw_flip frame 6–9: khung chiếu gần như không đổi (5–6 px), nhưng mũi tên hướng 3D đảo 180 độ theo check_report |
| Hai luật mới | floating=0 và points_drop=0 trên seq01–04; không đủ mẫu dương để tính precision riêng |
| Giới hạn | 0 cờ sai trên 8 đã xem là kết quả mẫu nhỏ; chưa chứng minh luật luôn đúng |

## Slide 4 — Seq05 với ngưỡng đã khóa

| Nội dung | Kết quả từ hồ sơ nhóm |
| --- | --- |
| Mốc khóa | Tag lock-d27; nhóm đưa kết quả holdout lên commit e71619d. Không chạy lại seq05 trong lượt đồng bộ này |
| Calibration | Cam01 frame 12–19: calib_step 0,75 độ; nhật ký ghi xe đỗ lệch 19 px, xe chạy 11 px cùng chiều → SNS |
| Đổi ID | Track 3 và 8, bước frame 14→15: 95 và 91 m/s; Rework frame 15–19 → LBL |
| Cờ và precision | 3 cờ, đã xác nhận 3, đúng 3, sai 0 → 3/3 |
| Hai luật mới | floating=0; points_drop=0; chưa chứng minh khả năng bắt lỗi dương |
| Quỹ lượt | Nhật ký nhóm 27/30 lượt; tổng precision thực hành + holdout 11/11 |
| Điều kiện mở lại | Hiệu chỉnh calibration cam01 xuống dưới 0,5 độ trên đoạn lỗi; đổi lại ID 3/8 và kiểm implied_speed sau sửa |

Chuyển nội dung cho Huyền ghép present.pdf; chỉ dùng bảng và số, không dán ảnh dữ liệu.
