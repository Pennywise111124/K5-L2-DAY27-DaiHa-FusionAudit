# Kết quả chạy phần Hiếu — dữ liệu thực hành

Số liệu dưới đây tính từ lượt chạy thực hành local. Sau khi đồng bộ origin/main tại e9d4a25, dùng các CSV đã xác nhận của nhóm; không ghi đè bằng bản local còn trống checked/correct.

| Seq | Số cờ | floating | points_drop |
| --- | ---: | ---: | ---: |
| 01 | 2 | 0 | 0 |
| 02 | 0 | 0 | 0 |
| 03 | 4 | 0 | 0 |
| 04 | 2 | 0 | 0 |

## Xe đỗ / xe chạy: px trung vị cả sequence

| Seq | Camera | Xe đỗ | Xe chạy |
| --- | --- | ---: | ---: |
| sequence_01 | cam01 | 2.4 | 2.0 |
| sequence_01 | cam03 | 15.8 | 13.3 |
| sequence_01 | cam05 | 2.4 | 2.2 |
| sequence_02 | cam01 | 1.7 | 2.3 |
| sequence_02 | cam03 | 1.6 | 3.1 |
| sequence_02 | cam05 | 2.1 | 2.5 |
| sequence_03 | cam01 | 2.2 | 1.7 |
| sequence_03 | cam03 | 2.1 | 2.2 |
| sequence_03 | cam05 | 2.1 | 9.6 |
| sequence_04 | cam01 | 2.6 | 2.1 |
| sequence_04 | cam03 | 1.8 | 2.9 |
| sequence_04 | cam05 | 3.1 | 2.3 |

## Phân bố dùng đối chiếu ngưỡng

- 41 track; 25 đỗ: 0.00–0.75 m/s; 16 chạy: 6.77–13.36 m/s.
- Camera đối chứng (loại seq01 cam03 và seq03 cam05): 200 frame-camera, góc tối đa 0.254°, p95 0.200°; hiệu chạy-trừ-đỗ tối đa 4.48 px, p95 2.33 px.
- size_cv: 38 track gần 0; các giá trị khác 0: [0.0208, 0.021, 0.1111].
- Yaw: 40 track không nhảy; lớn nhất 180°.
- Bước vận tốc lớn nhất 84.5 m/s; lớn nhất dưới 30 m/s: 14.1 m/s.
- Đáy box: -1.90–-1.71 m.
- Track có trung vị điểm > 0: ít nhất 336 điểm/frame; tỷ lệ điểm/trung vị thấp nhất 0.663.

## Trạng thái bàn giao

- Đã chạy checker và health cho cả bốn sequence bằng cùng thresholds.yaml; ngưỡng hiện dùng bản nhóm đã khóa tại lock-d27.
- Đã tạo gói task seq02 tại D:/d27-cvat/seq02.zip, ngoài repo.
- Đã nâng CVAT local từ 2.81.0 lên 2.85.0; check_setup.py với dữ liệu và CVAT trả về Sẵn sàng.
- Đã tạo task D27-DaiHa-seq02: http://localhost:8080/tasks/77/jobs/88. Đủ 20 frame, 10 track, mỗi track 20 cuboid; 60 bản ghi camera-frame có đủ ma trận intrinsic 3×3 và extrinsic 3×4. Chưa mở ảnh hoặc dùng lượt audit; không ghi nhật ký thay Huyền.
- Nhóm đã có tag lock-d27 và flags_holdout.csv (commit e71619d); 3 cờ đã xác nhận theo hồ sơ nhóm. Không chạy lại seq05 trong lượt này.
- Dùng py thay python vì lệnh python hiện trỏ tới shortcut Microsoft Store.
- Có AI hỗ trợ mã và tổng hợp số liệu; nhóm cần tuân thủ điều kiện coach cho phép trong RULES.md và tự đối chiếu CVAT.

## CVAT và sao lưu

- Sao lưu trước nâng cấp tại WSL: /home/hieuwewe123/cvat-backups/day27-20261214-150507, gồm db/data/keys/logs/Redis/ClickHouse và cấu hình compose.
- Giữ cấu hình Nuclio/PointPillars hiện có; các container đã chạy lại sau nâng cấp.
- Task 76 tạo trước nâng cấp chưa nạp ma trận calibration; giữ dưới tên D27-DaiHa-seq02-preupgrade để đối chiếu. Dùng task 77 để làm bài.
- Không lưu mật khẩu vào tệp. Đăng nhập qua lời nhắc getpass.
- Cần nhóm xem seq02 frame 0, track 4 và 7 trên cam03, gửi quan sát cho Huyền ghi audit_log.csv.
- RULES.md quy định AI chỉ dùng trên số liệu/mã nguồn, không đưa ảnh vào. Việc xác nhận bằng mắt cần thành viên nhóm thực hiện; không biến kết quả script thành correct=yes.

## Đồng bộ trước khi push phần Hiếu

- Đã đồng bộ 7 commit của nhóm đến e9d4a25, giữ nguyên code, thresholds và CSV đã xác nhận trên remote.
- Phần mã hai luật và CSV tương đương đã được nhóm đưa lên ở d12fe9f; commit riêng của Hiếu bổ sung báo cáo đúng MSSV, tổng hợp kết quả và nội dung slide.
- Theo flags và audit_log của nhóm: 8/8 cờ thực hành đúng, 3/3 cờ holdout đúng, tổng 11/11; nhật ký có 27/30 lượt. Đây là xác nhận được ghi trong hồ sơ nhóm, không phải AI xem ảnh.
- Seq05: calibration cam01 frame 12–19, 0,75 độ; đổi ID track 3/8 từ frame 15–19, bước nhảy 95/91 m/s. Hai luật mới không phát cờ trong flags_holdout.csv.
