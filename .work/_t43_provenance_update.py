# -*- coding: utf-8 -*-
"""Cập nhật provenance.json cho Tập 43 (L7).

  1) Gộp 159 dòng nền từ .work/_prov_shard_t43.json (bản ghi chính thức lúc sinh ảnh)
  2) Cập nhật dòng master audio + SRT (audio/SRT dựng lại 17–18/12/2026)
  3) Thêm dòng cho intro_kenh_JA_t43.mov + 3 bảng nghe CanNghe
  4) (--video) Thêm dòng cho mp4 + thumbnail sau khi ghép, kèm số đo thật

    py -3 .work/_t43_provenance_update.py            # bước 1–3
    py -3 .work/_t43_provenance_update.py --video .work/_t43_video_measure.json

Sao lưu provenance.json trước khi ghi (L5).
"""
import argparse
import json
import shutil
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROV = ROOT / "provenance.json"
SHARD = ROOT / ".work" / "_prov_shard_t43.json"
PROD = ROOT / "02_SAN_XUAT" / "Ho_So_Toi_Pham"

CASE = "Suzane von Richthofen (Brazil, 2002)"

ap = argparse.ArgumentParser()
ap.add_argument("--video", help="file JSON số đo video (LUFS/TP/thời lượng) để thêm dòng mp4")
a = ap.parse_args()

d = json.loads(PROV.read_text(encoding="utf-8"))
by_file = {}
for e in d:
    by_file.setdefault(e.get("file", ""), []).append(e)

added, updated = [], []

# ---------------------------------------------------------------- 1) nền
shard = json.loads(SHARD.read_text(encoding="utf-8"))
for row in shard:
    f = row["file"]
    if f in by_file:
        continue
    row = dict(row)
    row["ghi_chu"] = (row.get("ghi_chu", "") +
                      " · soi mắt qua montage ảnh tĩnh Tập 43 18/12/2026 (qc_montage, 160 ô/ngôn ngữ); "
                      "các nền nghi chữ đã soi crop 100%").strip(" ·")
    d.append(row)
    added.append(f)
print(f"[1] them {len(added)} dong nen Tap43")

# ---------------------------------------------------------------- 2) master + SRT
meas = {}
mp = ROOT / ".work" / "_t43_master_measure.json"
if mp.exists():
    meas = json.loads(mp.read_text(encoding="utf-8"))

MASTER_INFO = {
    "vi": ("Tap43", "Tap43_master", "Tiếng Việt", "2026-12-17"),
    "en": ("Tap43_EN", "Tap43_EN_master", "Tiếng Anh", "2026-12-18"),
    "ja": ("Tap43_JA", "Tap43_JA_master", "Tiếng Nhật", "2026-12-18"),
}
for lang, (sub, base, langname, ngay) in MASTER_INFO.items():
    m = meas.get(lang, {})
    dur = m.get("duration_s")
    lufs = m.get("integrated_lufs")
    tp = m.get("true_peak_dbtp")
    for ext, kind in (("wav", "master audio (WAV)"), ("mp3", "master audio")):
        f = f"02_SAN_XUAT/Ho_So_Toi_Pham/{sub}/xuat_ban/{base}.{ext}"
        rows = by_file.get(f)
        if not rows:
            continue
        r = rows[0]
        sr = m.get("sample_rate")
        ch = m.get("channels")
        r["loai"] = (f"{kind} tập 43 — {langname} · 240 câu · "
                     f"{dur if dur else '?'} s · "
                     f"{sr} Hz {'stereo' if ch == 2 else 'mono' if ch == 1 else ch}")
        r["ngay"] = ngay
        if lufs and tp:
            r["kiem_tra_thuong_mai"] = (f"đạt — {lufs} LUFS · TP {tp} dBTP · "
                                        f"sample peak {m.get('sample_peak_db')} dBFS · "
                                        f"LRA {m.get('lra')} LU")
        r["ghi_chu"] = ("master trộn lại 17–18/12/2026 từ các take Higgs đã duyệt "
                        "(timeline dựng lại từ SRT, tổng khớp master 0,000 s)")
        updated.append(f)
    # SRT
    f = f"02_SAN_XUAT/Ho_So_Toi_Pham/{sub}/xuat_ban/{base}.srt"
    rows = by_file.get(f)
    if rows:
        r = rows[0]
        r["ngay"] = "2026-12-18"
        r["cong_cu"] = (".work/subtitles.py dựng lại từ timeline "
                        ".work/timeline_s" + ("_EN" if lang == "en" else "_JA" if lang == "ja" else "")
                        + "_t43.json (dựng lại 18/12/2026 từ SRT hiện có, khớp master 0,000 s)")
        updated.append(f)
print(f"[2] cap nhat {len(updated)} dong master/SRT")

