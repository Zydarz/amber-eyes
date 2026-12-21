#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cập nhật provenance.json cho phần mô tả Tập 43 (L7) — giữ nguyên định dạng & EOL CRLF."""
import json
from collections import Counter
from pathlib import Path

P = Path(r"D:/TEST/Gax/amber-eyes/provenance.json")
raw = P.read_bytes()
bom = raw.startswith(b"\xef\xbb\xbf")
txt = raw.decode("utf-8-sig")
data = json.loads(txt)

# 1) kiểm tra vòng tròn: tái kết xuất phải khớp byte với file gốc
rebuilt = json.dumps(data, indent=1, ensure_ascii=False)
norm = txt.replace("\r\n", "\n")
tail_ok = norm.endswith("\n")
print("số mục:", len(data))
print("vòng tròn json.dumps(indent=1, ensure_ascii=False):",
      "KHỚP" if rebuilt == norm.rstrip("\n") else "KHÔNG KHỚP")
if rebuilt != norm.rstrip("\n"):
    raise SystemExit("DỪNG: định dạng kết xuất không khớp file gốc — không ghi đè provenance.json")
print("file kết thúc bằng newline:", tail_ok, "| BOM:", bom)
dup = [f for f, c in Counter(e["file"] for e in data).items() if c > 1]
print("file có nhiều mục:", len(dup), "(ví dụ:", dup[:3], ")")

