# -*- coding: utf-8 -*-
"""Patch .work/edition.py cho Tap 36 (Quái Vật Florence).

Việc làm:
  1. XOÁ block '36' cũ (bản Kip Kinkel, dòng ~2178) — nó là DEAD CODE vì dict
     literal lấy khoá trùng ở lần xuất hiện SAU CÙNG (block ở ~2636 thắng).
     Giữ lại chỉ để gây rối.
  2. Bổ sung block '36' còn sống: intro EN, n_element đúng (4.04 = N2), title,
     act_titles, thumb, thumb_bg, need, hashtags, combo/inset/bg2/route_pins/
     flag_hold_shots (build_video3.py đọc THẲNG EP["flag_hold_shots"] -> KeyError).

Có backup vào .work/_cu/ truoc khi ghi (L5).
"""
import datetime
import os
import shutil
import sys

sys.stdout.reconfigure(encoding='utf-8')
WORK = 'D:/TEST/Gax/amber-eyes/.work'
EP = f'{WORK}/edition.py'

NEW_BLOCK = '''    "36": {
        "script": WORK / ("script_tap36_EN.json" if EN else ("script_tap36_JA.json" if JA else "script_tap36.json")),
        "dir": "Tap36_EN" if EN else ("Tap36_JA" if JA else "Tap36"),
        "plan": "KeHoach_Video_Tap36_EN.md" if EN else ("KeHoach_Video_Tap36_JA.md" if JA else "KeHoach_Video_Tap36.md"),
        "master": "Tap36_EN_master" if EN else ("Tap36_JA_master" if JA else "Tap36_master"),
        "srt": "Tap36_EN.srt" if EN else ("Tap36_JA.srt" if JA else "Tap36.srt"),
        # 07/12/2026 (Tập 36): EN dùng intro kênh EN. JA bị khoá cứng ở
        # edition.py:2762 => intro_kenh_JA_t36.mov (copy từ t35, cùng MD5).
        "intro": "intro_kenh_EN.mov" if EN else "intro_kenh.mov",
        # 07/12/2026: element N của Florence là 1.07 (N1) và 4.04 (N2) —
        # bản cũ ghi 4.05 (sai, 4.05 là vai C của Chuyên gia tâm lý).
        "n_element": {"1.07": "N1", "4.04": "N2"},
        "n1": ("NHÂN CHỨNG", "Thân nhân nạn nhân trẻ", "NHÂN CHỨNG"),
        "n2": ("NHÂN CHỨNG", "Giancarlo Lotti, kẻ đồng lõa", "NHÂN CHỨNG"),
        "case": "Quái Vật Florence (Ý, 1968–1985)",
        "acting": WORK / ("acting_tap36_EN.json" if EN else ("acting_tap36_JA.json" if JA else "acting_tap36.json")),
        "sfx_sheet": WORK / ("sfx_tap36_EN.json" if EN else ("sfx_tap36_JA.json" if JA else "sfx_tap36.json")),
        "mux_af": ("alimiter=limit=0.63:attack=5:release=50:level=disabled:latency=1" if (EN or JA) else
                   "alimiter=limit=0.7943:attack=5:release=50:level=disabled:latency=1"),
        "roles_en": {"H": ("HOST", "Your Narrator"), "D": ("INVESTIGATOR", "Florence Police Squad"),
                     "C": ("PSYCHOLOGIST", "Forensic & Clinical Psychology"),
                     "N1": ("WITNESS", "Bereaved Relative"), "N2": ("WITNESS", "Giancarlo Lotti")},
        "roles_ja": {"H": ("ホスト", "ナレーター"), "D": ("捜査官", "フィレンツェ警察"),
                     "C": ("心理学者", "犯罪心理学・臨床心理学"),
                     "N1": ("目撃者", "遺族"), "N2": ("目撃者", "ジャンカルロ・ロッティ")},
        "summary": ("1.02#1", "1.02#2", "1.04#1"),
        "act1_cue": "1.06#1",
        "bed": {1: "bgm_piano_minimal.mp3", 2: "bgm_ambient_deep.mp3",
                3: "bgm_sub_drone.mp3", 4: "bgm_cello_sad.mp3", 5: "bgm_piano_warm.mp3"},
        "sfx_cues": [],
        "click_cues": [],
        "cast": None,
        # 07/12/2026 (Tập 36): build_video3.py đọc THẲNG EP["flag_hold_shots"]
        # (không .get) nên thiếu là KeyError lúc render — phải khai báo đủ.
        "combo": {}, "inset": {}, "bg2": {},
        "flag_hold_shots": (),
        "route_pins": {},
        # H11: nền thumbnail phải của đúng tập 36 (Tuscany 1968-1985).
        "thumb_bg": "t36_a1_01_tuscany_rolling_hills_golden_sunset",
        "thumb": (("MONSTER OF FLORENCE", "TUSCANY 1968-1985") if EN else
                  ("フィレンツェの怪物", "トスカーナ 1968-1985") if JA else
                  ("QUÁI VẬT FLORENCE", "TUSCANY 1968–1985")),
        "title": ("The Monster of Florence — The Tuscan Hills Nightmare & Behavioral Geographic Profiling" if EN else
                  "フィレンツェの怪物事件 — トスカーナの丘の悪夢と行動地理的プロファイリング" if JA else
                  "Hồ Sơ Quái Vật Florence — Cơn Ác Mộng Đồi Tuscany & Giải Mã Tâm Lý Địa Lý Hành Vi"),
        "act_titles": (
            {1: "Act 1 · The Phantom on the Tuscan Hills & the First Alarm",
             2: "Act 2 · The Moonless-Night Psychological Signature & the Voyeuristic Underworld",
             3: "Act 3 · The Psychological Duel & the Collapse of the Narcissist",
             4: "Act 4 · The Snack Buddies & the Remorse Mechanism of the Accomplice",
             5: "Act 5 · Generational Trauma & the Red Alert Survival Lessons"}
            if EN else
            {1: "第1幕 · トスカーナの丘の亡霊と最初の警鐘",
             2: "第2幕 · 新月の夜の心理的シグネチャーと覗き魔の暗部",
             3: "第3幕 · 心理戦の法廷と自己愛の崩壊",
             4: "第4幕 · おやつ仲間たちと共犯者の後悔メカニズム",
             5: "第5幕 · 世代を超えた傷痕とレッドアラートの生存則"}
            if JA else
            {1: "Hồi 1 · Bóng ma trên đồi Tuscany & tiếng chuông báo động đầu tiên",
             2: "Hồi 2 · Chữ ký tâm lý đêm không trăng & thế giới ngầm rình mò",
             3: "Hồi 3 · Cuộc đấu trí tâm lý & sự sụp đổ của kẻ ái kỷ",
             4: "Hồi 4 · Những người bạn ăn nhẹ & cơ chế hối hận của kẻ đồng lõa",
             5: "Hồi 5 · Nỗi đau thế hệ & những bài học cảnh báo đỏ sinh tồn"}),
        "need": [],
        "hashtags": "#AmberEyes #TrueCrime #MonsterOfFlorence #Tuscany #TamLyToiPham #HoSoToiPham #CriminalPsychology #Italy",
    },
'''

