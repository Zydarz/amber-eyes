#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tính lại timeline Tập 32 từ file TTS từng câu (giống hệt build_audio3.py) để
kiểm tra xem audio master 12/12 có được trộn từ bộ TTS nào."""
import json
import sys
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

INTRO = 22.41
FIRST_VOICE = 23.0
GAP_SENT, GAP_Q, GAP_SPEAKER, GAP_ACT, MAX_PAUSE = 0.35, 0.60, 0.70, 2.0, 2.5


def dur(p):
    with wave.open(str(p)) as w:
        return w.getnframes() / w.getframerate()


def layout(script, man, durations, pause_after, en=False):
    t = FIRST_VOICE
    items, markers = [], [{"type": "INTRO", "start": 0.0, "end": INTRO}]
    acts, cur_act, pending = {}, None, None
    for e in script:
        act = e["act"]
        if cur_act is not None and act != cur_act:
            markers.append({"type": "ACT", "act": act, "start": round(t, 3), "end": round(t + GAP_ACT, 3)})
            t += GAP_ACT
            pending = None
        if act not in acts:
            acts[act] = [t, t]
        cur_act = act
        if e["kind"] == "NGHI":
            sec = min(e["sec"], MAX_PAUSE)
            markers.append({"type": "NGHI", "id": e["id"], "start": round(t, 3), "end": round(t + sec, 3)})
            t += sec
            pending = None
        elif e["kind"] in ("SFX", "BGM"):
            markers.append({"type": e["kind"], "id": e["id"], "at": round(t, 3)})
        else:
            role = man[e["sentences"][0]["id"]]["role"]
            if pending:
                g = GAP_SPEAKER if pending[0] != role else GAP_SENT
                if pending[1].rstrip("”\" ").endswith("?"):
                    g = max(g, GAP_Q)
                t += g
            for k, s in enumerate(e["sentences"]):
                d = durations[s["id"]]
                items.append({"id": s["id"], "element": e["id"], "act": act, "role": role,
                              "start": round(t, 3), "end": round(t + d, 3), "text": man[s["id"]]["display"]})
                t += d
                t += pause_after.get(s["id"], 0.0)
                if k < len(e["sentences"]) - 1:
                    t += GAP_Q if s["text"].rstrip("”\" ").endswith("?") else GAP_SENT
                    if en and man[s["id"]]["emotion"] in ("sad", "fearful"):
                        t += 0.2
            pending = (role, e["sentences"][-1]["text"])
        acts[act][1] = t
    end_voice = t
    return items, markers, acts, end_voice, end_voice + 9.0


def main():
    script = json.loads((ROOT / ".work/script_tap32.json").read_text(encoding="utf-8"))
    man = {m["id"]: m for m in json.loads((ROOT / ".work/tts_manifest_t32.json").read_text(encoding="utf-8"))}
    act = json.loads((ROOT / ".work/acting_tap32.json").read_text(encoding="utf-8"))
    pause = act.get("_pause_after", {})
    print(f"acting_tap32.json: {len(pause)} mục _pause_after")
    d = ROOT / ".work/kaggle_voxcpm_t32/out_full_vi/out/vi_ultimate"
    durs = {}
    miss = []
    for sid in man:
        a, k = sid.split("#")
        act_no, el = a.split(".")
        p = d / f"{act_no}_{el}_{int(k)}.wav"
        if p.exists():
            durs[sid] = dur(p)
        else:
            miss.append(sid)
    print(f"VoxCPM2 VI: có {len(durs)}/240 file (thiếu {len(miss)})")
    if miss:
        print("   thiếu:", miss[:6])
        return
    items, markers, acts, ev, total = layout(script, man, durs, pause)
    print(f"→ tổng {total:.2f}s · lời cuối {ev:.2f}s · {len(items)} câu")
    print(f"   mp3 hiện tại: 2121.68s")
    # timeline cũ trên đĩa
    old = json.loads((ROOT / ".work/timeline_s_t32.json").read_text(encoding="utf-8"))
    print(f"   timeline cũ:  {old['total']}s")
    # so từng câu
    oldi = {i["id"]: i for i in old["items"]}
    diffs = []
    for it in items:
        o = oldi.get(it["id"])
        if o:
            diffs.append(it["start"] - o["start"])
    if diffs:
        print(f"   Δ start so với timeline cũ: đầu {diffs[0]:+.2f}s · cuối {diffs[-1]:+.2f}s · max {max(diffs):+.2f}")


if __name__ == "__main__":
    main()