# 2) cập nhật / thêm mục cho Tập 43
DATE = "2026-12-19"
NEW = {
 "02_SAN_XUAT/Ho_So_Toi_Pham/Tap43/mo_ta.txt": {
  "loai": "mô tả video (YouTube) bản tiếng Việt — Tập 43 (viết lại theo mẫu Tập 37)",
  "cong_cu": "sinh bằng .work/package.py::description() từ EPISODES['43'] (title/summary_vn/roles_line/voice_credit/hashtags trong .work/edition.py) + nguon_mo_ta.txt; mốc chapter đo thật (00:23/07:12/14:43/21:09/28:29)",
  "ngay": DATE,
  "prompt": None, "seed": None, "font": None,
  "dieu_khoan": "tài sản nội bộ kênh",
  "kiem_tra_thuong_mai": "đạt — 4.978 ký tự (< 5000), tiêu đề 95 ký tự (< 100), không còn placeholder, 5 nguồn khớp 5 dòng ✅ trong nguon_tham_khao.md",
  "ghi_chu": "19/12/2026: viết lại theo mẫu Tập 37 (2 đoạn dẫn chuyện + 10 chỉ dấu tâm lý & hành vi + mốc chương + ⚠️ LƯU Ý + 📚 NGUỒN THAM KHẢO + credit Higgs + hashtag). Nguồn dùng 4 link đã mở & đối chiếu thật 19/12/2026 + đường dây 111. Bản cũ (placeholder [CHƯA CÓ]) lưu tại .work/_cu/t43_desc_20261219_0210/."},
 "02_SAN_XUAT/Ho_So_Toi_Pham/Tap43/nguon_mo_ta.txt": {
  "loai": "khối nguồn cho mô tả tiếng Việt — Tập 43",
  "cong_cu": "soạn tay 19/12/2026 từ 4 nguồn công khai đã mở & đối chiếu (Wikipedia Richthofen case, BBC, Taipei Times/AP, The Age/Telegraph) + đường dây 111",
  "ngay": DATE,
  "prompt": None, "seed": None, "font": None,
  "dieu_khoan": "tài sản nội bộ kênh",
  "kiem_tra_thuong_mai": "đạt — 5 URL, mỗi URL có 1 dòng tên nguồn; khớp 5 dòng ✅ của nguon_tham_khao.md",
  "ghi_chu": "T13/T15: rút gọn còn 1 dòng tên nguồn + URL; bảng đối chiếu đầy đủ nằm ở nguon_tham_khao.md"},
 "02_SAN_XUAT/Ho_So_Toi_Pham/Tap43/nguon_tham_khao.md": {
  "loai": "bảng nguồn tham khảo & đối chiếu dữ kiện (bản tiếng Việt)",
  "cong_cu": "điền tay 19/12/2026 — 11 dòng đối chiếu dữ kiện ↔ nguồn, cột trạng thái ✅",
  "ngay": DATE,
  "prompt": None, "seed": None, "font": None,
  "dieu_khoan": "tài sản nội bộ kênh",
  "kiem_tra_thuong_mai": "đạt — 5 URL nguồn đã kiểm chứng (Wikipedia, BBC, Taipei Times/AP, The Age/Telegraph, 111)",
  "ghi_chu": "không bịa nguồn (L2): mỗi dòng ✅ gắn với link đã mở và đối chiếu nội dung thật ngày 19/12/2026"},
 "02_SAN_XUAT/Ho_So_Toi_Pham/Tap43/xuat_ban/mo_ta.txt": {
  "loai": "mô tả video (YouTube) bản tiếng Việt — Tập 43, bản sinh tự động",
  "cong_cu": ".work/package.py::description() (OUT_DIR = Tap43/xuat_ban)",
  "ngay": DATE,
  "prompt": None, "seed": None, "font": None,
  "dieu_khoan": "tài sản nội bộ kênh",
  "kiem_tra_thuong_mai": "đạt — trùng byte với Tap43/mo_ta.txt",
  "ghi_chu": "T10: mo_ta.txt là file SINH RA, không sửa tay"},
 "02_SAN_XUAT/Ho_So_Toi_Pham/Tap43_EN/description_EN.txt": {
  "loai": "mô tả video (YouTube) bản tiếng Anh — Tập 43 (viết lại theo mẫu Tập 37)",
  "cong_cu": "sinh bằng .work/package.py::description_en() từ CHU_CO_DINH_EN.md + nguon_tham_khao_EN.md; mốc chapter đo thật (00:23/06:37/14:26/21:01/28:00)",
  "ngay": DATE,
  "prompt": None, "seed": None, "font": None,
  "dieu_khoan": "tài sản nội bộ kênh",
  "kiem_tra_thuong_mai": "đạt — 4.931 ký tự (< 5000), tiêu đề 93 ký tự (< 100), không còn placeholder, 5 nguồn khớp 5 dòng ✅",
  "ghi_chu": "19/12/2026: khối 📚 SOURCES do template CHU_CO_DINH_EN.md soạn (có tên nguồn) nên package.py giữ nguyên; link đã kiểm chứng 19/12/2026"},
 "02_SAN_XUAT/Ho_So_Toi_Pham/Tap43_EN/CHU_CO_DINH_EN.md": {
  "loai": "mẫu mô tả YouTube bản tiếng Anh — Tập 43 (khối fenced cho package.py::description_en())",
  "cong_cu": "soạn tay 19/12/2026 theo mẫu Tap37_EN/CHU_CO_DINH_EN.md",
  "ngay": DATE,
  "prompt": None, "seed": None, "font": None,
  "dieu_khoan": "tài sản nội bộ kênh",
  "kiem_tra_thuong_mai": "đạt — mốc chapter trong template bị package.py thay bằng thời gian đo thật",
  "ghi_chu": "T10: mô tả EN là file SINH RA; sửa nội dung ở file template này + .work/edition.py, không sửa tay description_EN.txt"},
 "02_SAN_XUAT/Ho_So_Toi_Pham/Tap43_EN/nguon_tham_khao_EN.md": {
  "loai": "bảng nguồn tham khảo & đối chiếu dữ kiện (bản tiếng Anh)",
  "cong_cu": "điền tay 19/12/2026 — bảng 3 cột | link | Loại | ✅ | cho package.py::verified_links()",
  "ngay": DATE,
  "prompt": None, "seed": None, "font": None,
  "dieu_khoan": "tài sản nội bộ kênh",
  "kiem_tra_thuong_mai": "đạt — 5 dòng ✅, verified_links() trả về đúng 5 URL trùng khối 📚 SOURCES",
  "ghi_chu": "không bịa nguồn (L2); bản đồ đối chiếu chi tiết nằm ở phần prose đầu file"},
 "02_SAN_XUAT/Ho_So_Toi_Pham/Tap43_EN/xuat_ban/description.txt": {
  "loai": "mô tả video (YouTube) bản tiếng Anh — Tập 43, bản sinh tự động",
  "cong_cu": ".work/package.py::description_en() (OUT_DIR = Tap43_EN/xuat_ban)",
  "ngay": DATE,
  "prompt": None, "seed": None, "font": None,
  "dieu_khoan": "tài sản nội bộ kênh",
  "kiem_tra_thuong_mai": "đạt — trùng byte với Tap43_EN/description_EN.txt",
  "ghi_chu": "T10: file sinh tự động"},
 "02_SAN_XUAT/Ho_So_Toi_Pham/Tap43_JA/description_JA.txt": {
  "loai": "mô tả video (YouTube) bản tiếng Nhật — Tập 43 (viết lại theo mẫu Tập 37)",
  "cong_cu": "sinh bằng .work/package.py::description_ja() từ EPISODES['43'] (title/summary_ja/hashtags_ja/voice_credit trong .work/edition.py) + nguon_mo_ta_JA.txt; mốc chapter đo thật (00:23/07:19/16:13/23:31/31:28)",
  "ngay": DATE,
  "prompt": None, "seed": None, "font": None,
  "dieu_khoan": "tài sản nội bộ kênh",
  "kiem_tra_thuong_mai": "đạt — 2.981 ký tự (< 5000), tiêu đề 56 ký tự (< 100), không còn placeholder, 5 nguồn khớp 5 dòng ✅",
  "ghi_chu": "19/12/2026: bổ sung dòng credit Higgs (voice_credit) trước hashtag — hook mới trong package.py::description_ja(), chỉ chạy khi tập khai khoá voice_credit"},
 "02_SAN_XUAT/Ho_So_Toi_Pham/Tap43_JA/nguon_mo_ta_JA.txt": {
  "loai": "khối nguồn cho mô tả tiếng Nhật — Tập 43",
  "cong_cu": "soạn tay 19/12/2026 từ 4 nguồn đã kiểm chứng + đường dây 111",
  "ngay": DATE,
  "prompt": None, "seed": None, "font": None,
  "dieu_khoan": "tài sản nội bộ kênh",
  "kiem_tra_thuong_mai": "đạt — 5 URL, khớp 5 dòng ✅ của nguon_tham_khao_JA.md",
  "ghi_chu": "T13/T15: rút gọn 1 dòng tên nguồn + URL"},
 "02_SAN_XUAT/Ho_So_Toi_Pham/Tap43_JA/nguon_tham_khao_JA.md": {
  "loai": "bảng nguồn tham khảo & đối chiếu dữ kiện (bản tiếng Nhật)",
  "cong_cu": "điền tay 19/12/2026 — bảng 4 cột | 脚本内の事実 | 照合する内容 | 公式典拠 | ✅ |",
  "ngay": DATE,
  "prompt": None, "seed": None, "font": None,
  "dieu_khoan": "tài sản nội bộ kênh",
  "kiem_tra_thuong_mai": "đạt — 5 URL nguồn đã kiểm chứng",
  "ghi_chu": "không bịa nguồn (L2)"},
 "02_SAN_XUAT/Ho_So_Toi_Pham/Tap43_JA/xuat_ban/description.txt": {
  "loai": "mô tả video (YouTube) bản tiếng Nhật — Tập 43, bản sinh tự động",
  "cong_cu": ".work/package.py::description_ja() (OUT_DIR = Tap43_JA/xuat_ban)",
  "ngay": DATE,
  "prompt": None, "seed": None, "font": None,
  "dieu_khoan": "tài sản nội bộ kênh",
  "kiem_tra_thuong_mai": "đạt — trùng byte với Tap43_JA/description_JA.txt",
  "ghi_chu": "T10: file sinh tự động"},
 ".work/package.py": {
  "loai": "script sinh mô tả YouTube (dùng chung mọi tập) — bản vá 19/12/2026",
  "cong_cu": "vá tay bằng .work/_t43_patch_package.py + _t43_patch_package2.py + _t43_patch_package3.py (bản gốc: .work/_cu/t43_desc_20261219_0210/.work_package.py)",
  "ngay": DATE,
  "prompt": None, "seed": None, "font": None,
  "dieu_khoan": "Mã nội bộ dự án",
  "kiem_tra_thuong_mai": "đạt — hồi quy Tập 01 (VI/EN/JA): mô tả sinh ra TRƯỚC và SAU khi vá trùng byte (VI 6CF53257…, EN 014D0817…, JA 6368C739…)",
  "ghi_chu": "19/12/2026: (1) description_en() giữ khối 📚 SOURCES đã có nguồn thật trong CHU_CO_DINH_EN.md (chỉ ghi đè khi template còn placeholder); (2) description_ja() thêm hook voice_credit (dòng credit Higgs) — chỉ chạy khi tập khai khoá 'voice_credit'. EOL CRLF của file giữ nguyên."},
}

