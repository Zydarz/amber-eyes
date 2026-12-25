from pathlib import Path
p = Path(__file__).with_name("edition.py")
s = p.read_bytes().decode("utf-8"); nl = '\r\n' if '\r\n' in s else '\n'
assert '"50": {' not in s
i = s.index('    "49": {'); end = nl + '    },' + nl; j = s.index(end, i) + len(end)
b = s[i:j].replace("\r\n", "\n").replace("tap49", "tap50").replace("Tap49", "Tap50")
body = b[b.index('        "script":'):b.index('        "title":')]
head = ('    "50": {\n        # Hồ Sơ Joanna Dennehy — kịch bản 01_KICH_BAN/Ho_So_Toi_Pham/Tap50/ (240 câu, đồng bộ lời đọc trên Mac)\n'
        '        # Audio dựng ở máy khác — timeline dựng bằng .work/_t50_build_timeline.py (A11 #212/#213).\n')
new = '''        "title": "Joanna Dennehy — 3 mạng người trong 10 ngày, để xem mình lạnh đến đâu",
        "case": "Joanna Dennehy",
        "roles_en": {"H": ("HOST", "Your Narrator"), "D": ("INVESTIGATOR", "Joanna Dennehy Case File"),
                     "C": ("PSYCHOLOGIST", "Criminal Psychology"),
                     "N1": ("ACQUAINTANCE", "Illustrative reenactment"), "N2": ("ACCOMPLICE", "Illustrative reenactment")},
        "thumb_bg": "t50_a1_21_woman_silhouette_far_fenland",
        "thumb": (["3 MURDERS", "10 DAYS", "WHY?"] if EN else
                  ["デネヒー事件", "10日間で3人", "なぜ？"] if JA else
                  ["3 MẠNG NGƯỜI", "10 NGÀY", "VÌ SAO?"]),
        "summary": ["1.02#1", "1.02#2"],
        "n_element": {"1.07": "N1", "4.05": "N2"},
        "cast": None,
        "act1_cue": "1.02",
        "silence_cue": "1.05",
        "click_cues": ("1.02", "4.02"),
        "act_titles": {
            1: "Hồi 1 · Vùng đầm lầy Fens và người phụ nữ không ai đề phòng",
            2: "Hồi 2 · Chân dung Joanna Dennehy: khi bạo lực gây nghiện",
            3: "Hồi 3 · Hereford: những người lạ dắt chó đi dạo",
            4: "Hồi 4 · Trước tòa: ai hối hận, ai chỉ sợ án",
            5: "Hồi 5 · Bản án trọn đời và 3 cảnh báo đỏ",
        },
        "bed": {1: "bgm_cello_sad.mp3", 2: "bgm_ambient_deep.mp3",
                3: "bgm_ambient_deep.mp3", 4: "bgm_cello_sad.mp3", 5: "bgm_piano_warm.mp3"},
        "n1": ("NGƯỜI QUEN", "Tái hiện minh hoạ", "TÁI HIỆN"),
        "n2": ("ĐỒNG PHẠM", "Tái hiện minh hoạ", "TÁI HIỆN"),
        "hashtags": "#TrueCrime #JoannaDennehy #Peterborough #CriminalPsychology #TamLyToiPham #AmberEyes",
    },
'''
p.write_bytes((s[:j] + (head + body + new).replace("\n", nl) + s[j:]).encode("utf-8"))
