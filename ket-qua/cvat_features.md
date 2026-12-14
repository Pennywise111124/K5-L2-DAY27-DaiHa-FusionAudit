# Xưởng tính năng CVAT · Nhóm DaiHa

Hướng dẫn đầy đủ: [ngay-27/nang-cao-cvat.md](../ngay-27/nang-cao-cvat.md). Chỉ ghi số tổng hợp, không có ảnh, ảnh chụp màn hình hay nhãn gốc.

## Nhật ký chỗ đau khi dùng CVAT

| # | Đang làm gì | Tốn bao nhiêu (click / giây / frame phải lướt) | Mong CVAT làm gì | Bản trả phí có chưa? |
| --- | --- | --- | --- | --- |
| 1 | Tìm camera và frame bắt đầu lệch hình chiếu (calibration / đồng bộ) | Không có số liệu thì phải lướt 20 frame × 3 camera = 60 khung mỗi sequence, 240 khung cho seq 01–04 | Một lưới frame × camera tô màu theo độ lệch, bấm vào ô là nhảy tới đúng frame và camera | không rõ (*Automatic verification and QA* không nói tới camera–LiDAR) |
| 2 | Biết khung chiếu trên ảnh là của track nào | Hình chiếu không ghi `track_id`; phải bấm từng cuboid (10 cuboid/frame) hoặc lướt danh sách Objects | Ghi `track_id` cạnh khung chiếu trên ảnh camera | không |
| 3 | Chọn xe đỗ để so với xe chạy trên cam03 (seq01) | Track 4 bị xe khác che gần hết; phải đổi kế hoạch ở 2 lượt (seq01 lượt 1–2, seq03 lượt 8) | Cho biết track nào bị che trên camera nào trước khi mở ảnh | không |
| 4 | Xác nhận yaw lật (seq03 track 2, frame 6–9) | Khung chiếu chỉ đổi 5–6 px; phải bật *Cuboid orientation* và xoay cảnh 3D mới thấy | Cảnh báo khi yaw nhảy gần 180° mà xe đứng yên | không |
| 5 | Xác nhận đổi ID (seq03 track 4/6, seq05 track 3/8) | Cả hai khung vẫn ôm khít xe (1–3 px); chỉ thấy lỗi khi so tọa độ x giữa hai frame | Cảnh báo khi tâm track nhảy nhanh hơn mức xe thật làm được | không |

## Thẻ 1 · Đèn tín hiệu camera + Bác sĩ xe đỗ / xe chạy (đã làm thật)

