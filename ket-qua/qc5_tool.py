"""Công cụ QC 5 của nhóm: bốc mẫu cuboid có hạn ngạch và tính quyết định lô.

Hai lệnh:

  sample  Bốc mẫu từ bộ v1 đã khóa (r2_L<n>_K2.csv), ghi qc5.csv (cột hộp điền sẵn, cột lỗi để trống)
          và kế hoạch quét frame vào qc5-frames.csv (trang_thai = chua_quet).
  tong    Đọc hai CSV đã điền, đối chiếu với bộ v1, in các tổng để nhập vào docs/qc5.html,
          tính quyết định theo đúng luật của Phiếu QC 5 và (tùy chọn) ghi bản nháp decision.md.

Quy ước điền khi kiểm:
  qc5.csv        ma_loi trống = hộp đạt. Có lỗi thì ghi mã lỗi cao nhất đã xác minh, muc = nang/chinh/nhe,
                 rule_id và ghi_chu là bằng chứng. Hộp còn mơ hồ vì đề xuất chờ duyệt: ambiguous_pending = yes.
  qc5-frames.csv Mỗi frame đã quét mà không thấy gì: một dòng trang_thai = khong_phat_hien.
                 Mỗi phát hiện: một dòng, finding_id F01…, trang_thai = xac_minh hoặc cho_phan_xu,
                 ma_loi = E5, dist_m, muc (nang nếu ≤ 30 m, chinh nếu > 30 đến 50 m), bang_chung.

Ví dụ:
  python ket-qua/qc5_tool.py sample --seed 2024 --trap s01f20,s01f23
  python ket-qua/qc5_tool.py tong --trap s01f20,s01f23 --da-doi-chieu --out ket-qua/decision.md
"""

import argparse
from collections import Counter, defaultdict
import csv
import math
from pathlib import Path
import random
import sys

ROOT = Path(__file__).resolve().parent
QC5_FIELDS = "qc_id,lat,frame,box_id,class,dist_m,dung_sai,ma_loi,muc,rule_id,ambiguous_pending,ghi_chu".split(",")
FRAME_FIELDS = ("lat,frame,finding_id,trang_thai,class,dist_m,ma_loi,muc,rule_id,bang_chung,"
                "nguoi_kiem,nguoi_phan_xu,ghi_chu").split(",")
SEVERITY = {"nang": 3, "chinh": 2, "nhe": 1}
FRAME_STATES = {"chua_quet", "khong_phat_hien", "xac_minh", "cho_phan_xu"}
RANGE_M, NEAR_M = 50.0, 30.0
MIN_TOTAL, MIN_PART, MIN_TRAP = 60, 10, 6


def read_csv(path):
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def load_schedule(path):
    rows = read_csv(path)
    return {row["lat"]: row["frames"].split() for row in rows}


def load_lot(snapshots, schedule, stage):
    """Every box of the locked v1 set within 50 m, keyed by (lat, frame, id)."""
    lot = {}
    for lat, frames in schedule.items():
        path = snapshots / f"r2_{lat}_{stage}.csv"
        for row in read_csv(path):
            if row["frame"] not in frames:
                raise SystemExit(f"{path.name}: frame {row['frame']} không thuộc {lat}")
            dist = math.hypot(float(row["x"]), float(row["y"]))
            if dist <= RANGE_M:
                lot[(lat, row["frame"], row["id"])] = {
                    "lat": lat, "frame": row["frame"], "box_id": row["id"],
                    "class": row["class"], "dist_m": round(dist, 1)}
    return lot


def parse_traps(text):
    return {f.strip() for f in (text or "").replace(" ", ",").split(",") if f.strip()}


