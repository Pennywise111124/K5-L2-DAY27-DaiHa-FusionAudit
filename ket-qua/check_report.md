# Bảng đúng/sai của bộ kiểm tra · Day 27 · nhóm DaiHa (nhánh B)

Người viết: P4 (Hà Huy Dũng, Trưởng QC). Số cờ lấy từ `ket-qua/flags_01..04.csv` chạy với `ket-qua/thresholds.yaml`. Cột "Đúng/Sai" chỉ điền sau khi mở ảnh trên CVAT, theo `ket-qua/audit_log.csv`.

<!-- [CHỜ] = chưa có kết quả thật. Trước khi nộp: grep "\[CHỜ\]" ket-qua/check_report.md phải trống. -->

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | 01 | 1 | [CHỜ] | [CHỜ] | [CHỜ] | [CHỜ] | cam03 frame 8–19, 1,10°. Lượt 1–3 (audit_log) |
| calib_step | 02, 03, 04 | 0 | — | — | — | — | Không cờ |
| moving_only | 03 | 1 | [CHỜ] | [CHỜ] | [CHỜ] | [CHỜ] | cam05 frame 0–9, chạy − đỗ 9,7 px. Lượt 8–11 |
| moving_only | 01, 02, 04 | 0 | — | — | — | — | Không cờ |
| size_plausible | 04 | 1 | [CHỜ] | [CHỜ] | [CHỜ] | [CHỜ] | Track 5 frame 0–19, l = 9,50 m. Lượt 17–18 |
| size_drift | 01 | 1 | [CHỜ] | [CHỜ] | [CHỜ] | [CHỜ] | Track 3 frame 10–19, l 4,35 → 5,44 m (+25%). Lượt 4–5 |
| yaw_flip (trong `size_drift`) | 03 | 1 | [CHỜ] | [CHỜ] | [CHỜ] | [CHỜ] | Track 2 frame 6–9, yaw −180° → 0°. Lượt 12–13 |
| implied_speed | 03 | 2 | [CHỜ] | [CHỜ] | [CHỜ] | [CHỜ] | Track 4 và 6, bước 11→12, 84 m/s. Lỗi thật kéo dài frame 12–19 (hai xe không đổi lại). Lượt 14–16 |
| no_support | 04 | 1 | [CHỜ] | [CHỜ] | [CHỜ] | [CHỜ] | Track 90 frame 4–11, 0 điểm LiDAR. Lượt 19–20 |
| floating (nhánh B) | 01–04 | 0 | — | — | — | — | Đáy box nằm trong −1,90 đến −1,71 m, không báo sai trên seq02 sạch |
| points_drop (nhánh B) | 01–04 | 0 | — | — | — | — | Track thật ≥ 336 điểm/frame, không báo sai trên seq02 sạch |
| **Tổng** | 01–04 | **8** | [CHỜ] | [CHỜ] | [CHỜ] | [CHỜ] | 1 + 1 + 1 + 1 + 1 + 2 + 1 = 8 cờ: seq01 2, seq02 0, seq03 4, seq04 2 |

Mỗi luật có 1–2 cờ, ít hơn 3, nên nhóm xem **tất cả** cờ. Hai luật nhánh B cho 0 cờ trên 01–04. Giá trị thật của hai luật chỉ đo được trên seq05.

## Sequence sạch và ngưỡng

Seq02 cho 0 cờ. Độ lệch lớn nhất trên mọi camera của seq02 là 0,25°, chỉ bằng một nửa tiêu chí lô 0,5°. Các ngưỡng còn lại cũng có khoảng trống rộng so với seq02: hiệu chạy − đỗ ≤ 4,5 px (ngưỡng 6), size_cv = 0, yaw jump = 0°. Nhóm mở thêm 2 lượt trên seq02 (lượt 6–7, cam03 frame 0, xe đỗ track 4 và xe chạy track 7): [CHỜ kết quả]. Nếu cả hai khớp thì ngưỡng không quá chặt và không cần nới. Nhóm **không** chỉnh ngưỡng vì seq02.

## Phân biệt đồng bộ và calibration

[CHỜ: thay số px đo trên CVAT/script]

- **seq01 cam03 từ frame 8 → calibration (SNS).** Xe đỗ track 4 lệch ~19 px, xe chạy track 7 lệch ~21–24 px, cùng chiều. Frame 7 chỉ ~2 px, nên đây là bước nhảy rồi giữ nguyên 12 frame (1,10°).
- **seq03 cam05 frame 0–9 → đồng bộ (SNS/PRC).** Xe đỗ track 4 lệch ~4 px, xe chạy track 7 lệch ~18 px. Cùng xe 7 trên cam01/cam03 khớp, nên lỗi chỉ nằm ở cam05. Frame 15: xe 7 còn ~5 px, chưa tới ngưỡng 6 px.

## Nhánh B · bảng độ lệch trung vị xe đỗ / xe chạy theo camera

Sinh lại bằng `python scripts/parked_moving_table.py --pack data --seqs 01 02 03 04 --thresholds ket-qua/thresholds.yaml`. Đơn vị px, trung vị cả sequence. Xe đỗ / xe chạy tách bằng `moving_speed_ms = 2.0`: track đỗ 0,36–0,75 m/s, track chạy 6,77–13,36 m/s. [CHỜ: dán bảng do script in ra]

| Seq | cam01 đỗ / chạy | cam03 đỗ / chạy | cam05 đỗ / chạy |
| --- | --- | --- | --- |
| 01 | 2,4 / 2,0 | **15,8 / 13,3** (19 / 21 từ frame 8) | 2,4 / 2,2 |
| 02 | 1,7 / 2,3 | 1,6 / 3,1 | 2,1 / 2,5 |
| 03 | 2,2 / 1,7 | 2,1 / 2,2 | **2,1 / 9,6** |
| 04 | 2,6 / 2,1 | 1,8 / 2,9 | 3,1 / 2,3 |

Cách đọc: seq01 cam03 có **cả xe đỗ lẫn xe chạy** lệch → calibration. Seq03 cam05 có **chỉ xe chạy** lệch → đồng bộ. Mười camera còn lại có cả hai nhóm ≤ 3,1 px.
