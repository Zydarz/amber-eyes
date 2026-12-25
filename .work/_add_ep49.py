from pathlib import Path
p = Path(__file__).with_name("edition.py")
s = p.read_bytes().decode("utf-8"); nl = '\r\n' if '\r\n' in s else '\n'
assert '"49": {' not in s
i = s.index('    "48": {'); end = nl + '    },' + nl; j = s.index(end, i) + len(end)
b = s[i:j].replace("\r\n", "\n").replace('"48": {', '"49": {').replace("tap48", "tap49").replace("Tap48", "Tap49")
head = ('    "49": {\n        # Hồ Sơ Charles Sobhraj — kịch bản 01_KICH_BAN/Ho_So_Toi_Pham/Tap49/ (đồng bộ 245 câu với bản đọc trên Mac)\n'
        '        # Audio dựng ở máy khác — timeline dựng bằng .work/_t49_build_timeline.py (A11 #212/#213).\n')
body = b[b.index('        "script":'):b.index('        "title":')]
new = '''        "title": "Hồ Sơ Charles Sobhraj — Bóng Ma Tuyến Đường Hippie Trail & Bậc Thầy Thao Túng",
        "case": "Charles Sobhraj",
        "roles_en": {"H": ("HOST", "Your Narrator"), "D": ("INVESTIGATOR", "Charles Sobhraj Case File"),
                     "C": ("PSYCHOLOGIST", "Criminal Psychology"),
                     "N1": ("NEIGHBOR", "Illustrative reenactment"), "N2": ("TRAVELLER", "Illustrative reenactment")},
        "thumb_bg": "t49_a1_01_hippie_wave_backpackers_sunrise_road",
        "thumb": (["THE SERPENT", "HIPPIE TRAIL", "1970s"] if EN else
                  ["ソブラジ事件", "ヒッピー・トレイル", "操りの達人"] if JA else
                  ["VỤ SOBHRAJ", "HIPPIE TRAIL", "BẬC THAO TÚNG"]),
        "summary": ["1.02#1", "1.02#2"],
        "n_element": {"1.08": "N2", "2.09": "N1"},
        "cast": None,
        "act1_cue": "1.02",
        "silence_cue": "1.04",
        "click_cues": ("1.02", "4.02"),
        "act_titles": {
            1: "Hồi 1 · Con đường mộng mơ & Bẫy mồi trên Hippie Trail",
            2: "Hồi 2 · Vỏ bọc hoàn hảo & Nghệ thuật thao túng",
            3: "Hồi 3 · Cuộc đấu trí và tấm hồ sơ định mệnh",
            4: "Hồi 4 · Vượt ngục, né dẫn độ & Bản án tại Nepal",
            5: "Hồi 5 · Hệ thống tự bào chữa & Cảnh báo đỏ",
        },
        "bed": {1: "bgm_ambient_deep.mp3", 2: "bgm_piano_minimal.mp3",
                3: "bgm_ambient_deep.mp3", 4: "bgm_cello_sad.mp3", 5: "bgm_piano_warm.mp3"},
        "n1": ("HÀNG XÓM", "Tái hiện minh hoạ", "TÁI HIỆN"),
        "n2": ("DU KHÁCH", "Tái hiện minh hoạ", "TÁI HIỆN"),
        "hashtags": "#TrueCrime #CharlesSobhraj #HippieTrail #CriminalPsychology #TamLyToiPham #AmberEyes",
    },
'''
b = head + body + new
p.write_bytes((s[:j] + b.replace("\n", nl) + s[j:]).encode("utf-8"))
