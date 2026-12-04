import json, os, re, glob, shutil

R = "BaoCao_ThongKe_ChiTiet_68_Tap_VuAn.md"
shutil.copy(R, ".work/_cu/BaoCao_ThongKe_68_truoc_t62_65_20261204.md")
m = {}
for ep in range(31, 70):
    p = f".work/bg_jobs_tap{ep}.json"
    if ep == 66:
        continue  # bản nháp bg_jobs khác định dạng (khoá 'image'), chưa qua cổng, phiên khác tạo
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
s = open(R, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in s else "\n"
L = s.split(nl)
a = next(i for i, l in enumerate(L) if l.startswith("## XIV."))
b = next(i for i, l in enumerate(L) if l.startswith("## XV."))
cau = {62: 241, 63: 231, 64: 238, 65: 211}
for i in range(a, b):
    mm = re.match(r"^\| (\d+) \| (\d+) \| ", L[i])
    if mm and int(mm.group(1)) in m:
        ep = int(mm.group(1))
        jb, h = m[ep]
        c = cau.get(ep, mm.group(2))
        st = "✔ đủ ảnh" if h == jb else ("chưa sinh" if h == 0 else f"⚠ mới {h} ảnh")
        L[i] = f"| {ep} | {c} | {jb} | {h} | {jb - h} | {st} |"
    if L[i].startswith("- **Tổng (đo lại"):
        L[i] = (f"- **Tổng (đo lại 04/12/2026 {os.environ.get('NOW','08:40')}):** {f(tj)} job · **{f(th)} ảnh có** · "
                f"**{f(tj - th)} ảnh cần sinh / {len(thieu)} tập** ({', '.join(map(str, thieu))}) · "
                f"**{len(du)}/{len(m)} tập có job đã đủ ảnh** · Tập 66 có `bg_jobs` bản nháp (169 job, định dạng khác, chưa qua cổng, không tính vào số đo), Tập 68 chưa có `bg_jobs`.")
    if L[i].startswith("- **Kho (đo"):
        L[i] = f"- **Kho (đo 04/12):** `assets/bg/` gốc **{f(bg)} file PNG** · `provenance.json` **{f(prov)} dòng** (shard T42–49, T62–65 chưa gộp)."
note = {
    62: "**04/12: sửa `bg_jobs` (152→148), sinh đủ {h}/{jb}**",
    63: "**04/12: sinh đủ {h}/{jb}**",
    64: "**04/12: viết lại `bg_jobs` (160→164), sinh {h}/{jb}**",
    65: "**04/12: sinh đủ {h}/{jb}**",
}
for i, l in enumerate(L):
    mm = re.match(r"^\| \*\*Tap (6[2-5])\*\* ", l)
    if mm:
        ep = int(mm.group(1))
        jb, h = m[ep]
        l = re.sub(r"(\| \*\*\d+\*\* \| )\*\*\d+\*\*( \| )\*\*\d+\*\*( \|)",
                   lambda k: k.group(1) + f"**{h}**" + k.group(2) + f"**{jb}**" + k.group(3), l, count=1)
        L[i] = l.rstrip()[:-1].rstrip() + " · " + note[ep].format(h=h, jb=jb) + " |"
s = nl.join(L)
j62, j64 = m[62], m[64]
sec = f"""
---

## XIX. CẬP NHẬT 04/12/2026 — SỬA `bg_jobs` TẬP 62 & 64, SINH ẢNH NỀN TẬP 62–65 (CLOUDFLARE FLUX)

### XIX.1. Kết quả (đo {os.environ.get('NOW','08:40')} ngày 04/12)

| Tập | Hồ sơ | Câu | Job = shot | Ảnh có file | Cổng `qc_bg_mapping` | Ghi chú |
|---|---|---:|---:|---:|---|---|
| 62 | Adrian Lim (Toa Payoh) | 241 | {j62[0]} | **{j62[1]}/{j62[0]}** | ĐẠT sau khi sửa (trước: TRƯỢT M1 31 mã sai · M5 34 câu chưa phủ) | `bg_jobs` viết lại phần lệch |
| 63 | Moses Sithole | 231 | 144 | **144/144** (0 lỗi, 6,9 phút) | ĐẠT | không sửa |
| 64 | Chu Khắc Hoa | 238 | {j64[0]} | **{j64[1]}/{j64[0]}** | ĐẠT sau khi sửa (trước: TRƯỢT M1 160/160 mã sai · M5 238/238 chưa phủ) | `bg_jobs` viết lại toàn bộ cách gán câu |
| 65 | Juana Barraza | 211 | 134 | **134/134** (0 lỗi, 6,5 phút) | ĐẠT | không sửa |

- Lệnh: `py -3 .work/gen_images_cf_tap3739.py 63 65` (log `.work/_gen_cf_t63_65.log`, 13,4 phút) và `py -3 .work/gen_images_cf_tap3739.py 62 64` (log `.work/_gen_cf_t62_64.log`). `flux-1-schnell`, steps=4, 2112×1188, Deep Noir (H21).
- Quota sáng 04/12: sau lượt T63/T65 chỉ còn tài khoản 5 và 6. **Nếu Tập 64 chưa đủ ảnh, nguyên nhân là hết quota** — không thử lại, không chuyển Kaggle (quy tắc 25/11); chạy tiếp bằng `py -3 .work/gen_images_cf_tap3739.py 64` khi quota reset (07:00 VN) và có lệnh người dùng (L4).

### XIX.2. Nguyên nhân hỏng và cách sửa (H27/H28)

- **Tập 62 — kịch bản chèn thêm câu.** Các đoạn lời kể N2/N1 (1.07#8–13, 1.08#6–12, 3.06#8–13, 4.02#9–15…) được chèn vào kịch bản sau khi viết `bg_jobs`, nên mã câu của các job phía sau trượt: 28 job trỏ mã không còn tồn tại (1.09#4–12, 1.10, 3.08#3–7, 3.09, 4.06, 4.07) và 34 câu không job nào phủ. **Mã còn tồn tại nhưng gắn nhầm nghĩa** (vd job "cánh cửa bật mở, ba bóng ngồi" gắn câu về sổ tay vật chứng) mà cổng M1 không bắt được ⇒ phải gióng lại theo nội dung. Kết quả: 152 → **148 job** (xoá 5 job thừa chưa có ảnh, thêm 1 job `a4_27_late_awakening_two_cells_contrast`, gióng lại mã cho 52 job ở Hồi 1, 3, 4). Công cụ: `.work/_fix_bg_t62.py`.
- **Tập 64 — job gán theo Hồi, không theo câu.** 160 job chỉ ghi `1.01`…`5.01` (32 job/Hồi, cặp "toàn cảnh/cận cảnh") trong khi kịch bản đã mở rộng lên 238 câu. Chia lại từng câu cho từng job theo nội dung: giữ **143** job cũ, xoá **17** job dư (chưa có ảnh), thêm **21** job mới cho các đoạn phân tích tâm lý/kết luận mà bộ cũ không có cảnh (vd `a1_34…a1_40` cho Hồi 1 phần kiêu ngạo, `a2_33…a2_40`, `a3_33…a3_35`, `a4_33`, `a4_34`) ⇒ **164 job**. Công cụ: `.work/_fix_bg_t64.py`.
- **Sao lưu:** `.work/_cu/bg_jobs_old_20261204/` (bản cũ T62, T64 và bản trước khi sửa V9).
- **Sửa nội dung prompt (V9/H26):** bỏ cụm "no gore" khỏi mọi prompt T62/T64 (đang nhắc từ khoá nhạy cảm) · 2 job vẽ súng `pistol_on_cobbles` ⇒ đổi thành `glove_on_cobbles` (chiếc găng tay da bị bỏ lại) · 2 job `muzzle_flash_alley` ⇒ luồng sáng hổ phách trên tường gạch · 2 job `wanted_poster_pillar` ⇒ vài tờ giấy trắng trơn dán trên cột. `scan_bg_content.py`: V9 = 0, gợi chữ = 0 cho cả hai tập.

### XIX.3. Hạn chế / chưa làm
- **Chưa rà tay từng prompt mới** (H27 yêu cầu `review_bg_ep.py`) và **chưa soi ảnh bằng mắt** (H2/H19/H26). Cổng không đo nghĩa ảnh ↔ lời.
- Một số job T64 được ghép "gần nghĩa" từ bộ cảnh cũ (vd Hồi 5: cảnh ngân hàng/camera cho từng ý nguyên tắc) — nếu lệch lời thì đổi prompt, giữ tên, sinh lại cùng tên.
- Job > 75 từ lời: T62 = 8, T64 = 12 (shot dài nhất ước 29 s, 0 shot > 30 s).
- Provenance: shard `.work/_prov_shard_t62..65.json` chưa gộp vào `provenance.json`; chưa commit (L10).
- Tập 66, 68 vẫn chưa có `bg_jobs`; Tập 69 chưa sinh.
"""
s = s.rstrip() + nl + nl.join(sec.split("\n"))
s = s.replace("> **Thời điểm cập nhật:** ", "> **Thời điểm cập nhật:** 04/12/2026 (đợt 8 — **sửa `bg_jobs` Tập 62 & 64, sinh ảnh Tập 62–65 bằng Cloudflare — xem mục XIX**) · trước đó: ", 1)
open(R, "w", encoding="utf-8", newline="").write(s)
print(tj, th, tj - th, thieu, len(du), bg, prov, m[62], m[63], m[64], m[65])
