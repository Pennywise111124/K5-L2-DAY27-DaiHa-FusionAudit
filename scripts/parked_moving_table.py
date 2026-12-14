"""Nhánh B · bảng độ lệch trung vị xe đỗ / xe chạy theo camera (Trưởng QC, nhóm DaiHa).

Dùng đúng residual của fusion_checks_l2.py (khoảng cách px giữa tâm cuboid chiếu lên ảnh và
detection 2D gần nhất), tách xe đỗ / xe chạy bằng moving_speed_ms trong thresholds của nhóm.
Không tốn lượt mở ảnh.

  python scripts/parked_moving_table.py --pack data --seqs 01 02 03 04 --thresholds ket-qua/thresholds.yaml
  python scripts/parked_moving_table.py --pack data --seqs 01 03 --thresholds ket-qua/thresholds.yaml --per-frame

Bảng 1: trung vị cả sequence, "đỗ / chạy" (px) theo camera.
Bảng 2 (--per-frame): từng frame của một seq × cam, kèm hiệu chạy − đỗ, để chốt frame bắt đầu/kết thúc.
Gợi ý đọc: đỗ và chạy cùng lệch -> calibration; chỉ xe chạy lệch -> đồng bộ.
"""
import argparse
from pathlib import Path
import sys

import numpy as np
import yaml

from fusion_checks_l2 import DEFAULTS, load_context


def med(values):
    return float(np.median(values)) if values else None


def fmt(value):
    return "—" if value is None else f"{value:.1f}".replace(".", ",")


def summarize(residuals, cams):
    """{cam: (parked_median, moving_median)} over the whole sequence."""
    out = {}
    for cam in cams:
        rows = [r for r in residuals if r["cam"] == cam]
        out[cam] = (med([r["px"] for r in rows if not r["moving"]]), med([r["px"] for r in rows if r["moving"]]))
    return out


def per_frame(residuals, cam):
    """[(frame, parked_median, moving_median, gap)] for one camera."""
    out = []
    for frame in sorted({r["frame"] for r in residuals if r["cam"] == cam}):
        rows = [r for r in residuals if r["cam"] == cam and r["frame"] == frame]
        parked = med([r["px"] for r in rows if not r["moving"]])
        moving = med([r["px"] for r in rows if r["moving"]])
        gap = moving - parked if parked is not None and moving is not None else None
        out.append((frame, parked, moving, gap))
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")  # Windows console mặc định cp1252, không in được tiếng Việt
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--pack", type=Path, default=Path("data"))
    parser.add_argument("--seqs", nargs="+", default=["01", "02", "03", "04"])
    parser.add_argument("--thresholds", type=Path, default=Path("ket-qua/thresholds.yaml"))
    parser.add_argument("--per-frame", action="store_true", help="in thêm bảng từng frame cho mọi camera")
    parser.add_argument("--out", type=Path, help="ghi markdown ra tệp (mặc định in ra màn hình)")
    args = parser.parse_args()

    th = {**DEFAULTS, **(yaml.safe_load(args.thresholds.read_text(encoding="utf-8")) or {})}
    ctxs = [load_context(args.pack / f"sequence_{s}", th) for s in args.seqs]
    cams = sorted(ctxs[0]["calib"]["intrinsic"])

    lines = [f"Tách xe đỗ / xe chạy bằng moving_speed_ms = {th['moving_speed_ms']} m/s. Đơn vị: px, trung vị cả sequence.", "",
             "| Seq | " + " | ".join(f"{c} đỗ / chạy" for c in cams) + " |",
             "| --- | " + " | ".join("---" for _ in cams) + " |"]
    for ctx in ctxs:
        table = summarize(ctx["residuals"], cams)
        lines.append(f"| {ctx['seq'][-2:]} | " + " | ".join(f"{fmt(p)} / {fmt(m)}" for p, m in table.values()) + " |")

    speeds = sorted(v for ctx in ctxs for v in ctx["speeds"].values())
    parked = [v for v in speeds if v <= th["moving_speed_ms"]]
    moving = [v for v in speeds if v > th["moving_speed_ms"]]
    lines += ["", f"Track đỗ: {len(parked)} track, tốc độ {fmt(min(parked, default=None))}–{fmt(max(parked, default=None))} m/s. "
              f"Track chạy: {len(moving)} track, {fmt(min(moving, default=None))}–{fmt(max(moving, default=None))} m/s."]

    if args.per_frame:
        for ctx in ctxs:
            for cam in cams:
                lines += ["", f"### {ctx['seq']} · {cam} theo frame", "",
                          "| Frame | Đỗ (px) | Chạy (px) | Chạy − đỗ (px) |", "| --: | --: | --: | --: |"]
                lines += [f"| {f} | {fmt(p)} | {fmt(m)} | {fmt(g)} |" for f, p, m, g in per_frame(ctx["residuals"], cam)]

    text = "\n".join(lines) + "\n"
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text, encoding="utf-8")
        print(f"-> {args.out}")
    else:
        print(text)


if __name__ == "__main__":
    main()