def cmd_sample(args):
    schedule = load_schedule(args.schedule)
    lot = load_lot(args.snapshots, schedule, args.stage)
    traps = parse_traps(args.trap)
    unknown = traps - {f for frames in schedule.values() for f in frames}
    if unknown:
        raise SystemExit(f"Frame bẫy không có trong lịch: {sorted(unknown)}")
    rng = random.Random(args.seed)
    by_part = defaultdict(list)
    for key in sorted(lot):
        by_part[key[0]].append(key)
    order = {}
    picked = []
    for lat in schedule:
        keys = by_part[lat][:]
        rng.shuffle(keys)
        order[lat] = keys
        picked += keys[:args.per_part]
        if len(keys) < MIN_PART:
            print(f"! {lat} chỉ có {len(keys)} hộp trong 50 m, chưa đủ hạn ngạch {MIN_PART}", file=sys.stderr)
    chosen = set(picked)
    extras = []

    def add_from(pool, reason):
        for key in pool:
            if key not in chosen:
                chosen.add(key)
                picked.append(key)
                extras.append((key, reason))
                return True
        return False

    pool_all = [k for lat in schedule for k in order[lat]]
    rng.shuffle(pool_all)
    # Frame bẫy: ít nhất 6 hộp.
    while sum(k[1] in traps for k in chosen) < MIN_TRAP:
        if not add_from([k for k in pool_all if k[1] in traps], "frame bẫy"):
            break
    # Truck hoặc Bus: ít nhất 1 nếu lô có.
    if not any(lot[k]["class"] in {"Truck", "Bus"} for k in chosen):
        add_from([k for k in pool_all if lot[k]["class"] in {"Truck", "Bus"}], "Truck/Bus")
    # Dải trên 30 đến 50 m: ít nhất 1 mỗi phần việc nếu phần việc có.
    for lat in schedule:
        if not any(k[0] == lat and lot[k]["dist_m"] > NEAR_M for k in chosen):
            add_from([k for k in order[lat] if lot[k]["dist_m"] > NEAR_M], f"dải 30–50 m {lat}")
    # Tổng ít nhất 60.
    while len(chosen) < MIN_TOTAL:
        if not add_from(pool_all, "bù tổng 60"):
            break

    picked.sort(key=lambda k: (k[0], k[1], k[2]))
    rows = [{**lot[k], "qc_id": f"Q{i:02d}", "dung_sai": args.dung_sai} for i, k in enumerate(picked, 1)]
    write_new(args.out, QC5_FIELDS, rows, args.force)

    # Kế hoạch quét: mỗi phần việc 1 frame thưa nhất (hòa thì theo seed), cộng frame bẫy.
    plan = []
    counts = Counter(k[1] for k in lot)
    for lat, frames in schedule.items():
        ranked = sorted(frames, key=lambda f: (counts[f], rng.random()))
        chosen_frames = ranked[:args.scan_per_part] + [f for f in frames if f in traps]
        for frame in dict.fromkeys(chosen_frames):
            plan.append({"lat": lat, "frame": frame, "trang_thai": "chua_quet"})
    write_new(args.scan_out, FRAME_FIELDS, plan, args.force)

    print(f"Seed {args.seed} · {len(rows)} hộp mẫu từ {len(lot)} hộp trong 50 m -> {args.out}")
    per_part = Counter(r["lat"] for r in rows)
    print("Theo phần việc: " + ", ".join(f"{lat} {per_part[lat]}" for lat in schedule))
    print(f"Frame bẫy: {sum(r['frame'] in traps for r in rows)} · Truck/Bus: "
          f"{sum(r['class'] in {'Truck', 'Bus'} for r in rows)} · trên 30–50 m: "
          f"{sum(r['dist_m'] > NEAR_M for r in rows)}")
    for key, reason in extras:
        print(f"  + {key[0]} {key[1]} #{key[2]} ({reason})")
    print(f"Kế hoạch quét {len(plan)} frame -> {args.scan_out}: " + " ".join(p["frame"] for p in plan))


def write_new(path, fields, rows, force):
    if path.exists() and path.stat().st_size and not force:
        raise SystemExit(f"{path} đã có dữ liệu. Thêm --force nếu chắc chắn muốn ghi đè.")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def wilson(k, n, z=1.96):
    if not n:
        return None
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, c - h), min(1.0, c + h)