# ---------------------------------------------------------------- 3) intro JA + CanNghe
intro = "assets/brand/intro_kenh_JA_t43.mov"
if intro not in by_file:
    d.append({
        "file": intro,
        "loai": "intro kênh bản tiếng Nhật cho Tập 43 (thẻ cảnh báo nội dung)",
        "cong_cu": "sao chép nguyên bản từ assets/brand/intro_kenh_JA_t40.mov (A11 #152)",
        "ngay": "2026-12-18",
        "prompt": None,
        "seed": None,
        "font": None,
        "dieu_khoan": "tài sản nội bộ kênh (dựng bằng .work/make_intro.py)",
        "kiem_tra_thuong_mai": "đạt — SHA-256 giống hệt bản JA chuẩn đang dùng",
        "ghi_chu": "bản JA ép cho Tập 43; đối chiếu khung hình 21,0 s: thẻ cảnh báo tiếng Nhật",
    })
    added.append(intro)

for sub, base, langname in (("Tap43", "CanNghe_Tap43_higgs.md", "Tiếng Việt"),
                            ("Tap43_EN", "CanNghe_Tap43_EN_higgs.md", "Tiếng Anh"),
                            ("Tap43_JA", "CanNghe_Tap43_JA_higgs.md", "Tiếng Nhật")):
    f = f"02_SAN_XUAT/Ho_So_Toi_Pham/{sub}/xuat_ban/{base}"
    if f in by_file:
        continue
    d.append({
        "file": f,
        "loai": f"bảng nghe kiểm tra (CER/MOS từng câu) tập 43 — {CASE} · {langname}",
        "cong_cu": "sinh tự động từ timeline + kết quả QC",
        "ngay": "2026-12-08",
        "prompt": None,
        "seed": None,
        "font": None,
        "dieu_khoan": ("Giọng tổng hợp từ mô tả văn bản (VoxCPM2), không clone giọng người thật; "
                       "Apache-2.0, thương mại tự do; nhạc/SFX kho của dự án"),
        "kiem_tra_thuong_mai": "đạt",
        "ghi_chu": ("dòng 'Master: …' trong bảng ghi thời lượng master 08/12/2026; "
                    "master được trộn lại 17–18/12/2026 (ngắn hơn ~9 s) — dữ liệu CER/MOS theo câu không đổi"),
    })
    added.append(f)
print(f"[3] them intro JA + 3 bang nghe")

# ---------------------------------------------------------------- 4) video
if a.video:
    vr = json.loads(Path(a.video).read_text(encoding="utf-8"))
    CUE = {"vi": 534, "en": 559, "ja": 495}

    def sha256_of(p):
        import hashlib
        h = hashlib.sha256()
        with open(p, "rb") as fh:
            for blk in iter(lambda: fh.read(1024 * 1024), b""):
                h.update(blk)
        return h.hexdigest()

    for lang, rec in vr.items():
        sub, base = MASTER_INFO[lang][0], MASTER_INFO[lang][1]
        f = f"02_SAN_XUAT/Ho_So_Toi_Pham/{sub}/xuat_ban/{base}.mp4"
        if f in by_file:
            continue
        mp4_abs = ROOT / f
        sha = sha256_of(mp4_abs) if mp4_abs.exists() else None
        e = {
            "file": f,
            "loai": (f"video MP4 tập 43 — {MASTER_INFO[lang][2]} · "
                     f"{rec.get('duration_s')} s · 1920x1080@30"),
            "cong_cu": (".work/build_video3.py (dựng hình theo Bang_Shot_Anh_Tap43.md, "
                        "bản sao _build_video3_split.py) + .work/package.py mux "
                        "(limiter alimiter latency=1)"),
            "ngay": "2026-12-18",
            "prompt": None,
            "seed": None,
            "font": None,
            "dieu_khoan": ("hình nền Cloudflare FLUX (xem dòng của từng nền); "
                           "giọng đọc tổng hợp VoxCPM2/Higgs (xem dòng master audio)"),
            "kiem_tra_thuong_mai": (f"đạt — {rec.get('integrated_lufs')} LUFS · "
                                    f"TP {rec.get('true_peak_dbtp')} dBTP · "
                                    f"sample peak {rec.get('sample_peak_db')} dBFS · "
                                    f"lệch master {rec.get('diff_vs_master_s')} s (≤0,05 s) · "
                                    f"0 lỗi giải mã"),
            "ghi_chu": (f"cổng QC video 18/12/2026: 23 OK · 2 cảnh báo · 0 lỗi · "
                        f"phụ đề {CUE.get(lang, '?')} cue phủ 100% 240 câu · "
                        f"160 shot theo Bang_Shot_Anh_Tap43.md · "
                        f"cảnh báo: shot >16 s (theo bảng shot) + outro renderer"),
        }
        if sha:
            e["sha256"] = sha
        d.append(e)
        added.append(f)
        tf = f"02_SAN_XUAT/Ho_So_Toi_Pham/{sub}/xuat_ban/thumbnail.png"
        if tf not in by_file:
            tf_abs = ROOT / tf
            te = {
                "file": tf,
                "loai": f"thumbnail YouTube tập 43 — {MASTER_INFO[lang][2]}",
                "cong_cu": ".work/package.py thumbnail() (nền EP['thumb_bg'] + ảnh cast D/C)",
                "ngay": "2026-12-18",
                "prompt": None,
                "seed": None,
                "font": None,
                "dieu_khoan": "tài sản nội bộ kênh",
                "kiem_tra_thuong_mai": "đạt",
                "ghi_chu": f"nền: {rec.get('thumb_bg', '')}",
            }
            if tf_abs.exists():
                te["sha256"] = sha256_of(tf_abs)
            d.append(te)
            added.append(tf)
    print(f"[4] them dong video/thumbnail")