| Mục | Nội dung |
| --- | --- |
| Nguồn | Chỗ đau số 1 và lỗi nhãn đã xác nhận |
| Lỗi thật hoặc chỗ đau hôm nay | seq01 · cam03 · frame 8–19 · xe đỗ 19 px, xe chạy 21 px (1,10°); seq03 · cam05 · frame 0–9 · xe đỗ 2 px, xe chạy 13 px (chạy − đỗ 9,7 px) |
| Họ lỗi | calibration / đồng bộ |
| Người gán nhãn đang khổ ở đâu | Lệch 10–20 px trên ảnh 1920 px rất khó thấy bằng mắt nếu không biết trước nhìn vào camera nào, frame nào. |
| Hành vi mong muốn trong CVAT | Khi mở một task point cloud có calibration, CVAT hiện lưới frame × camera tô màu theo độ lệch, tự chẩn đoán "calibration từ frame k" hay "đồng bộ frame a–b", để người duyệt chỉ mở đúng một frame với một xe đỗ và một xe chạy. |
| CVAT hiện có | Từ v2.84.0 chiếu được cuboid lên ảnh ngữ cảnh khi task có file calibration. |
| Còn thiếu | Không có số đo độ lệch hay cảnh báo nào; người duyệt tự nhìn. Các đề xuất liên quan: gán nhãn đa camera theo calibration ([cvat#11396](https://github.com/cvat-ai/cvat/issues/11396)), nhiều khung nhìn tham chiếu ([cvat#5227](https://github.com/cvat-ai/cvat/issues/5227)). |
| Tier | ⭐ + ⭐⭐ (ghép "Đèn tín hiệu camera" với "Bác sĩ xe đỗ / xe chạy") |

## Thẻ 2 · Cảnh báo nhảy ID theo vận tốc

| Mục | Nội dung |
| --- | --- |
| Nguồn | Chỗ đau số 5 và lỗi nhãn đã xác nhận |
| Lỗi thật hoặc chỗ đau hôm nay | seq03 · track 4 và 6 · frame 11→12 · 84 m/s, đổi ID kéo dài frame 12–19; seq05 · track 3 và 8 · frame 14→15 · 95 / 91 m/s, kéo dài frame 15–19 |
| Họ lỗi | ID swap / vật lý |
| Người gán nhãn đang khổ ở đâu | Khung chiếu vẫn ôm khít xe (1–3 px), nên nhìn ảnh không thấy gì sai; lỗi chỉ lộ ra khi so vị trí giữa hai frame. |
| Hành vi mong muốn trong CVAT | Khi tâm một track di chuyển nhanh hơn ngưỡng (ví dụ 30 m/s giữa hai frame), CVAT tô đỏ track đó trên thanh thời gian và gợi ý hai track bị tráo, để người gán nhãn đổi lại ID một lần cho cả đoạn. |
| CVAT hiện có | Track cuboid có nội suy giữa keyframe và danh sách Objects theo frame. |
| Còn thiếu | Không có kiểm tra theo quy luật vật lý (gia tốc, vận tốc, va chạm) ở bản nào theo [trang so sánh phiên bản](https://www.cvat.ai/pricing/on-prem). |
| Tier | ⭐⭐ (gần "Kiểm tra vật lý", luật 2) |

## Thẻ 3 · Chống lật hướng

| Mục | Nội dung |
| --- | --- |
| Nguồn | Chỗ đau số 4 và lỗi nhãn đã xác nhận |
| Lỗi thật hoặc chỗ đau hôm nay | seq03 · track 2 · frame 6–9 · yaw −180° → 0° → −180° khi xe đứng yên (0,48 m/s); khung chiếu chỉ đổi 5–6 px |
| Họ lỗi | yaw lật |
| Người gán nhãn đang khổ ở đâu | Hộp 3D đối xứng nên lật 180° gần như không đổi hình chiếu trên ảnh; phải xoay cảnh 3D xem mũi tên hướng. |
| Hành vi mong muốn trong CVAT | Khi yaw của một track nhảy > 120° giữa hai frame mà track gần như đứng yên, CVAT cảnh báo và đề xuất giá trị yaw ± 180° để sửa bằng một click. |
| CVAT hiện có | Tùy chọn *Cuboid orientation* hiện mũi tên hướng trong cảnh 3D. |
| Còn thiếu | Không cảnh báo tự động; không có thao tác "lật lại" cho cả đoạn frame. Liên quan: gán nhãn 2D và 3D cùng lúc ([cvat#6417](https://github.com/cvat-ai/cvat/issues/6417)). |
| Tier | ⭐ |

---

## Tính năng đã làm thật: thẻ số 1

**Chạy lại (1 dòng, từ gốc repo, dữ liệu đã giải nén vào `data/`):**

```bash
python ket-qua/tinh-nang/den_tin_hieu.py --pack data --seqs 01 02 03 04 --thresholds ket-qua/thresholds.yaml --out ket-qua/tinh-nang/den_tin_hieu.html
```

**Đầu ra:**

- Terminal in số ô đỏ của từng sequence và lời chẩn đoán kèm một gợi ý mở ảnh.
- `ket-qua/tinh-nang/den_tin_hieu.html`: mở bằng trình duyệt. Mỗi sequence là một lưới 3 camera × 20 frame; rê chuột vào ô để xem số px xe đỗ, xe chạy, chạy − đỗ. Trang chỉ có ô màu và số, không có ảnh dữ liệu.
- Kết quả trên seq 01–04: seq01 cam03 đỏ frame 8–19 → "calibration từ frame 8, ~1,08°"; seq03 cam05 đỏ frame 0–9 → "đồng bộ thời gian, frame 0–9". Seq02 và seq04 không có ô đỏ.

**Số đo trước / sau:**

"Trước" là cách nhóm đã làm hôm nay: chạy `fusion_checks_l2.py`, đọc `flags_0N.csv` rồi mở ảnh để tự phân biệt calibration và đồng bộ. "Sau" là dùng lưới màu và lời chẩn đoán của tính năng.

| Sequence | Trước (cách cũ của nhóm) | Sau (có tính năng) | Ghi chú |
| --- | --- | --- | --- |
| 01 | 3 lượt mở ảnh (lượt 1–3) để chốt frame bắt đầu và loại đồng bộ | 2 lượt (frame 8: một xe đỗ, một xe chạy); frame bắt đầu đọc từ lưới | Chẩn đoán "calibration" khớp kết luận của nhóm |
| 02 | 2 lượt kiểm tra sequence sạch (lượt 6–7) | 0 lượt cho calibration / đồng bộ: 0/60 ô đỏ | 3 ô vàng, không ô nào đỏ |
| 03 | 4 lượt (lượt 8–11), gồm 1 lượt ở frame 15 để xem lỗi còn không | 2 lượt (frame 0: một xe đỗ, một xe chạy); đoạn 0–9 và phần đuôi vàng 10–13 đọc từ lưới | Chẩn đoán "đồng bộ" khớp kết luận của nhóm |
| 04 | 0 lượt cho calibration / đồng bộ | 0 lượt: 0/60 ô đỏ | 9 ô vàng, không ô nào đỏ |
| **Tổng 01–04** | **9 lượt** | **4 lượt** | Giảm 5/9 lượt cho phần calibration / đồng bộ |

- Độ đúng của chẩn đoán: **2/2** camera lỗi trên seq 01–04 được chẩn đoán đúng họ lỗi và đúng frame bắt đầu so với `check_report.md`. Không ô đỏ nào trên 10 camera sạch (0/200 ô).
- Kiểm tra thêm trên seq05, chạy **sau** tag `lock-d27` và không đụng tới `flags_holdout.csv`: cam01 đỏ frame 12–19 → "calibration từ frame 12, ~0,77°", khớp cờ `calib_step` đã xác nhận (**1/1**). Cam03 và cam05 không có ô đỏ.

**Giới hạn đã biết:**

- Chỉ bắt lỗi theo camera (calibration, đồng bộ). Lỗi nhãn theo track như size drift, yaw lật, đổi ID, box ma không hiện trên lưới (thẻ 2 và 3 là phần còn thiếu).
- Dựa vào box 2D trong `detections_2d.json`; detector thật nhiễu hơn bản mô phỏng (~1 px) nên ngưỡng vàng/đỏ cần đặt lại.
- Gợi ý xe đỗ / xe chạy lấy track có độ lệch gần trung vị, chưa biết track đó có bị che trên camera hay không (seq01 gợi ý track 6 và 10; nhóm đã dùng track 2 và 7 vì track 4 bị che).
- Ô ở mép ảnh có thể vàng do CVAT bỏ qua méo ống kính; seq04 có 9 ô vàng dù không có lỗi.

**Dùng AI?** Có: Claude, theo cho phép của LC, chỉ trên mã nguồn và số liệu. Nhóm kiểm kết quả bằng cách đối chiếu lời chẩn đoán với các lượt mở ảnh đã ghi trong `audit_log.csv` và kết luận trong `check_report.md`.

**Tốn lượt mở ảnh?** Không. Tính năng chỉ đọc số liệu; 27 lượt trong `audit_log.csv` là của phần chính.

## Demo 2 phút

| Giây | Nội dung |
| --- | --- |
| 0–20 | Lỗi thật: "seq01 cam03 từ frame 8, xe đỗ 19 px, xe chạy 21 px; seq03 cam05 frame 0–9, xe đỗ 2 px, xe chạy 13 px" |
| 20–80 | Chạy lệnh ở trên, mở `den_tin_hieu.html`: chỉ vào hàng đỏ cam03 và cam05, rê chuột vào ô frame 8 để hiện số px |
| 80–105 | Trước 9 lượt, sau 4 lượt; chẩn đoán đúng 2/2 trên seq 01–04 và 1/1 trên seq05 |
| 105–120 | Còn thiếu: lỗi theo track (thẻ 2, 3), chưa biết track bị che; CVAT nên hiện lưới này ngay trong task 3D |
