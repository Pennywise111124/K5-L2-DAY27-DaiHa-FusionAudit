# Quyết định bàn giao · Day 27 · nhóm DaiHa

Quyết định ở đơn vị nhỏ nhất: một camera từ frame F, hoặc một track trong một khoảng frame. Mọi số liệu lấy từ `flags_*.csv`, `audit_log.csv` (27/30 lượt) và `check_report.md`. Lỗi nhãn (LBL) là lỗi của cuboid 3D nên xuất hiện trên mọi camera nhìn thấy track đó; trong `qc6.csv` nhóm ghi chúng ở dòng camera đã mở ảnh để xác nhận.

| Sequence | Đơn vị (camera/track/đoạn) | Quyết định | Con số làm bằng chứng | Điều kiện |
| --- | --- | --- | --- | --- |
| 01 | cam03, frame 8–19 | Rework · SNS | 1,10° (trung vị 19 px xe đỗ, 21 px xe chạy, cùng chiều); frame 7 chỉ 1–3 px | Hiệu chỉnh lại extrinsic cam03 từ frame 8; mở lại khi `calib_step` < 0,5° trên frame 8–19 |
| 01 | track 3, frame 10–19 | Rework · LBL | l 4,35 → 5,44 m (+25%); điểm LiDAR vẫn trải 4,35 m | Đưa l về 4,35 m; mở lại khi `size_drift` = 0 cờ |
| 01 | cam01, cam05, các track khác | Release | 0 cờ; độ lệch ≤ 2,4 px | — |
| 02 | Toàn bộ (3 camera, 10 track) | Release | 0 cờ; độ lệch tối đa 0,25°; lượt 6–7 khớp (2 px, 6 px) | — |
| 03 | cam05, frame 0–9 | Rework · SNS (đồng bộ, chấp nhận PRC) | Xe chạy track 7 lệch 18 px, xe đỗ track 5 lệch 1 px; cùng xe 7 trên cam01 lệch 2 px; chạy − đỗ 9,7 px | Đồng bộ lại timestamp cam05; mở lại khi `moving_only` < 6 px trên cả 20 frame |
| 03 | track 2, frame 6–9 | Rework · LBL | yaw −180° → 0° → −180° khi xe đứng yên | Đặt lại yaw −180°; mở lại khi `yaw_flip` = 0 cờ |
| 03 | track 4 và 6, frame 12–19 | Rework · LBL | Bước nhảy 84 m/s ở 11→12; ID 4 chuyển từ x ≈ 23,0 sang 31,5 m, ID 6 ngược lại, không đổi lại | Đổi lại ID trên frame 12–19; mở lại khi `implied_speed` = 0 cờ |
| 03 | cam01, cam03 (hình học) | Release | 0 cờ calib/sync; độ lệch ≤ 2,2 px | — |
| 04 | track 5, frame 0–19 | Rework · LBL | l = 9,50 m (khoảng hợp lý 3–6 m); điểm LiDAR chỉ trải 4,77 m | Sửa l về khoảng 4,8 m; mở lại khi `size_plausible` = 0 cờ |
| 04 | track 90, frame 4–11 | Rework · LBL (chấp nhận MDL) | 0 điểm LiDAR trong 8 frame (track thật ≥ 336); khung nằm trên đường trống | Xoá track 90; mở lại khi `no_support` = 0 cờ |
| 04 | 3 camera, các track khác | Release | 0 cờ calib/sync; độ lệch ≤ 3,1 px | — |
| 05 | cam01, frame 12–19 | Rework · SNS | 0,75° (~13 px); frame 11 là 0,16°, frame 12 là 0,71°; xe đỗ track 2 lệch 19 px, xe chạy track 7 lệch 11 px, cùng chiều | Hiệu chỉnh lại extrinsic cam01 từ frame 12; mở lại khi `calib_step` < 0,5° trên frame 12–19 |
| 05 | track 3 và 8, frame 15–19 | Rework · LBL | Bước nhảy 95 và 91 m/s ở 14→15; ID 3 (xe đỗ x ≈ 18,9 m) chuyển sang xe đang chạy, ID 8 dừng ở x ≈ 18,9 m | Đổi lại ID trên frame 15–19; mở lại khi `implied_speed` = 0 cờ |
| 05 | cam01 frame 0–11, cam03, cam05 (hình học) | Release | 0 cờ calib/sync; cam03/cam05 ≤ 0,14° | — |

Mã nguyên nhân: `LBL` (người gán nhãn; box ma chấp nhận cả `MDL`), `MDL` (mô hình tiền gán nhãn / box ma), `SNS` (cảm biến/calib; đồng bộ chấp nhận cả `PRC`), `PRC` (quy trình/xử lý dữ liệu; đồng bộ chấp nhận cả `SNS`).

Giới hạn: seq05 chỉ bắt được hai họ lỗi (calibration, đổi ID). Nhóm không có nhãn chuẩn nên không biết seq05 còn lỗi nào dưới ngưỡng; độ lệch, kích thước và số điểm LiDAR của các track còn lại nằm trong khoảng của seq 01–04 sạch. Precision 11/11 (8 cờ seq 01–04 và 3 cờ seq05) là trên mẫu nhỏ.