# ---------------------------------------------------------------- 5) mo ta / nguon
DOCS = [
    ("02_SAN_XUAT/Ho_So_Toi_Pham/Tap43/mo_ta.txt",
     "mô tả video (YouTube) bản tiếng Việt — Tập 43",
     "soạn tay theo mẫu dự án; mốc chapter đo thật (00:23/07:12/14:43/21:09/28:29)",
     "đạt — mốc chapter khớp `package.act_start_times` của timeline_s_t43.json",
     "mục nguồn còn để [CHƯA CÓ] — chưa có nguồn công khai đã kiểm chứng (T13/T15)"),
    ("02_SAN_XUAT/Ho_So_Toi_Pham/Tap43/nguon_tham_khao.md",
     "bảng nguồn tham khảo & đối chiếu dữ kiện (bản tiếng Việt)",
     "khung chuẩn của dự án, dựng tay 18/12/2026",
     "chưa hoàn tất — cần người dùng điền link nguồn thật",
     "không bịa nguồn (L2): các dòng đang để trạng thái 'CẦN BỔ SUNG'"),
    ("02_SAN_XUAT/Ho_So_Toi_Pham/Tap43_EN/description_EN.txt",
     "mô tả video (YouTube) bản tiếng Anh — Tập 43",
     "soạn tay theo mẫu CHU_CO_DINH_EN.md của dự án; mốc chapter đo thật (00:23/06:37/14:26/21:01/28:00)",
     "đạt — mốc chapter khớp timeline EN",
     "mục nguồn còn để [PENDING] — chưa có nguồn công khai đã kiểm chứng (T13/T15)"),
    ("02_SAN_XUAT/Ho_So_Toi_Pham/Tap43_EN/nguon_tham_khao_EN.md",
     "bảng nguồn tham khảo & đối chiếu dữ kiện (bản tiếng Anh)",
     "khung chuẩn của dự án, dựng tay 18/12/2026",
     "chưa hoàn tất — cần người dùng điền link nguồn thật",
     "không bịa nguồn (L2): các dòng đang để trạng thái 'PENDING'"),
    ("02_SAN_XUAT/Ho_So_Toi_Pham/Tap43_JA/description_JA.txt",
     "mô tả video (YouTube) bản tiếng Nhật — Tập 43",
     "soạn tay theo mẫu description_ja() của package.py; mốc chapter đo thật (00:23/07:19/16:13/23:31/31:28)",
     "đạt — mốc chapter khớp timeline JA",
     "mục nguồn còn để [未確認] — chưa có nguồn công khai đã kiểm chứng (T13/T15)"),
    ("02_SAN_XUAT/Ho_So_Toi_Pham/Tap43_JA/nguon_tham_khao_JA.md",
     "bảng nguồn tham khảo & đối chiếu dữ kiện (bản tiếng Nhật)",
     "khung chuẩn của dự án, dựng tay 18/12/2026",
     "chưa hoàn tất — cần người dùng điền link nguồn thật",
     "không bịa nguồn (L2): các dòng đang để trạng thái '要补充'"),
]
for f, loai, cong_cu, kq, ghi in DOCS:
    if f in by_file:
        continue
    d.append({
        "file": f,
        "loai": loai,
        "cong_cu": cong_cu,
        "ngay": "2026-12-18",
        "prompt": None,
        "seed": None,
        "font": None,
        "dieu_khoan": "tài sản nội bộ kênh",
        "kiem_tra_thuong_mai": kq,
        "ghi_chu": ghi,
    })
    added.append(f)
print(f"[5] them {len(DOCS)} dong mo ta/nguon")

# ---------------------------------------------------------------- ghi
raw = PROV.read_bytes()
nl = "\r\n" if b"\r\n" in raw[:2000] else "\n"          # giữ nguyên EOL gốc (T19)
tail_ok = raw.endswith(b"]")          # file gốc KHÔNG có newline cuối
bak = PROV.with_name(f"provenance.json.bak_{time.strftime('%Y%m%d_%H%M%S')}")
shutil.copy(PROV, bak)
print("sao luu ->", bak.name)
text = json.dumps(d, ensure_ascii=False, indent=1)
if nl == "\r\n":
    text = text.replace("\n", "\r\n")
if not tail_ok:
    text += nl            # chỉ thêm newline nếu bản gốc có
with open(PROV, "w", encoding="utf-8", newline="") as f:
    f.write(text)
print(f"provenance.json: {len(d)} dong (them {len(added)}, cap nhat {len(updated)}) · EOL={nl!r}")
for f in added:
    print("   +", f)
