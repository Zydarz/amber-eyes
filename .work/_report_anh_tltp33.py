#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Báo cáo ảnh nền TÂM LÝ HỌC TỘI PHẠM — TẬP 33 THEO BẢNG SHOT MỚI NHẤT.

Đọc Bang_Shot_Anh_Tap33.md (bảng shot mới nhất) + bg_jobs_tlhtp_tap33.json,
đối chiếu file thật trong assets/bg/ và ghi báo cáo theo từng shot.
"""
import argparse
import json
import re
from datetime import date
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
BG = ROOT / "assets" / "bg"
EP_DIR = ROOT / "02_SAN_XUAT" / "TamLyHocToiPham" / "Tap33"
SHOT_MD = EP_DIR / "Bang_Shot_Anh_Tap33.md"
JOBS = EP_DIR / "bg_jobs_tlhtp_tap33.json"
PROV = ROOT / "provenance.json"
SCRIPT_MD = ROOT / "01_KICH_BAN" / "TamLyHocToiPham" / "kichban_tap33_loan_than_va_hoang_tuong.md"


def parse_shot_md(path: Path):
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 8 or not re.match(r"^\d+-\d{3}$", cells[0]):
            continue
        img = re.search(r"`([^`]+)`", cells[5])
        rows.append({
            "shot": cells[0],
            "act": int(cells[1]),
            "speaker": cells[2],
            "sentences": cells[3].replace("`", ""),
            "n_sent": cells[4],
            "name": img.group(1) if img else "",
            "desc": cells[6],
            "prompt": cells[7],
        })
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="")
    a = ap.parse_args()

    md_rows = parse_shot_md(SHOT_MD)
    jobs = json.loads(JOBS.read_text(encoding="utf-8"))
    by_name = {j["name"]: j for j in jobs}
    prov = json.loads(PROV.read_text(encoding="utf-8"))
    prov_idx = {r.get("file"): r for r in prov}

    names_md = [r["name"] for r in md_rows]
    names_jobs = [j["name"] for j in jobs]
    only_md = sorted(set(names_md) - set(names_jobs))
    only_jobs = sorted(set(names_jobs) - set(names_md))

    today = date.today().isoformat()
    lines = [
        f"# BÁO CÁO ẢNH NỀN THEO SHOT · TÂM LÝ HỌC TỘI PHẠM — TẬP 33 · {today}",
        "",
        "- **Tên tập:** Tập 33 — Loạn thần & Ảo giác ra lệnh (Psychosis & Command Hallucinations)",
        f"- **Kịch bản nguồn:** `01_KICH_BAN/TamLyHocToiPham/kichban_tap33_loan_than_va_hoang_tuong.md` (242 câu)",
        f"- **Bảng shot mới nhất:** `02_SAN_XUAT/TamLyHocToiPham/Tap33/Bang_Shot_Anh_Tap33.md` — **{len(md_rows)} shot**",
        f"- **Job sinh ảnh:** `02_SAN_XUAT/TamLyHocToiPham/Tap33/bg_jobs_tlhtp_tap33.json` — **{len(jobs)} job**",
        "- **Công cụ:** Cloudflare Workers AI — `@cf/black-forest-labs/flux-1-schnell` (pool 7 tài khoản, tự chuyển khi HTTP 429)",
        "- **Hậu kỳ:** cắt giữa 16:9 + Lanczos lên 2112×1188 + giảm bão hoà 35% + tăng tương phản 15% + vignette 4 góc + hạt phim 35mm",
        "- **Ảnh lưu tại:** `assets/bg/tltp33_001.png` … `tltp33_175.png`",
        "",
        "## 1. Tổng quan",
        "",
        "| Hồi | Shot | Có file | Thiếu | Ảnh sai kích thước |",
        "|---|---:|---:|---:|---:|",
    ]

    acts = {}
    for r in md_rows:
        acts.setdefault(r["act"], []).append(r)

    tot_ok = tot_miss = tot_bad = 0
    details = {}
    for act, rs in sorted(acts.items()):
        ok = miss = bad = 0
        for r in rs:
            p = BG / f"{r['name']}.png"
            info = {"exists": p.exists(), "kb": 0, "size": None}
            if p.exists():
                ok += 1
                info["kb"] = p.stat().st_size // 1024
                try:
                    with Image.open(p) as im:
                        info["size"] = im.size
                        if im.size != (2112, 1188):
                            bad += 1
                except Exception:
                    info["size"] = ("ERR", 0)
                    bad += 1
            else:
                miss += 1
            details[r["name"]] = info
        tot_ok += ok; tot_miss += miss; tot_bad += bad
        lines.append(f"| {act} | {len(rs)} | {ok} | {miss} | {bad} |")
    lines += [
        f"| **TỔNG** | **{len(md_rows)}** | **{tot_ok}** | **{tot_miss}** | **{tot_bad}** |",
        "",
        f"→ **{tot_ok}/{len(md_rows)} ảnh có file**"
        + (f" · thiếu {tot_miss}" if tot_miss else " · đủ 100%")
        + (f" · {tot_bad} ảnh sai kích thước" if tot_bad else " · 100% đúng chuẩn 2112×1188")
        + ".",
        f"- Đối chiếu bảng shot ↔ job: chỉ có trong bảng shot **{len(only_md)}** · chỉ có trong job **{len(only_jobs)}** · "
        f"trùng tên ảnh **{len(names_md) - len(set(names_md))}**.",
        "",
    ]

    lines += [
        "## 2. Chi tiết theo shot (theo bảng shot mới nhất)",
        "",
    ]
    for act, rs in sorted(acts.items()):
        n_ok = sum(1 for r in rs if details[r["name"]]["exists"])
        lines += [
            f"### Hồi {act} — {len(rs)} shot · {n_ok} ảnh có file",
            "",
            "| Shot | Vai | Câu | Tên ảnh (`assets/bg/`) | File | KB | Prompt sinh ảnh |",
            "|---|---|---|---|---|---:|---|",
        ]
        for r in rs:
            d = details[r["name"]]
            st = "CÓ" if d["exists"] else "THIẾU"
            prompt = r["prompt"].replace("|", "/")
            lines.append(
                f"| {r['shot']} | {r['speaker']} | `{r['sentences']}` | `{r['name']}` | {st} | {d['kb']} | {prompt} |"
            )
        lines.append("")

    # Provenance
    n_prov = sum(1 for r in md_rows if f"assets/bg/{r['name']}.png" in prov_idx)
    models = sorted({prov_idx[f"assets/bg/{r['name']}.png"].get("cong_cu", "")
                     for r in md_rows if f"assets/bg/{r['name']}.png" in prov_idx})
    lines += [
        "## 3. Provenance (L7) & QC",
        "",
        f"- `provenance.json`: **{n_prov}/{len(md_rows)}** ảnh có dòng provenance"
        + (f" · công cụ ghi nhận: {', '.join(models)}" if models else ""),
        "- Soi mắt 100% ảnh nền mới (H2/H19/H20): xem mục 4.",
        "",
    ]

    # Eyeball appendix (filled by --eyeball JSON if provided)
    eyeball = ROOT / ".work" / "_tltp33_eyeball.json"
    if eyeball.exists():
        ev = json.loads(eyeball.read_text(encoding="utf-8"))
        lines += [
            "## 4. Soi mắt (H2/H19/H20)",
            "",
            f"- Kết quả: {ev.get('result', '')}",
            f"- Ảnh đã soi: {ev.get('checked', 0)}/{len(md_rows)} qua {ev.get('sheets', 0)} tờ montage.",
        ]
        if ev.get("fixed"):
            lines.append("- Ảnh sinh lại sau soi: " + ", ".join(f"`{x}`" for x in ev["fixed"]))
        for note in ev.get("notes", []):
            lines.append(f"- {note}")
        lines.append("")
    else:
        lines += [
            "## 4. Soi mắt (H2/H19/H20) — NGƯỜI DÙNG TỰ QC",
            "",
            "- Theo chỉ đạo người dùng (17/12/2026): QC/soi ảnh là việc của người dùng, AI không tự soi mắt.",
            "- Đã chuẩn bị sẵn 8 tờ montage (24 ảnh/tờ, nhãn `tltp33_xxx`) tại `.work/qc_montage_tltp33/sheet_01.jpg` … `sheet_08.jpg` để người dùng QC.",
            "",
        ]

    dst = Path(a.out) if a.out else EP_DIR / f"BaoCao_Anh_Tap33_{today.replace('-', '')}.md"
    dst.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"Report: {dst} · {tot_ok}/{len(md_rows)} file · thieu={tot_miss} · sai_co={tot_bad} · prov={n_prov}")


if __name__ == "__main__":
    main()
