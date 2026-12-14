# Quyết định bàn giao · Day 27 · nhóm DaiHa

Mỗi dòng là một đơn vị nhỏ nhất: một camera từ frame F, một track trong một đoạn frame, hoặc cả sequence nếu sạch. Lỗi nhãn được tính theo track (không theo camera). Trong `qc6.csv`, lỗi nhãn nằm ở dòng camera nơi nhóm mở ảnh xác nhận.

<!-- [CHỜ] Bản nháp từ số liệu script. Sửa theo audit_log.csv sau khi mở ảnh; đơn vị nào nhìn thấy khác dự kiến thì đổi quyết định. -->

| Sequence | Đơn vị (camera/track/đoạn) | Quyết định | Con số làm bằng chứng | Điều kiện |
| --- | --- | --- | --- | --- |
| 01 | cam03 frame 8–19 | Rework · SNS | Độ lệch 1,10° trong 12 frame liền (frame 7: ~2 px). Xe đỗ ~19 px, xe chạy ~21 px, cùng lệch → calibration | Hiệu chỉnh lại extrinsic cam03 từ frame 8; mở lại khi `calib_step` < 0,5° trên frame 8–19 |
| 01 | track 3 frame 10–19 | Rework · LBL | l 4,35 → 5,44 m (+25%) so với 3 frame đầu | Đưa l về 4,35 m; mở lại khi `size_drift` = 0 cờ |
| 01 | cam01, cam05 (trừ track 3) | Release | Độ lệch trung vị ≤ 2,4 px, 0 cờ calib/sync | — |
| 02 | toàn bộ (3 camera, mọi track) | Release | 0 cờ; độ lệch tối đa 0,25°; chạy − đỗ ≤ 4,5 px | — |
| 03 | cam05 frame 0–9 | Rework · SNS (chấp nhận PRC) | Xe chạy − xe đỗ = 9,7 px (đỗ ~2 px, chạy 15 px ở frame 0–4); cùng xe khớp trên cam01/cam03 → đồng bộ | Đồng bộ lại timestamp cam05; mở lại khi `moving_only` < 6 px trên cả 20 frame. Frame 10–19: xe 7 còn ~5 px, kiểm lại sau khi đồng bộ |
| 03 | track 2 frame 6–9 | Rework · LBL | yaw −180° → 0° → −180° (nhảy 180°, 39/40 track khác nhảy 0°) | Sửa yaw về −180°; mở lại khi `yaw_flip` = 0 cờ |
| 03 | track 4 + track 6 frame 12–19 | Rework · LBL | Bước 11→12 là 84 m/s. Hai xe đỗ đổi chỗ x 23,1 ↔ 31,5 m và không đổi lại | Trả lại ID cho hai track từ frame 12; mở lại khi `implied_speed` = 0 cờ và x mỗi track liên tục |
| 03 | cam01, cam03 (trừ track 2/4/6) | Release | Độ lệch trung vị ≤ 2,2 px, 0 cờ calib/sync | — |
| 04 | track 5 frame 0–19 | Rework · LBL | l = 9,50 m, ngoài khoảng 3–6 m, cả 20 frame | Sửa l về 3–6 m theo điểm LiDAR; mở lại khi `size_plausible` = 0 cờ |
| 04 | track 90 frame 4–11 | Rework · LBL (chấp nhận MDL) | 0 điểm LiDAR trong 8 frame liền (track thật ít nhất 336 điểm) | Xoá box ma; mở lại khi `no_support` = 0 cờ |
| 04 | 3 camera (trừ track 5, 90) | Release | Độ lệch trung vị ≤ 3,1 px, 0 cờ calib/sync | — |
| 05 | cam01, cam03, cam05 | Hold | [CHỜ] chạy `flags_holdout.csv` một lần sau tag `lock-d27` | Điền theo cờ seq05 và lượt mở ảnh dự phòng (lượt 21–30); chưa xem thì giữ Hold, ghi "chưa kiểm" |

Mã nguyên nhân: `LBL` (người gán nhãn; box ma chấp nhận cả `MDL`), `MDL` (mô hình tiền gán nhãn / box ma), `SNS` (cảm biến/calib; đồng bộ chấp nhận cả `PRC`), `PRC` (quy trình/xử lý dữ liệu; đồng bộ chấp nhận cả `SNS`).
Hold: ghi rõ cần kiểm gì thêm.
