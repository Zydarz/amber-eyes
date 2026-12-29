"""Tập 54 VI: bản NGHE THỬ chỉ giọng + tiếng phòng (26/12/2026, người dùng duyệt).
Giữ intro bgm_music_box, tiếng bấm máy, tiếng động ngắn. Bỏ mọi nhạc và nền môi trường sau intro.
Không ghi đè master, timeline, stems. Chạy: AE_EP=54 python3 .work/_mix_sach_t54.py"""
import json, re, subprocess
import numpy as np
import build_audio3 as B
import edition as ED
assert ED.EP["case"] == "DieuAiThanh" and not (ED.EN or ED.JA)
SR, W = B.SR, B.WORK
J = json.loads(ED.w("timeline_s.json").read_text(encoding="utf-8")); items = J["items"]
man = {m["id"]: m for m in json.loads(ED.w("tts_manifest.json").read_text(encoding="utf-8"))}
N = int(J["total"] * SR); voice = np.zeros(N, np.float32)
for it in items:
    x = B.load((W / "audio_s_higgs_t54" / man[it["id"]]["file"]).with_suffix(".wav"))
    assert abs(len(x) / SR - (it["end"] - it["start"])) < 0.05, it["id"]     # giọng phải khớp timeline
    B.place(voice, x, it["start"])
v = B.rms(voice); lv = lambda x, d: x * (v / B.rms(x)) * B.db(d)
mus = np.zeros(N, np.float32); B.place(mus, lv(B.load(B.BGM / "bgm_music_box.mp3"), -4), 0.0)
a = int(B.INTRO * SR); room = lv(B.loop_to(B.room_tone(lo=90.0, hi=450.0), N - a, xf=2.0), -36)
f = int(.15 * SR); room[:f] *= np.linspace(0, 1, f); f = int(2 * SR); room[-f:] *= np.linspace(1, 0, f); mus[a:] += room
sfx = np.zeros(N, np.float32); c = lv(B.click(), -6)
for cid in ED.EP["click_cues"]:
    t = next((m["at"] for m in J["markers"] if m.get("id") == cid and "at" in m), None)
    if t is None: t = next(i["start"] for i in items if i["element"] == cid)
    B.place(sfx, c, t - .30)
B.place(sfx, c, items[-1]["end"] + .8)
sheet = json.loads(ED.EP["sfx_sheet"].read_text(encoding="utf-8")); sheet["ambience"] = []
mix = (voice + mus + sfx)[:, None] + B.place_sheet(sheet, items, J["markers"], np.zeros(N, np.float32), v, N)
p = np.abs(mix).max(); mix *= min(1, .98 / p)
D = ED.OUT_DIR.parent / "nghe_duyet" / "thu_sach"; D.mkdir(parents=True, exist_ok=True)
raw = D / "_raw.wav"; B.write_wav(raw, mix); L = "loudnorm=I=-16:TP=-2.0:LRA=11"
r = subprocess.run([str(B.FF), "-hide_banner", "-i", str(raw), "-af", L + ":print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
m = json.loads(r[r.rfind("{"):r.rfind("}") + 1])
af = f"{L}:linear=true:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']},aresample=48000"
out = D / "Tap54_THU_chi_giong_va_tieng_phong.mp3"
subprocess.run([str(B.FF), "-y", "-v", "error", "-i", str(raw), "-af", af, "-ac", "2", "-c:a", "libmp3lame", "-b:a", "192k", str(out)], check=True)
raw.unlink(); print(out)
