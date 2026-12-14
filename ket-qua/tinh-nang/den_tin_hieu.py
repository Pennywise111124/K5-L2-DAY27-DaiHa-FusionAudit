"""Đèn tín hiệu camera + Bác sĩ xe đỗ / xe chạy (Xưởng tính năng CVAT, nhóm DaiHa).

Với mỗi sequence, dựng lưới frame × camera. Mỗi ô tô màu theo độ lệch hình chiếu
(cùng residual với fusion_checks_l2.py: khoảng cách px giữa tâm cuboid chiếu lên ảnh
và box 2D gần nhất), tách riêng xe đỗ và xe chạy bằng moving_speed_ms của nhóm.

  Đỏ   : xe đỗ lệch > calib_deg (nghi calibration) hoặc xe chạy − xe đỗ > moving_px (nghi đồng bộ)
  Vàng : vượt một nửa ngưỡng trên (cần để mắt)
  Xanh : trong ngưỡng

Sau đó "bác sĩ" đọc các đoạn đỏ liền nhau ≥ calib_min_frames của từng camera và chẩn đoán:
  - calibration : xe đỗ cũng lệch → bậc thang từ frame k
  - đồng bộ     : xe đỗ khớp, chỉ xe chạy lệch → frame a–b
kèm một gợi ý mở ảnh duy nhất (frame, xe đỗ, xe chạy) để người duyệt xác nhận.

Không đọc ảnh, không tốn lượt mở ảnh.

  python ket-qua/tinh-nang/den_tin_hieu.py --pack data --seqs 01 02 03 04 --thresholds ket-qua/thresholds.yaml --out ket-qua/tinh-nang/den_tin_hieu.html
"""
import argparse
import html
import math
from pathlib import Path
import sys

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from fusion_checks_l2 import DEFAULTS, load_context, runs  # noqa: E402

COLORS = {"red": "#d92d20", "yellow": "#f5b83d", "green": "#3fa66b", "none": "#e4e7ec"}


def px_to_deg(px, focal):
    return math.degrees(math.atan(px / focal))


def grid(ctx):
    """cells[cam][frame] = dict(parked, moving, gap, level, why)."""
    th = ctx["th"]
    cells = {}
    for cam, intrinsic in ctx["calib"]["intrinsic"].items():
        focal = intrinsic[0][0]
        cells[cam] = {}
        for frame in ctx["labels"]:
            idx = frame["frame"]
            rows = [r for r in ctx["residuals"] if r["cam"] == cam and r["frame"] == idx]
            parked = [r["px"] for r in rows if not r["moving"]]
            moving = [r["px"] for r in rows if r["moving"]]
            p = float(np.median(parked)) if parked else None
            m = float(np.median(moving)) if moving else None
            gap = (m - p) if p is not None and m is not None else None
            calib_score = px_to_deg(p, focal) / th["calib_deg"] if p is not None else 0.0
            sync_score = gap / th["moving_px"] if gap is not None else 0.0
            score = max(calib_score, sync_score)
            level = "none" if not rows else "red" if score > 1 else "yellow" if score > 0.5 else "green"
            why = "calib" if calib_score >= sync_score else "sync"
            cells[cam][idx] = {"parked": p, "moving": m, "gap": gap, "level": level, "why": why}
    return cells


