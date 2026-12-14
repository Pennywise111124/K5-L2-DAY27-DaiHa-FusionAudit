# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): DaiHa
- Lớp / Level: L2
- Nhánh thực hiện: B
- Repo nhóm: `K5-L2-DAY27-DaiHa-FusionAudit`

## Thành viên

Điền đầy đủ thành viên (4–5 người). Dùng cột `Bí danh` (`P1` … `P5`) khi ghi cột `reviewer` trong `ket-qua/audit_log.csv`.

| STT | Họ tên | MSSV | Email | Bí danh | Vai trò |
| --: | ------ | ---- | ----- | ------- | ------- |
|   1 | Nguyễn Văn Đại | 2A202604070 | vdai20204@gmail.com | P1      | Trưởng guideline (chốt ngưỡng `thresholds.yaml`, ghi lý do từ phân bố) |
|   2 | Triệu Hoàng Hiếu | 2A202603294 | hieuwewe123@gmail.com | P2      | Người chạy lệnh (`labkit`, `fusion_checks_l2.py`, giữ tên tệp) |
|   3 | Đỗ Thị Huyền | 2A202604048 | hdo110194@gmail.com | P3      | Trưởng nhật ký (`audit_log.csv`, giữ quỹ 30 lượt; kiêm Điều phối nếu nhóm 4) |
|   4 | Hà Huy Dũng | 2A202603271 | hahuyd25@gmail.com | P4      | Trưởng QC (`qc6.csv`, kiểm mỗi nhận định có một con số) |

Chia sequence 01–04 cho các máy: một sequence chỉ nằm trên một máy CVAT; ai mở ảnh của sequence nào thì sang máy đó. Trưởng nhật ký là người duy nhất ghi `audit_log.csv` để quỹ 30 lượt không bị đếm trùng.

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

- Xe đỗ track 4 (L 4,35 · W 1,80 · H 1,46 m): ở Top/Side/Front, điểm LiDAR nằm trên bề mặt cuboid, chỉ lệch ra ngoài vài cm ở mép; trên ảnh cam01/cam03/cam05, viền chiếu ôm khít khối xe. Ba nhân chứng khớp.
- Xe chạy track 7 (L 4,78 · W 1,88 · H 1,47 m): điểm LiDAR nằm trên bề mặt cuboid; viền chiếu ôm khít khối xe trên cả 3 camera. Ba nhân chứng khớp.
- Nhân chứng đang bất đồng (nếu có): ở frame 0 chưa thấy bất đồng. Bảng số liệu (T2) sẽ cho biết camera nào bắt đầu lệch theo thời gian; nhóm chỉ mở ảnh ở chỗ số liệu chỉ tới.

## Cá nhân

Mỗi thành viên tạo một báo cáo riêng trong `report/team/` theo dạng:

```text
report/team/MSSV_HoTen.md
```

Ví dụ: `report/team/2A20260001_NguyenVanAn.md`.
