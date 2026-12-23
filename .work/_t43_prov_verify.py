import json
from pathlib import Path

P = Path(r"D:/TEST/Gax/amber-eyes/provenance.json")
BK = Path(r"D:/TEST/Gax/amber-eyes/.work/_cu/t43_desc_20261219_0210/provenance_pre_t43_desc_20261219.json")

new = json.loads(P.read_text(encoding="utf-8"))
old = json.loads(BK.read_text(encoding="utf-8"))
print("số mục: cũ", len(old), "→ mới", len(new))
print("JSON hợp lệ: OK")

old_by = {}
for e in old:
    old_by.setdefault(e.get("file"), []).append(e)

changed, added = [], []
for e in new:
    f = e.get("file")
    if f not in old_by:
        added.append(f)
    elif e not in old_by[f]:
        changed.append(f)
print("mục mới:", len(added))
for f in added:
    print("  +", f)
print("mục thay đổi nội dung:", len(changed))
for f in changed:
    print("  ~", f)

# thêm 2 file sinh tự động còn sót (EN/JA xuat_ban/mo_ta.txt)
EXTRA = {
 "02_SAN_XUAT/Ho_So_Toi_Pham/Tap43_EN/xuat_ban/mo_ta.txt": {
  "loai": "mô tả video (YouTube) bản tiếng Anh — Tập 43, bản sinh tự động (bản sao description.txt)",
  "cong_cu": ".work/package.py::description_en() (OUT_DIR = Tap43_EN/xuat_ban)",
  "ngay": "2026-12-19",
  "prompt": None, "seed": None, "font": None,
  "dieu_khoan": "tài sản nội bộ kênh",
  "kiem_tra_thuong_mai": "đạt — trùng byte với Tap43_EN/xuat_ban/description.txt",
  "ghi_chu": "T10: file sinh tự động"},
 "02_SAN_XUAT/Ho_So_Toi_Pham/Tap43_JA/xuat_ban/mo_ta.txt": {
  "loai": "mô tả video (YouTube) bản tiếng Nhật — Tập 43, bản sinh tự động (bản sao description.txt)",
  "cong_cu": ".work/package.py::description_ja() (OUT_DIR = Tap43_JA/xuat_ban)",
  "ngay": "2026-12-19",
  "prompt": None, "seed": None, "font": None,
  "dieu_khoan": "tài sản nội bộ kênh",
  "kiem_tra_thuong_mai": "đạt — trùng byte với Tap43_JA/xuat_ban/description.txt",
  "ghi_chu": "T10: file sinh tự động"},
}
present = {e.get("file") for e in new}
todo = {f: v for f, v in EXTRA.items() if f not in present}
if todo:
    new.extend(todo.values())
    print("thêm mục:", list(todo))
    txt = json.dumps(new, indent=1, ensure_ascii=False)
    P.write_bytes(txt.replace("\n", "\r\n").encode("utf-8"))
    print("ghi lại provenance.json ·", P.stat().st_size, "B")
else:
    print("không cần thêm mục nào")
