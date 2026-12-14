# Bảng đúng/sai của bộ kiểm tra · Day 27 · nhóm DaiHa (nhánh B)

Người viết: P4 (Hà Huy Dũng, Trưởng QC). Số cờ lấy từ `ket-qua/flags_01..04.csv` chạy với `ket-qua/thresholds.yaml`. Cột Đúng/Sai điền theo các lượt mở ảnh trong `ket-qua/audit_log.csv` (lượt 1–20, quỹ còn 10 lượt cho seq05).

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | 01 | 1 | 1 | 1 | 0 | 1/1 | cam03 frame 8–19, 1,10°. Lượt 1–3: frame 7 lệch ~1 px; frame 8 xe đỗ track 2 lệch ~16 px, xe chạy track 7 lệch ~24 px, cùng chiều sang trái |
| calib_step | 02, 03, 04 | 0 | — | — | — | — | Không cờ |
| moving_only | 03 | 1 | 1 | 1 | 0 | 1/1 | cam05 frame 0–9, chạy − đỗ 9,7 px. Lượt 8–11: xe đỗ track 5 lệch ~1 px, xe chạy track 7 lệch ~18 px; cùng xe 7 trên cam01 lệch ~2 px |
| moving_only | 01, 02, 04 | 0 | — | — | — | — | Không cờ |
| size_plausible | 04 | 1 | 1 | 1 | 0 | 1/1 | Track 5 frame 0–19, l = 9,50 m. Lượt 17–18: điểm LiDAR chỉ trải 4,77 m trong box dài 9,50 m, giữ nguyên ở frame 10 |
| size_drift | 01 | 1 | 1 | 1 | 0 | 1/1 | Track 3 frame 10–19, l 4,35 → 5,44 m (+25%). Lượt 4–5: viền rộng 180 px → 201 px, khối xe vẫn 181 px; điểm LiDAR vẫn trải 4,35 m |
| yaw_flip (trong `size_drift`) | 03 | 1 | 1 | 1 | 0 | 1/1 | Track 2 frame 6–9, yaw −180° → 0°. Lượt 12–13: khung chiếu trên ảnh gần như không đổi (lệch 5–6 px), nhưng mũi tên hướng trong cảnh 3D đảo 180° khi xe đứng yên |
| implied_speed | 03 | 2 | 2 | 2 | 0 | 2/2 | Track 4 và 6, bước 11→12, 84 m/s. Lượt 14–16: ID 4 nhảy từ xe ở x ≈ 23,0 m sang xe ở x ≈ 31,5 m, ID 6 nhảy ngược lại; cả hai khung vẫn ôm khít xe (lệch 1–3 px). Lỗi thật kéo dài frame 12–19 vì hai xe không đổi lại |
| no_support | 04 | 1 | 1 | 1 | 0 | 1/1 | Track 90 frame 4–11, 0 điểm LiDAR. Lượt 19–20: khung nằm trên mặt đường trống giữa hai xe; không có box 2D nào trong 120 px (gần nhất cách 157 px) |
| floating (nhánh B) | 01–04 | 0 | — | — | — | — | Đáy box nằm trong −1,90 đến −1,71 m, không báo sai trên seq02 sạch |
| points_drop (nhánh B) | 01–04 | 0 | — | — | — | — | Track thật ≥ 336 điểm/frame, không báo sai trên seq02 sạch |
| **Tổng** | 01–04 | **8** | **8** | **8** | **0** | **8/8** | seq01 2, seq02 0, seq03 4, seq04 2 |

Mỗi luật có 1–2 cờ, ít hơn 3, nên nhóm xem **tất cả** cờ. Precision 8/8 trên mẫu nhỏ chỉ cho biết chưa thấy cờ sai, chưa phải bằng chứng luật luôn đúng. Hai luật nhánh B cho 0 cờ trên 01–04. Giá trị thật của hai luật chỉ đo được trên seq05.

Lượt mở ảnh đã dùng: 20/30 (seq01 5, seq02 2, seq03 9, seq04 4). Không track nào quá 3 lượt (nhiều nhất là track 7 của seq03 với 3 lượt).

## Sequence sạch và ngưỡng

Seq02 cho 0 cờ. Độ lệch lớn nhất trên mọi camera của seq02 là 0,25°, chỉ bằng một nửa tiêu chí lô 0,5°. Các ngưỡng còn lại cũng có khoảng trống rộng so với seq02: hiệu chạy − đỗ ≤ 4,5 px (ngưỡng 6), size_cv = 0, yaw jump = 0°. Nhóm mở thêm 2 lượt trên seq02 (lượt 6–7, cam03 frame 0): xe đỗ track 4 lệch ~2 px, xe chạy track 7 lệch ~6 px, cả hai viền ôm khối xe. Ngưỡng không quá chặt, nhóm **không** chỉnh ngưỡng vì seq02.

## Phân biệt đồng bộ và calibration

- **seq01 cam03 từ frame 8 → calibration (SNS).** Xe đỗ track 2 lệch ~16 px, xe chạy track 7 lệch ~24 px, cùng chiều sang trái. Frame 7 cả hai chỉ lệch 1–3 px. Trung vị cả camera ở frame 8–19 là 19 px (đỗ) và 21 px (chạy), tương đương ~1,10°, giữ nguyên suốt 12 frame. Xe đỗ và xe chạy lệch như nhau, kiểu bậc thang từ một frame → lỗi calibration của cam03.
- **seq03 cam05 frame 0–9 → đồng bộ (SNS/PRC).** Xe đỗ track 5 lệch ~1 px, xe chạy track 7 lệch ~18 px. Cùng xe 7 trên cam01 chỉ lệch ~2 px, nên lỗi chỉ nằm ở cam05. Frame 15: xe 7 còn ~5 px, dưới ngưỡng 6 px. Chỉ xe chạy lệch, xe đỗ khớp → lỗi đồng bộ thời gian của cam05.

## Nhánh B · bảng độ lệch trung vị xe đỗ / xe chạy theo camera

Sinh lại bằng `python scripts/parked_moving_table.py --pack data --seqs 01 02 03 04 --thresholds ket-qua/thresholds.yaml`. Đơn vị px, trung vị cả sequence. Tách xe đỗ / xe chạy bằng `moving_speed_ms = 2.0`: 25 track đỗ (0,0–0,8 m/s, tính cả track 90), 16 track chạy (6,8–13,4 m/s).

| Seq | cam01 đỗ / chạy | cam03 đỗ / chạy | cam05 đỗ / chạy |
| --- | --- | --- | --- |
| 01 | 2,4 / 2,0 | **15,8 / 13,3** (19 / 21 từ frame 8) | 2,4 / 2,2 |
| 02 | 1,7 / 2,3 | 1,6 / 3,1 | 2,1 / 2,5 |
| 03 | 2,2 / 1,7 | 2,1 / 2,2 | **2,1 / 9,6** |
| 04 | 2,6 / 2,1 | 1,8 / 2,9 | 3,1 / 2,3 |

Cách đọc: seq01 cam03 có **cả xe đỗ lẫn xe chạy** lệch → calibration. Seq03 cam05 có **chỉ xe chạy** lệch → đồng bộ. Mười camera còn lại có cả hai nhóm ≤ 3,1 px.