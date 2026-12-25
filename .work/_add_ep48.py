import re
from pathlib import Path
p = Path(__file__).with_name("edition.py")
s = p.read_bytes().decode("utf-8")
assert '"48": {' not in s
i = s.index('    "47": {'); nl = '\r\n' if '\r\n' in s else '\n'; end = nl + '    },' + nl; j = s.index(end, i) + len(end)
b = s[i:j].replace("\r\n", "\n")
b = b.replace('"47": {', '"48": {').replace("tap47", "tap48").replace("Tap47", "Tap48")
head = b[:b.index('        "script":')]
b = ('    "48": {\n        # Hồ Sơ David Bain (New Zealand) — kịch bản 01_KICH_BAN/Ho_So_Toi_Pham/Tap48/kichban_tap48_19112026.md\n'
     '        # Audio dựng ở máy khác — timeline dựng bằng .work/_t48_build_timeline.py (A11 #212).\n' + b[b.index('        "script":'):])
def rep(a, z):
    global b
    x = b.index(a); y = b.index(z)
    return x, y
new = '''        "title": "Hồ Sơ David Bain — Giai Điệu Buổi Bình Minh Đẫm Máu & Cuộc Chiến Pháp Đình Lịch Sử",
        "case": "DavidBain",
        "thumb_bg": "THUMB",
        "thumb": (["THE BAIN FILE", "DUNEDIN, NEW ZEALAND", "A HISTORIC TRIAL"] if EN else
                  ["ベイン事件", "ニュージーランド・ダニーデン", "歴史的裁判"] if JA else
                  ["HỒ SƠ DAVID BAIN", "DUNEDIN · NEW ZEALAND", "CUỘC CHIẾN PHÁP ĐÌNH"]),
        "n_element": {"1.05": "N1", "2.06": "N1", "4.05": "N1"},
        "cast": None,
        "act1_cue": "1.02",
        "silence_cue": "1.04",
        "click_cues": ("1.02", "4.02"),
        "act_titles": {
            1: "Hồi 1 · Khởi nguồn cơn ác mộng & Tiếng chuông báo động",
            2: "Hồi 2 · Vỏ bọc ngụy trang & Dấu vết hành vi ngầm",
            3: "Hồi 3 · Cuộc đấu trí trong phòng thẩm vấn",
            4: "Hồi 4 · Khoa học hình sự & Ánh sáng công lý",
            5: "Hồi 5 · Bản án cuối cùng & Bài học cảnh báo đỏ",
        },
        "bed": {1: "bgm_ambient_deep.mp3", 2: "bgm_piano_minimal.mp3",
                3: "bgm_ambient_deep.mp3", 4: "bgm_cello_sad.mp3", 5: "bgm_piano_warm.mp3"},
        "n1": ("NGƯỜI BÌNH THƯỜNG", "Tái hiện minh hoạ", "TÁI HIỆN"),
        "n2": ("NGƯỜI BÌNH THƯỜNG", "Tái hiện minh hoạ", "TÁI HIỆN"),
        "hashtags": "#TrueCrime #NewZealand #CriminalPsychology #TamLyToiPham #AmberEyes #HoSoVuAn",
    },
'''
import json
bg = json.load(open(p.with_name("bg_jobs_tap48.json"), encoding="utf-8"))
jobs = bg if isinstance(bg, list) else bg.get("jobs", bg)
first = jobs[0]["name"] if isinstance(jobs, list) else next(iter(jobs))
b = b[:b.index('        "title":')] + new.replace("THUMB", first)
if "\r\n" in s:
    b = b.replace("\n", "\r\n")
p.write_bytes((s[:j] + b + s[j:]).encode("utf-8"))
print("thumb_bg", first)