def decide(d):
    """Same order and conditions as decide() in docs/qc5.html."""
    if d["scope"] != "yes":
        return "Hold", "Xác minh phiên bản và phạm vi của phát hiện."
    valid_boxes = (d["severeBoxes"] + d["majorBoxes"] + d["minorBoxes"] <= d["boxes"]
                   and max(d["pendingBoxes"], d["minPart"], d["traps"]) <= d["boxes"])
    findings = d["severeE5"] + d["majorE5"]
    valid_frames = (d["planned"] <= d["lotFrames"] and d["scanned"] <= d["planned"]
                    and d["e5Frames"] <= min(d["scanned"], findings)
                    and (findings == 0 or d["e5Frames"] > 0)
                    and (d["scanned"] > 0 or d["pendingE5"] == 0))
    if (valid_boxes and d["severeBoxes"] > 0) or (valid_frames and d["severeE5"] > 0):
        return "Rework", "Đã xác minh lỗi nặng trong phạm vi."
    if not valid_boxes or not valid_frames or d["logs"] != "yes":
        return "Hold", "Sửa số liệu hoặc nhật ký rồi kiểm lại."
    if d["boxes"] < MIN_TOTAL or d["minPart"] < MIN_PART or d["traps"] < MIN_TRAP or d["coverage"] != "yes":
        return "Hold", "Chưa đủ hạn ngạch mẫu cuboid."
    if 20 * d["majorBoxes"] > d["boxes"]:
        return "Rework", "Tỷ lệ lỗi chính trong mẫu cuboid vượt 5%."
    if d["planned"] == 0 or d["scanned"] < d["planned"] or d["frameCoverage"] != "yes":
        return "Hold", "Chưa quét đủ frame theo danh sách và phần việc."
    if d["pendingBoxes"] > 0 or d["pendingE5"] > 0:
        return "Hold", "Có ca chờ phân xử."
    return "Release", "Đủ mẫu và độ phủ, không có lỗi nặng hoặc ca chờ, tỷ lệ lỗi chính trong mẫu ≤5%."