ORDER = ["file", "loai", "cong_cu", "ngay", "prompt", "seed", "font",
         "nguon_anh_tham_chieu", "kich_thuoc_goc", "dieu_khoan",
         "kiem_tra_thuong_mai", "ghi_chu"]

by_file = {}
for e in data:
    if not isinstance(e, dict) or "file" not in e:
        print("  (bỏ qua mục không có khoá 'file':", str(e)[:60], ")")
        continue
    by_file.setdefault(e.get("file"), []).append(e)

added, updated = [], []
for f, payload in NEW.items():
    if f in by_file:
        e = by_file[f][-1]
        e.update(payload)
        updated.append(f)
    else:
        data.append({"file": f, **payload})
        added.append(f)

# sắp lại thứ tự khoá theo thứ tự chuẩn của file
for e in data:
    if e.get("file") in NEW:
        e2 = {k: e[k] for k in ORDER if k in e}
        e2.update({k: v for k, v in e.items() if k not in e2})
        e.clear()
        e.update(e2)

out_txt = json.dumps(data, indent=1, ensure_ascii=False)  # file goc KHONG co newline cuoi
out = out_txt.replace("\n", "\r\n").encode("utf-8")
if bom:
    out = b"\xef\xbb\xbf" + out
P.write_bytes(out)
print("cập nhật:", len(updated), "| thêm mới:", len(added))
for f in updated:
    print("  ~ ", f)
for f in added:
    print("  + ", f)
print("file:", P.stat().st_size, "B · CRLF", out.count(b"\r\n"), "· LF thuần", out.count(b"\n") - out.count(b"\r\n"))
