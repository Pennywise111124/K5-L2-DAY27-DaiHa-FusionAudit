# Báo cáo nhóm · Day 27

## 1. Thông tin nhóm

- Tên nhóm: DaiHa (lớp L2), repo `K5-L2-DAY27-DaiHa-FusionAudit`
- Nhánh thực hiện: B. Làm trọn nhánh A, cộng thêm bảng độ lệch xe đỗ / xe chạy theo camera và 2 luật mới `floating`, `points_drop`.
- Danh sách thành viên, MSSV và phân công vai: xem [TEAM.md](../../TEAM.md). P1 Đại chốt ngưỡng, giữ repo, khóa tag và chạy seq05. P2 Hiếu chạy lệnh và viết 2 luật nhánh B. P3 Huyền ghi nhật ký, điều phối và trình bày. P4 Dũng phụ trách QC, quyết định và báo cáo nhóm.

## 2. Tóm tắt ngưỡng và kết quả kiểm định

- Bảng ngưỡng đã khóa tại tag `lock-d27`: xem `ket-qua/thresholds.yaml`. Mỗi ngưỡng đặt ở khoảng trống giữa phân bố sạch và giá trị bất thường của 41 track trên seq 01–04 (40 track thật cộng box ma track 90). Ví dụ `v_max_car_ms: 30`: track thật nhanh nhất 14,1 m/s, bước nhảy đổi ID 84 m/s.
- Bảng đúng/sai bộ kiểm tra và tách calibration vs đồng bộ: xem `ket-qua/check_report.md`. Seq 01–04 cho 8 cờ (2 / 0 / 4 / 2), nhóm xem cả 8: precision **8/8**. Mẫu nhỏ nên con số này chỉ cho biết chưa gặp cờ sai.
- Seq02 sạch: 0 cờ, độ lệch tối đa 0,25°. Hai lượt kiểm tra trên seq02 (xe đỗ 2 px, xe chạy 6 px) đều khớp, nên ngưỡng không quá chặt.
- Calibration vs đồng bộ: seq01 cam03 từ frame 8 có xe đỗ track 2 lệch ~16 px và xe chạy track 7 lệch ~24 px, cùng chiều → calibration. Seq03 cam05 có xe đỗ track 5 lệch ~1 px, xe chạy track 7 lệch ~18 px, cùng xe 7 trên cam01 lệch ~2 px → đồng bộ.
- Quỹ lượt mở ảnh đã dùng: **27 / 30** lượt (seq01 5, seq02 2, seq03 9, seq04 4, seq05 7). Không track nào quá 3 lượt, không sequence nào quá 10 lượt. Chi tiết trong `ket-qua/audit_log.csv`.

## 3. Kết quả sequence kiểm tra (sequence 05)

Seq05 chạy đúng một lần với ngưỡng đã khóa, ở commit sau tag `lock-d27`. `ket-qua/flags_holdout.csv` có 3 cờ, nhóm xem cả 3 bằng 7 lượt: precision **3/3**.

| Luật | Đơn vị | Frame | Số đo | Kết luận |
| --- | --- | --- | --- | --- |
| calib_step | cam01 | 12–19 | 0,75°; frame 11 là 0,16°, frame 12 là 0,71°; xe đỗ track 2 lệch 19 px, xe chạy track 7 lệch 11 px, cùng chiều | Calibration cam01 (SNS) |
| implied_speed | track 3 | 14→15 | 95 m/s | Đổi ID 3 ↔ 8 (LBL), lỗi kéo dài frame 15–19 |
| implied_speed | track 8 | 14→15 | 91 m/s | Như trên: ID 8 dừng tại chỗ xe đỗ x ≈ 18,9 m |

- Hai luật nhánh B (`floating`, `points_drop`) cho 0 cờ trên seq05. Đáy box seq05 nằm trong −1,87 đến −1,69 m và mọi track có ít nhất 332 điểm LiDAR/frame, nên 0 cờ là đúng với dữ liệu.
- Bài học: `implied_speed` chỉ báo bước nhảy (14→15) chứ không báo cả đoạn lỗi. Đơn vị cần Rework là track 3 và 8 trên frame 15–19, nhóm phải mở frame sau bước nhảy mới chốt được khoảng này.
- Giới hạn: không có nhãn chuẩn nên không biết seq05 còn lỗi nào dưới ngưỡng. Độ lệch, kích thước và số điểm của các track còn lại nằm trong khoảng của seq 01–04 sạch.

## 4. Quyết định bàn giao và điều kiện

Tổng hợp quyết định theo đơn vị nhỏ nhất (chi tiết trong `ket-qua/qc6.csv` và `ket-qua/decision.md`):

- **Rework SNS:** seq01 cam03 frame 8–19 (calibration 1,10°). Seq03 cam05 frame 0–9 (đồng bộ, chạy − đỗ 9,7 px). Seq05 cam01 frame 12–19 (calibration 0,75°).
- **Rework LBL:** seq01 track 3 frame 10–19 (size drift +25%). Seq03 track 2 frame 6–9 (yaw lật 180°). Seq03 track 4 + 6 frame 12–19 (đổi ID, 84 m/s). Seq04 track 5 cả sequence (l = 9,50 m, điểm chỉ trải 4,77 m). Seq04 track 90 frame 4–11 (box ma, 0 điểm; chấp nhận MDL). Seq05 track 3 + 8 frame 15–19 (đổi ID, 95 / 91 m/s).
- **Release:** toàn bộ seq02; về hình học (calibration, đồng bộ) là các camera còn lại của seq 01, 03, 04, 05, độ lệch ≤ 3,1 px.
- Mọi Rework mở lại khi luật tương ứng chạy lại cho 0 cờ trên đúng đoạn frame đó.

## 5. Tổng hợp đóng góp và phần nâng cao (nếu có)

- Chi tiết đóng góp cá nhân và Exit ticket nằm trong từng tệp `report/team/<MSSV>_<HoTen>.md`.
- Nhánh B: luật `floating` và `points_drop` nằm trong `scripts/fusion_checks_l2.py`, cho 0 cờ trên 01–05 và không báo sai trên seq02. Bảng xe đỗ / xe chạy sinh bằng `scripts/parked_moving_table.py`.
- Nhóm không làm phần điểm cộng Xưởng tính năng CVAT.