def cmd_tong(args):
    schedule = load_schedule(args.schedule)
    lot = load_lot(args.snapshots, schedule, args.stage)
    traps = parse_traps(args.trap)
    part_of = {f: lat for lat, frames in schedule.items() for f in frames}
    problems = []

    samples = read_csv(args.qc5)
    seen = {}
    for row in samples:
        key = (row["lat"], row["frame"], row["box_id"])
        where = f"qc5.csv {row.get('qc_id') or key}"
        if key in seen:
            problems.append(f"{where}: hộp trùng với {seen[key]}")
        seen[key] = row.get("qc_id")
        if key not in lot:
            problems.append(f"{where}: không có trong bộ v1 trong 50 m")
        if row["ma_loi"] and row["muc"] not in SEVERITY:
            problems.append(f"{where}: có ma_loi nhưng muc không phải nang/chinh/nhe")
        if row["muc"] and not row["ma_loi"]:
            problems.append(f"{where}: có muc nhưng thiếu ma_loi")
        if row["ma_loi"] and not (row["rule_id"] or row["ghi_chu"]):
            problems.append(f"{where}: lỗi thiếu rule_id hoặc bằng chứng ghi_chu")
        if row["ambiguous_pending"] not in {"", "yes", "no"}:
            problems.append(f"{where}: ambiguous_pending chỉ nhận yes/no/trống")
    sev = Counter(r["muc"] for r in samples if r["ma_loi"])
    per_part = Counter(r["lat"] for r in samples)

    frames = read_csv(args.frames)
    planned, scanned, e5_frames = set(), set(), set()
    severe_e5 = major_e5 = pending_e5 = 0
    for row in frames:
        where = f"qc5-frames.csv {row['frame']} {row['finding_id']}".strip()
        state = row["trang_thai"]
        if part_of.get(row["frame"]) != row["lat"]:
            problems.append(f"{where}: frame không thuộc {row['lat']}")
        if state not in FRAME_STATES:
            problems.append(f"{where}: trang_thai phải là một trong {sorted(FRAME_STATES)}")
        planned.add(row["frame"])
        if state != "chua_quet":
            scanned.add(row["frame"])
        if state in {"xac_minh", "cho_phan_xu"}:
            if not row["finding_id"] or not row["bang_chung"]:
                problems.append(f"{where}: phát hiện thiếu finding_id hoặc bang_chung")
            try:
                dist = float(row["dist_m"])
            except ValueError:
                problems.append(f"{where}: thiếu dist_m")
                continue
            if dist > RANGE_M:
                problems.append(f"{where}: ngoài phạm vi 50 m")
                continue
        if state == "xac_minh" and row["ma_loi"] == "E5":
            e5_frames.add(row["frame"])
            if dist <= NEAR_M:
                severe_e5 += 1
            else:
                major_e5 += 1
            expected = "nang" if dist <= NEAR_M else "chinh"
            if row["muc"] != expected:
                problems.append(f"{where}: E5 ở {dist} m phải là muc {expected}")
        if state == "cho_phan_xu":
            pending_e5 += 1
    scanned &= planned

    has_heavy_class = any(b["class"] in {"Truck", "Bus"} for b in lot.values())
    has_far = any(b["dist_m"] > NEAR_M for b in lot.values())
    sampled = [lot[k] for k in seen if k in lot]
    coverage = ((not has_heavy_class or any(b["class"] in {"Truck", "Bus"} for b in sampled))
                and (not has_far or any(b["dist_m"] > NEAR_M for b in sampled)))
    data = {
        "scope": "yes" if args.da_doi_chieu and not any("bộ v1" in p for p in problems) else "no",
        "boxes": len(seen), "severeBoxes": sev["nang"], "majorBoxes": sev["chinh"], "minorBoxes": sev["nhe"],
        "pendingBoxes": sum(r["ambiguous_pending"] == "yes" for r in samples),
        "minPart": min(per_part.get(lat, 0) for lat in schedule),
        "traps": sum(k[1] in traps for k in seen),
        "coverage": "yes" if coverage else "no",
        "lotFrames": sum(len(f) for f in schedule.values()),
        "planned": len(planned), "scanned": len(scanned), "e5Frames": len(e5_frames),
        "severeE5": severe_e5, "majorE5": major_e5, "pendingE5": pending_e5,
        "frameCoverage": "yes" if all(set(f) & planned for f in schedule.values()) else "no",
        "logs": "yes" if not problems and args.nhat_ky_sach else "no",
    }
    status, reason = decide(data)
    ci = wilson(data["majorBoxes"], data["boxes"])
    rate = f"{100 * data['majorBoxes'] / data['boxes']:.2f}%" if data["boxes"] else "chưa có mẫu"
    ci_text = f" (Wilson 95%: {100 * ci[0]:.1f}–{100 * ci[1]:.1f}%)" if ci else ""

    print("Nhập vào docs/qc5.html:")
    labels = [
        ("Tổng số frame trong lô", "lotFrames"), ("Số cuboid duy nhất đã kiểm", "boxes"),
        ("Lỗi nặng", "severeBoxes"), ("Lỗi chính", "majorBoxes"), ("Lỗi nhẹ", "minorBoxes"),
        ("Cuboid chờ phân xử", "pendingBoxes"), ("Số cuboid ở phần việc ít mẫu nhất", "minPart"),
        ("Cuboid trong frame bẫy", "traps"), ("Số frame trong danh sách quét", "planned"),
        ("Số frame đã quét", "scanned"), ("Số frame có E5 đã xác minh", "e5Frames"),
        ("Phát hiện E5 nặng (≤30 m)", "severeE5"), ("Phát hiện E5 chính (>30 đến 50 m)", "majorE5"),
        ("Phát hiện chờ phân xử", "pendingE5"),
        ("Đã đối chiếu phiên bản và phạm vi", "scope"), ("Truck/Bus và dải 30–50 m đủ", "coverage"),
        ("Danh sách quét ≥1 frame mỗi phần việc", "frameCoverage"), ("Hai CSV khớp phạm vi, có bằng chứng", "logs"),
    ]
    for label, key in labels:
        print(f"  {label}: {data[key]}")
    for issue in problems:
        print(f"✗ {issue}")
    if not args.nhat_ky_sach:
        print("! Chưa xác nhận hai nhật ký audit không còn ca chờ phân xử (--nhat-ky-sach).")
    print(f"=> {status} · {reason} Lỗi chính {data['majorBoxes']}/{data['boxes']} ({rate}){ci_text}. "
          f"Frame có E5 xác minh: {data['e5Frames']}/{data['scanned']} frame đã quét.")

    if args.out:
        lines = [
            "# Quyết định lô QC 5",
            "",
            f"**Quyết định: {status}** · {reason}",
            "",
            "## Lô đã khóa",
            "",
            "| Mục | Giá trị |", "| --- | --- |",
            f"| Mã lô và nhóm | {args.ma_lo} |",
            f"| Bộ snapshot v1 | `r2_L<n>_{args.stage}.csv` · commit {args.commit} |",
            f"| Phiên bản guideline | {args.guideline} |",
            f"| Seed bốc mẫu | {args.seed} |",
            f"| Frame bẫy | {', '.join(sorted(traps)) or 'chưa có'} |",
            f"| Người ký và thời điểm | {args.nguoi_ky} |",
            "",
            "## Mẫu cuboid",
            "",
            "| Chỉ số | Số |", "| --- | ---: |",
            f"| Cuboid duy nhất đã kiểm | {data['boxes']} |",
            f"| Lỗi nặng | {data['severeBoxes']} |",
            f"| Lỗi chính | {data['majorBoxes']} ({rate}"
            + (f"; Wilson 95%: {100 * ci[0]:.1f}–{100 * ci[1]:.1f}%" if ci else "") + ") |",
            f"| Lỗi nhẹ | {data['minorBoxes']} |",
            f"| Chờ phân xử | {data['pendingBoxes']} |",
            f"| Trong frame bẫy | {data['traps']} |",
            "",
            "Phân bổ theo phần việc: " + ", ".join(f"{lat} {per_part.get(lat, 0)}" for lat in schedule) + ".",
            "",
            "## Quét frame",
            "",
            "| Chỉ số | Số |", "| --- | ---: |",
            f"| Frame trong danh sách / đã quét | {data['planned']} / {data['scanned']} |",
            f"| Frame có E5 xác minh | {data['e5Frames']}/{data['scanned']} |",
            f"| E5 nặng (≤30 m) | {data['severeE5']} |",
            f"| E5 chính (>30–50 m) | {data['majorE5']} |",
            f"| Chờ phân xử | {data['pendingE5']} |",
            "",
            "Frame đã quét: " + (", ".join(sorted(scanned)) or "chưa có") + ".",
            "",
            "## Căn cứ theo luật quyết định",
            "",
            f"Áp các bước của Phiếu QC 5 theo thứ tự; dừng ở bước: {reason}",
        ]
        if problems:
            lines += ["", "## Điểm cần sửa trước khi ký", ""] + [f"- {p}" for p in problems]
        lines += ["", "## Việc tiếp theo", "", "- <ghi hành động có số: hộp/frame cần sửa, ai làm, khi nào kiểm lại>", ""]
        args.out.write_text("\n".join(lines), encoding="utf-8")
        print(f"Đã ghi bản nháp {args.out}. Điền mục Việc tiếp theo trước khi ký.")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)
    for name in ("sample", "tong"):
        p = sub.add_parser(name)
        p.add_argument("--snapshots", type=Path, default=ROOT / "snapshots")
        p.add_argument("--schedule", type=Path, default=ROOT / "schedule_r2.csv")
        p.add_argument("--stage", default="K2", help="Hậu tố bộ v1 (mặc định K2)")
        p.add_argument("--trap", help="Frame bẫy coach chỉ định, cách nhau bằng dấu phẩy")
        p.add_argument("--seed", type=int, required=name == "sample")
    s = sub.choices["sample"]
    s.add_argument("--per-part", type=int, default=12)
    s.add_argument("--scan-per-part", type=int, default=1)
    s.add_argument("--dung-sai", default="", help="Dung sai đang áp dụng, ví dụ ±15%%")
    s.add_argument("--out", type=Path, default=ROOT / "qc5.csv")
    s.add_argument("--scan-out", type=Path, default=ROOT / "qc5-frames.csv")
    s.add_argument("--force", action="store_true")
    t = sub.choices["tong"]
    t.add_argument("--qc5", type=Path, default=ROOT / "qc5.csv")
    t.add_argument("--frames", type=Path, default=ROOT / "qc5-frames.csv")
    t.add_argument("--da-doi-chieu", action="store_true", help="Đã đối chiếu phiên bản và phạm vi lô")
    t.add_argument("--nhat-ky-sach", action="store_true",
                   help="Hai nhật ký audit không còn ca chờ phân xử")
    t.add_argument("--ma-lo", default="Nhom67 · Day 24")
    t.add_argument("--commit", default="<mốc commit>")
    t.add_argument("--guideline", default="guideline_v1.md")
    t.add_argument("--nguoi-ky", default="D · <thời điểm>")
    t.add_argument("--out", type=Path)
    args = parser.parse_args()
    (cmd_sample if args.cmd == "sample" else cmd_tong)(args)


if __name__ == "__main__":
    main()