DEAD_NOTE = """    # 07/12/2026 (Tập 36): block '36' bản Kip Kinkel ở đây đã bị XOÁ — nó là
    # DEAD CODE (dict literal lấy khoá trùng ở lần xuất hiện SAU CÙNG; block
    # '36' còn sống nằm ở cuối EPISODES). Tập 36 chính thức = "Quái Vật Florence".
"""


def main():
    src = open(EP, encoding='utf-8').read()
    ts = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
    bdir = f'{WORK}/_cu/edition_py_t36_{ts}'
    os.makedirs(bdir, exist_ok=True)
    shutil.copy2(EP, os.path.join(bdir, 'edition.py'))
    print('backup ->', bdir)

    lines = src.splitlines(keepends=True)

    # --- 1. xoa block '36' dead (single-quote) ---
    start = None
    for i, l in enumerate(lines):
        if l.strip() == "'36': {":
            start = i
            break
    if start is None:
        raise SystemExit('khong tim thay block dead 36')
    end = None
    for j in range(start + 1, len(lines)):
        if lines[j].rstrip() == '    },':
            end = j
            break
    print(f'xoa block dead 36: dong {start+1}..{end+1}')
    new_lines = lines[:start] + [DEAD_NOTE] + lines[end + 1:]

    # --- 2. thay block '36' song ---
    txt = ''.join(new_lines)
    a = txt.index('    "36": {')
    b = txt.index('\n    },\n', a) + len('\n    },\n')
    old = txt[a:b]
    print(f'thay block 36 song ({len(old)} chars)')
    txt = txt[:a] + NEW_BLOCK + txt[b:]

    with open(EP, 'w', encoding='utf-8', newline='\n') as f:
        f.write(txt)
    print('wrote', EP, os.path.getsize(EP), 'bytes')


if __name__ == '__main__':
    main()
