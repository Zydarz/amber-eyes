# -*- coding: utf-8 -*-
"""Sinh bản sao CỔNG QC cuối video cho Tập 43 có hỗ trợ --lang (KHÔNG sửa file gốc
qc_video_t04.py — L9: sửa script dùng chung => phải kiểm hồi quy Tập 01).

Bản sao giữ nguyên toàn bộ quy tắc kiểm (A–G); chỉ đổi:
  • nhận --lang vi|en|ja và đặt AE_LANG trước khi import edition
  • thư mục/máy master, file cuối, SRT lấy theo ED.OUT_DIR/ED.MASTER/ED.SRT (đúng ngôn ngữ)

    py -3 .work/_t43_qc_video.py --ep 43 --lang vi
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "qc_video_t04.py"
DST = HERE / "_t43_qc_video.py"

s = SRC.read_text(encoding="utf-8")

old_paths = '''    out = ROOT / "02_SAN_XUAT" / "Ho_So_Toi_Pham" / f"Tap{ep}" / "xuat_ban"
    master = out / f"Tap{ep}_master.mp3"
    final = out / f"Tap{ep}_master.mp4"
    picture = ED.w("video3") / "picture.mp4"
    tl_p = ED.w("timeline_s.json")
    shots_p = ED.w("shots.json")
    srt = out / f"Tap{ep}.srt"
    thumb = out / "thumbnail.png"
'''
new_paths = '''    out = ED.OUT_DIR
    master = out / f"{ED.MASTER}.mp3"
    final = out / f"{ED.MASTER}.mp4"
    picture = ED.w("video3") / "picture.mp4"
    tl_p = ED.w("timeline_s.json")
    shots_p = ED.w("shots.json")
    srt = out / ED.SRT
    thumb = out / "thumbnail.png"
'''
assert old_paths in s, "khong khop khoi duong dan (qc_video_t04.py da doi)"
s = s.replace(old_paths, new_paths)

old_arg = '''    ap.add_argument("--ep", default="04")
    a = ap.parse_args()
    ep = a.ep
    sys.path.insert(0, str(WORK))
    import edition as ED
'''
new_arg = '''    ap.add_argument("--ep", default="04")
    ap.add_argument("--lang", default="vi", choices=["vi", "en", "ja", "ko"])
    a = ap.parse_args()
    ep = a.ep
    os.environ["AE_EP"] = ep
    os.environ["AE_LANG"] = a.lang
    os.environ["PYTHONIOENCODING"] = "utf-8"
    sys.path.insert(0, str(WORK))
    import edition as ED
'''
assert old_arg in s, "khong khop khoi doi so (qc_video_t04.py da doi)"
s = s.replace(old_arg, new_arg)

if "\nimport os\n" not in s:
    s = s.replace("\nimport json\n", "\nimport json\nimport os\n", 1)

# ten file tam cua cung gia (theo lang) de khong ghi de nhau
s = s.replace('png = WORK / f"_qc_endcard_{ep}.png"',
              'png = WORK / f"_qc_endcard_{ep}_{a.lang}.png"')
s = s.replace('png2 = WORK / f"_qc_endcard_{ep}_cuoi.png"',
              'png2 = WORK / f"_qc_endcard_{ep}_{a.lang}_cuoi.png"')

header = ('# -*- coding: utf-8 -*-\n'
          '# BẢN SAO của .work/qc_video_t04.py — thêm --lang (Tập 43).\n'
          '# Giữ nguyên mọi quy tắc kiểm A–G; KHÔNG sửa file gốc (L9).\n'
          '# Sinh bởi .work/_make_qc_video_copy.py\n\n')
if not s.startswith("# -*- coding"):
    s = header + s

DST.write_text(s, encoding="utf-8", newline="")
print("da sinh", DST.name, DST.stat().st_size, "bytes")
