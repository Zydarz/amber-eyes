import json, os, re, glob, shutil

R = "BaoCao_ThongKe_ChiTiet_68_Tap_VuAn.md"
shutil.copy(R, ".work/_cu/BaoCao_ThongKe_68_truoc_t64_xong_20261204.md")
m = {}
for ep in range(31, 70):
    if ep == 66:
        continue  # bản nháp bg_jobs khác định dạng, chưa qua cổng
    p = f".work/bg_jobs_tap{ep}.json"
    if os.path.exists(p):
        j = json.load(open(p, encoding="utf-8"))
        m[ep] = (len(j), sum(os.path.exists(f"assets/bg/{x['name']}.png") for x in j))
tj = sum(a for a, b in m.values())
th = sum(b for a, b in m.values())
thieu = [e for e, (a, b) in m.items() if b < a]
du = [e for e, (a, b) in m.items() if b == a]
bg = len(glob.glob("assets/bg/*.png"))
prov = len(json.load(open("provenance.json", encoding="utf-8")))
f = lambda n: f"{n:,}".replace(",", ".")
now = os.environ.get("NOW", "13:25")
s = open(R, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in s else "\n"
L = s.split(nl)
a = next(i for i, l in enumerate(L) if l.startswith("## XIV."))
b = next(i for i, l in enumerate(L) if l.startswith("## XV."))
for i in range(a, b):
    mm = re.match(r"^\| (\d+) \| (\d+) \| ", L[i])
    if mm and int(mm.group(1)) in m:
        ep = int(mm.group(1))
        jb, h = m[ep]
        st = "✔ đủ ảnh" if h == jb else ("chưa sinh" if h == 0 else f"⚠ mới {h} ảnh")
        L[i] = f"| {ep} | {mm.group(2)} | {jb} | {h} | {jb - h} | {st} |"
    if L[i].startswith("- **Tổng (đo lại"):
        L[i] = (f"- **Tổng (đo lại 04/12/2026 {now}):** {f(tj)} job · **{f(th)} ảnh có** · "
                f"**{f(tj - th)} ảnh cần sinh / {len(thieu)} tập** ({', '.join(map(str, thieu))}) · "
                f"**{len(du)}/{len(m)} tập có job đã đủ ảnh** · Tập 66 có `bg_jobs` bản nháp (169 job, định dạng khác, "
                "chưa qua cổng, không tính vào số đo), Tập 68 chưa có `bg_jobs`.")
    if L[i].startswith("- **Kho (đo"):
        L[i] = (f"- **Kho (đo 04/12 {now}):** `assets/bg/` gốc **{f(bg)} file PNG** · `provenance.json` "
                f"**{f(prov)} dòng** (shard T42–49, T62–65 chưa gộp).")
for i, l in enumerate(L):
    # bảng Series 1, dòng Tập 64
    if l.startswith("| **Tap 64** "):
        l = re.sub(r"(\| \*\*\d+\*\* \| )\*\*\d+\*\*( \| )\*\*\d+\*\*( \|)",
                   lambda k: k.group(1) + "**164**" + k.group(2) + "**164**" + k.group(3), l, count=1)
        l = l.replace("sinh 117/164**", "sinh đủ 164/164, cổng ĐẠT**")
        L[i] = l
    # mục XIX.1: dòng bảng Tập 64
    if l.startswith("| 64 | Chu Khắc Hoa | 238 |"):
        L[i] = ("| 64 | Chu Khắc Hoa | 238 | 164 | **164/164** (117 ảnh lượt 1 + 47 ảnh lượt 2, 0 lỗi) | "
                "ĐẠT sau khi sửa (trước: TRƯỢT M1 160/160 mã sai · M5 238/238 chưa phủ) | `bg_jobs` viết lại toàn bộ cách gán câu · "
                "`map_shot_anh --check` ĐẠT |")
    if l.startswith("- **Hết quota (04/12"):
        L[i] = ("- **Hết quota rồi sinh nốt (04/12):** lượt 1 (`62 64`, 08:40) dừng ở Tập 64 ảnh 117/164 vì cả pool Cloudflare hết hạn mức. "
                "Lúc 13:14 chỉ còn **tài khoản 7** reset ⇒ lượt 2 `py -3 .work/gen_images_cf_tap3739.py 64` (theo lệnh người dùng) "
                "sinh nốt **47 ảnh trong 4,8 phút, 0 lỗi** ⇒ **Tập 64 đủ 164/164**, `map_shot_anh --check` ĐẠT. "
                "Log: `.work/_gen_cf_t64b.log` (lượt 1 lưu `.work/_cu/_gen_cf_t62_64_lan1_20261204.log`).")
s = nl.join(L)
s = s.replace("### XIX.1. Kết quả (đo 08:40 ngày 04/12; lượt sinh đã dừng vì hết quota)",
              f"### XIX.1. Kết quả (hoàn tất {now} ngày 04/12 — Tập 62–65 đủ ảnh, 4/4 cổng ĐẠT)")
s = s.replace("> **Thời điểm cập nhật:** 04/12/2026 (đợt 8 — **sửa `bg_jobs` Tập 62 & 64, sinh ảnh Tập 62–65 bằng Cloudflare — xem mục XIX**)",
              f"> **Thời điểm cập nhật:** 04/12/2026 {now} (đợt 8 — **sửa `bg_jobs` Tập 62 & 64, sinh xong ảnh Tập 62–65 bằng Cloudflare — xem mục XIX**)", 1)
open(R, "w", encoding="utf-8", newline="").write(s)
print(tj, th, tj - th, thieu, len(du), bg, prov, m[62], m[63], m[64], m[65])
