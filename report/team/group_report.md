# Báo cáo nhóm · Day 27

<!-- [CHỜ] Bản nháp của P4. Cập nhật số lượt, precision và seq05 trước phút 135. -->

## 1. Thông tin nhóm

- Tên nhóm: DaiHa (lớp L2), repo `K5-L2-DAY27-DaiHa-FusionAudit`
- Nhánh thực hiện: B. Làm trọn nhánh A, cộng thêm bảng độ lệch xe đỗ / xe chạy theo camera và 2 luật mới `floating`, `points_drop`.
- Danh sách thành viên, MSSV và phân công vai: xem [TEAM.md](../../TEAM.md). P1 Đại chốt ngưỡng và giữ repo. P2 Hiếu chạy lệnh và viết 2 luật nhánh B. P3 Huyền ghi nhật ký, điều phối và trình bày. P4 Dũng phụ trách QC, quyết định và báo cáo nhóm.

## 2. Tóm tắt ngưỡng và kết quả kiểm định

- Bảng ngưỡng đã khóa tại tag `lock-d27`: xem `ket-qua/thresholds.yaml`. Mỗi ngưỡng đặt ở khoảng trống giữa phân bố sạch và giá trị bất thường của 40 track trên seq 01–04. Ví dụ `v_max_car_ms: 30`: track thật nhanh nhất 14,1 m/s, bước nhảy đổi ID 84 m/s.
- Bảng đúng/sai bộ kiểm tra và tách calibration vs đồng bộ: xem `ket-qua/check_report.md`. Seq 01–04 cho 8 cờ (2 / 0 / 4 / 2). Precision: [CHỜ] đúng/đã xem.
- Seq02 sạch: 0 cờ, độ lệch tối đa 0,25°. Đây là bằng chứng ngưỡng không quá chặt.
- Calibration vs đồng bộ: seq01 cam03 có xe đỗ và xe chạy cùng lệch (~19 / ~21 px) → calibration. Seq03 cam05 chỉ có xe chạy lệch (chạy − đỗ 9,7 px) → đồng bộ.
- Quỹ lượt mở ảnh đã dùng: [CHỜ] / 30 lượt (kế hoạch: 20 lượt cho seq 01–04, 10 lượt dự phòng cho seq05). Chi tiết trong `ket-qua/audit_log.csv`.

## 3. Kết quả sequence kiểm tra (sequence 05)

Tóm tắt cờ phát hiện trong `ket-qua/flags_holdout.csv` sau tag `lock-d27`:

[CHỜ] Số cờ theo luật, cờ nào đã xem và đúng/sai. Hai luật nhánh B có bắt được gì không. Nếu ngưỡng bỏ sót lỗi thì ghi thành bài học, không chạy lại.

## 4. Quyết định bàn giao và điều kiện

Tổng hợp quyết định theo đơn vị nhỏ nhất (chi tiết trong `ket-qua/qc6.csv` và `ket-qua/decision.md`):

- **Rework SNS:** seq01 cam03 frame 8–19 (calibration 1,10°). Seq03 cam05 frame 0–9 (đồng bộ, 9,7 px).
- **Rework LBL:** seq01 track 3 frame 10–19 (size drift +25%). Seq03 track 2 frame 6–9 (yaw lật 180°). Seq03 track 4 + 6 frame 12–19 (đổi ID, 84 m/s, không đổi lại). Seq04 track 5 cả sequence (l = 9,50 m). Seq04 track 90 frame 4–11 (box ma, 0 điểm; chấp nhận MDL).
- **Release:** toàn bộ seq02 và các camera còn lại của seq 01, 03, 04 (độ lệch ≤ 3,1 px).
- **Hold:** seq05, [CHỜ] cập nhật theo cờ holdout.
- Mọi Rework mở lại khi luật tương ứng chạy lại cho 0 cờ trên đúng đoạn frame đó.

## 5. Tổng hợp đóng góp và phần nâng cao (nếu có)

- Chi tiết đóng góp cá nhân và Exit ticket nằm trong từng tệp `report/team/<MSSV>_<HoTen>.md`.
- Nhánh B: luật `floating` và `points_drop` nằm trong `scripts/fusion_checks_l2.py`, cho 0 cờ trên 01–04 và không báo sai trên seq02. Bảng xe đỗ / xe chạy sinh bằng `scripts/parked_moving_table.py`.
- Xưởng tính năng CVAT: [CHỜ] chỉ làm nếu tới phút 105 mọi tệp T5 đã có bản nháp (người làm: Hiếu). Nếu không làm thì xoá dòng này.