def pick_tracks(ctx, cam, frame):
    """Xe đỗ và xe chạy có độ lệch gần trung vị nhóm của nó, để gợi ý một lượt mở ảnh."""
    rows = [r for r in ctx["residuals"] if r["cam"] == cam and r["frame"] == frame]
    out = {}
    for name, moving in (("parked", False), ("moving", True)):
        group = sorted((r for r in rows if r["moving"] == moving), key=lambda r: r["px"])
        if group:
            out[name] = group[len(group) // 2]
    return out


def diagnose(ctx, cells):
    th, notes = ctx["th"], []
    for cam, frames in cells.items():
        red = [f for f, c in frames.items() if c["level"] == "red"]
        for start, end in runs(red, th["calib_min_frames"]):
            seg = [frames[f] for f in range(start, end + 1)]
            calib = sum(c["why"] == "calib" for c in seg) >= len(seg) / 2
            p = np.median([c["parked"] for c in seg if c["parked"] is not None])
            m = np.median([c["moving"] for c in seg if c["moving"] is not None])
            focal = ctx["calib"]["intrinsic"][cam][0][0]
            ref = pick_tracks(ctx, cam, start)
            tip = ", ".join(f"{'xe đỗ' if k == 'parked' else 'xe chạy'} track {v['track_id']} ({v['px']:.0f} px)"
                            for k, v in ref.items())
            if calib:
                kind = f"calibration từ frame {start} (bậc thang tới frame {end}), ~{px_to_deg(p, focal):.2f}°"
                code = "SNS"
            else:
                kind = f"đồng bộ thời gian, frame {start}–{end}"
                code = "SNS/PRC"
            notes.append({"cam": cam, "start": start, "end": end, "kind": kind, "code": code,
                          "parked": p, "moving": m, "tip": f"mở frame {start}: {tip}"})
    return notes


def render(results, th):
    parts = [
        "<!DOCTYPE html><html lang='vi'><head><meta charset='utf-8'><title>Đèn tín hiệu camera · DaiHa</title>",
        "<style>body{font-family:system-ui,sans-serif;margin:24px;color:#1d2433}"
        "table{border-collapse:collapse;margin:6px 0 4px}td,th{font-size:12px;padding:0}"
        "th{padding:2px 6px;text-align:right;font-weight:600}td div{width:30px;height:22px;margin:1px;border-radius:3px}"
        ".hd th{text-align:center;color:#667085;font-weight:400}.note{margin:4px 0 18px;font-size:14px}"
        ".ok{color:#3fa66b}.bad{color:#d92d20;font-weight:600}h2{margin:22px 0 2px}"
        "td{position:relative;cursor:pointer}td div:hover{outline:2px solid #1d2433}"
        "td[data-tip]:hover::after{content:attr(data-tip);position:absolute;left:50%;bottom:28px;transform:translateX(-50%);"
        "background:#1d2433;color:#fff;padding:5px 8px;border-radius:4px;white-space:nowrap;font-size:12px;z-index:9}"
        ".info{position:sticky;top:0;background:#fff;border:1px solid #d0d5dd;border-radius:6px;padding:8px 12px;"
        "font-size:14px;margin:8px 0;z-index:10}</style></head><body>",
        "<h1>Đèn tín hiệu camera + Bác sĩ xe đỗ / xe chạy</h1>",
        f"<p>Đỏ: xe đỗ lệch &gt; {th['calib_deg']}° (calibration) hoặc xe chạy − xe đỗ &gt; {th['moving_px']} px (đồng bộ). "
        "Vàng: vượt nửa ngưỡng. Xanh: trong ngưỡng. Rê chuột vào ô để xem số px, bấm vào ô để ghim số lên khung bên dưới. "
        "Không có ảnh dữ liệu trong trang này.</p>",
        "<div class='info' id='info'>Bấm vào một ô để xem số px của xe đỗ, xe chạy và chạy − đỗ.</div>",
    ]
    for seq, (cells, notes) in results.items():
        frames = sorted(next(iter(cells.values())))
        parts.append(f"<h2>{html.escape(seq)}</h2><table><tr class='hd'><th></th>"
                     + "".join(f"<th>{f}</th>" for f in frames) + "</tr>")
        for cam, row in cells.items():
            parts.append(f"<tr><th>{cam}</th>")
            for f in frames:
                c = row[f]
                fmt = lambda v: "—" if v is None else f"{v:.1f}"
                tip = f"{cam} frame {f}: đỗ {fmt(c['parked'])} px, chạy {fmt(c['moving'])} px, chạy−đỗ {fmt(c['gap'])} px"
                tip = f"{seq} · {tip}"
                parts.append(f"<td data-tip='{html.escape(tip)}' onclick=\"document.getElementById('info').textContent=this.dataset.tip\">"
                             f"<div style='background:{COLORS[c['level']]}'></div></td>")
            parts.append("</tr>")
        parts.append("</table>")
        if not notes:
            parts.append("<p class='note ok'>Không camera nào đỏ ≥ "
                         f"{th['calib_min_frames']} frame liền: không cần mở ảnh cho calibration / đồng bộ.</p>")
        for n in notes:
            parts.append(f"<p class='note'><span class='bad'>{n['cam']}: {html.escape(n['kind'])} → {n['code']}</span><br>"
                         f"Trung vị đoạn đỏ: xe đỗ {n['parked']:.1f} px, xe chạy {n['moving']:.1f} px. "
                         f"Gợi ý một lượt: {html.escape(n['tip'])}.</p>")
    parts.append("</body></html>")
    return "\n".join(parts)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--pack", type=Path, default=ROOT / "data")
    parser.add_argument("--seqs", nargs="+", default=["01", "02", "03", "04"])
    parser.add_argument("--thresholds", type=Path, default=ROOT / "ket-qua/thresholds.yaml")
    parser.add_argument("--out", type=Path, default=ROOT / "ket-qua/tinh-nang/den_tin_hieu.html")
    args = parser.parse_args()
    th = {**DEFAULTS, **(yaml.safe_load(args.thresholds.read_text(encoding="utf-8")) or {})}
    results = {}
    for seq in args.seqs:
        ctx = load_context(args.pack / f"sequence_{seq}", th)
        cells = grid(ctx)
        notes = diagnose(ctx, cells)
        results[ctx["seq"]] = (cells, notes)
        red = sum(c["level"] == "red" for row in cells.values() for c in row.values())
        total = sum(len(row) for row in cells.values())
        print(f"{ctx['seq']}: {red}/{total} ô đỏ" + ("" if notes else " · không chẩn đoán"))
        for n in notes:
            print(f"  {n['cam']}: {n['kind']} → {n['code']} · {n['tip']}")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(render(results, th), encoding="utf-8")
    print(f"-> {args.out}")


if __name__ == "__main__":
    main()
