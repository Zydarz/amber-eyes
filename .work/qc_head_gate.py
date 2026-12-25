#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cổng M3e + M3h + M3f (QUY_TAC_HIGGS_MAC.md) — kiểm ĐẦU CÂU và ĐUÔI CÂU của TỪNG FILE CÂU Higgs.
Dùng chung mọi tập × mọi ngôn ngữ (L8): KHÔNG viết cứng số tập; nhận --dir / --manifest / --lang
giống `qc_voice_sentence.py` và chạy ở cùng tầng (máy sinh TTS, trước khi trộn master).

    python3 .work/qc_head_gate.py --lang en --dir .work/audio_s_higgs_EN_t43 \
        --manifest .work/tts_manifest_EN_t43.json [--tail] [--cer-rows .work/higgs_cer_rows_EN_t43.json]

Vì sao cần: lỗi "đầu câu bị cắt" cho CER = 0 % và `qc_voice_sentence.py` = OK, vì Whisper tự
điền chỉnh từ bị cắt theo NGỮ CẢNH CẢ CÂU. Phép đo văn bản trên cả câu không bắt được.

M3e + M3h (đầu câu) — phép đo TẤT ĐỊNH, cục bộ, KHÔNG dùng connector (connector tự mâu thuẫn
giữa 2 lượt và bộ lọc an toàn chặn ~19 % câu):
  1. cắt CROP_SEC (2,5 s) đầu file, đệm PAD_SEC (0,7 s) im lặng phía trước (A15: Whisper VI cắt
     âm tiết đầu của file ngắn ⇒ nếu không đệm sẽ ra CUT giả) ⇒ Whisper chép nguyên văn đoạn crop (không có ngữ cảnh để "đoán bù");
  2. căn chỉnh mờ (difflib) đoạn chép vào kịch bản đã chuẩn hoá ⇒ offset = vị trí đoạn chép bắt đầu:
        offset 0..1 ⇒ OK · offset ≥ 2 ⇒ CUT (mất đầu câu, KỂ CẢ cắt đúng ranh giới từ "The moment" → "moment",
        lỗi M3h mà phép hỏi "âm đầu có bị cắt giữa từ không" trả lời OK)
        không căn chỉnh được ⇒ UNKNOWN (KHÔNG được coi là sạch; nghe tay hoặc đo lại)
  3. CUT ⇒ sinh lại variant khác. Lỗi ngẫu nhiên theo từng take, KHÔNG cố định một câu.

M3f (đuôi thừa, --tail) — ASR cả file, căn chỉnh KÝ TỰ trên chuỗi chuẩn hoá (đếm từ SAI cho JA:
Whisper tự chèn khoảng trắng ⇒ 46/240 cờ giả). Đuôi hyp không được kịch bản bao phủ ≥ 6 ký tự
(JA: 4) ⇒ EXTRA. `--cer-rows` dùng lại bản ASR sẵn có CHỈ KHI bản chép ghi đúng câu hiện tại
VÀ file ASR mới hơn audio (A14 cấm dùng ASR cũ); không thì chạy ASR mới.

Xuất <dir>/qc_head_gate.json + <dir>/regen_head_ids.txt (CUT + EXTRA). Exit 1 khi còn CUT/EXTRA.
UNKNOWN: in danh sách, exit 0 — nhưng KHÔNG được báo "sạch"; số câu OK/UNKNOWN luôn đi cùng KẾT QUẢ.
"""
import argparse
import difflib
import json
import re
import sys
import tempfile
import time
import wave
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

CROP_SEC = 2.5
PAD_SEC = 0.7             # A15: đệm im lặng TRƯỚC crop — Whisper VI cắt âm tiết đầu file ngắn ⇒ CUT giả
CUT_OFFSET = 2          # ký tự đã chuẩn hoá bị mất ở đầu ⇒ CUT
MIN_BLOCK = {"vi": 3, "en": 3, "ja": 2}
MIN_TAIL = {"vi": 6, "en": 6, "ja": 4}
LEAD_STRIP = " .…·-–—\"“”「"
# 15/12/2026 (người dùng chốt): VI KHÔNG đo CUT đầu câu bằng Whisper. Whisper base chép sai chữ đầu tiếng Việt
# (A15) ⇒ CUT giả ~75 % câu (T30–T40: 157–183 câu/tập), 3 vòng sinh lại ~3 giờ/tập mà vẫn còn 110–131 "lỗi";
# nghe 15 file T40 (kể cả nhóm bị chấm tệ nhất) đều đủ chữ. VI vẫn giữ M3b (có tiếng/câm), CER, đuôi EXTRA.
# Báo cáo: 90_LUU_TRU/BaoCao_ThuNghiem_CongDau_CTC_VI_20261215.md
# 24/12/2026 (người dùng duyệt): thay SKIP bằng 2 model. base báo CUT/UNKNOWN ⇒ hỏi lại CONFIRM_MODEL trên cùng crop;
# chỉ giữ cờ khi CẢ HAI cùng báo. Ngôn ngữ trong WARN_HEAD_LANGS: cờ hạ thành UNKNOWN (chỉ nghe).
# Thử nghiệm: 90_LUU_TRU/BaoCao_ThuNghiem_DauCau_GiongMau_20261224.md
CONFIRM_MODEL = "small"
WARN_HEAD_LANGS = set()   # 24/12/2026: người dùng nghe Tập 52 VI, xác nhận mất chữ thật ⇒ VI cũng là lỗi cứng


def load_mod(lang):
    import importlib  # noqa: PLC0415
    return importlib.import_module(f"{lang}_cer")


def sid_to_file(sid):
    a, rest = sid.split(".")
    b, k = rest.split("#")
    return f"s{a}_{b}_{int(k):02d}.wav"


def head_offset(mod, lang, ref, frag):
    """Vị trí (ký tự chuẩn hoá) trong kịch bản mà đoạn chép bắt đầu khớp; None = không căn chỉnh được."""
    a = mod.norm_ref(ref or "")
    b = mod.norm_hyp((frag or "").lstrip(LEAD_STRIP))
    if not a or not b:
        return None
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for i, _j, n in sm.get_matching_blocks():
        if n >= MIN_BLOCK[lang]:
            return i
    return None


def tail_extra(mod, lang, ref, hyp):
    """Số ký tự đuôi của hyp không được kịch bản bao phủ (0 = sạch)."""
    a, b = mod.norm_ref(ref or ""), mod.norm_hyp(hyp or "")
    if not a or not b:
        return 0
    ops = difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()
    extra = 0
    for tag, _i1, _i2, j1, j2 in reversed(ops):
        if tag == "equal":
            break
        extra += j2 - j1
    return extra if extra >= MIN_TAIL[lang] else 0


def head_verdict(off):
    return "UNKNOWN" if off is None else ("CUT" if off >= CUT_OFFSET else "OK")


def crop_head(src, dst):
    with wave.open(str(src), "rb") as w:
        sr, ch, sw = w.getframerate(), w.getnchannels(), w.getsampwidth()
        frames = w.readframes(int(sr * CROP_SEC))
    with wave.open(str(dst), "wb") as o:
        o.setnchannels(ch)
        o.setsampwidth(sw)
        o.setframerate(sr)
        o.writeframes(b"\x00" * (int(sr * PAD_SEC) * ch * sw) + frames)


def asr_text(model, path, lang):
    res = model.transcribe(str(path), language=lang, beam_size=1, without_timestamps=True)
    segs = res.get("segments", []) if isinstance(res, dict) else list(res)
    return " ".join((s.get("text", "") if isinstance(s, dict) else getattr(s, "text", "")).strip()
                    for s in segs).strip()


def reuse_rows(path, man_text, audio_dir, mod):
    """ASR cũ dùng lại được CHỈ khi (a) file ASR mới hơn mọi audio, (b) bản chép ghi đúng câu hiện tại (A14)."""
    if not path:
        return {}
    p = Path(path)
    if not p.exists():
        return {}
    newest_audio = max((f.stat().st_mtime for f in Path(audio_dir).glob("*.wav")), default=0)
    if p.stat().st_mtime < newest_audio:
        print(f"[cảnh báo] {p.name} CŨ hơn audio ⇒ bỏ qua, chạy ASR mới (A14)")
        return {}
    ok = {}
    for r in json.loads(p.read_text(encoding="utf-8")):
        if r.get("asr") and mod.norm_ref(r.get("text", "")) == mod.norm_ref(man_text.get(r["id"], "\0")):
            ok[r["id"]] = r["asr"]
    return ok


def selftest():
    """Kiểm logic đo trên ca đã biết (không cần audio / Whisper)."""
    en, ja, vi = load_mod("en"), load_mod("ja"), load_mod("vi")
    ref = "The moment he walked into the room, everything changed."
    cases = [
        ("en", en, ref, "The moment he walked", True),
        ("en", en, ref, "moment he walked into", False),       # M3h: cắt đúng ranh giới từ
        ("en", en, ref, "he walked into the room", False),
        ("vi", vi, "Hắn bước vào căn phòng tối.", "Hắn bước vào căn", True),
        ("vi", vi, "Hắn bước vào căn phòng tối.", "bước vào căn phòng", False),
    ]
    bad = 0
    for lang, mod, r, frag, want_ok in cases:
        off = head_offset(mod, lang, r, frag)
        ok = off is not None and off < CUT_OFFSET
        bad += ok != want_ok
        print(f"  {'OK ' if ok == want_ok else 'LỖI'} [{lang}] offset={off} frag={frag!r}")
    t_ok = tail_extra(en, "en", ref, "The moment he walked into the room, everything changed.")
    t_bad = tail_extra(en, "en", ref, "The moment he walked into the room, everything changed in tia nine")
    print(f"  {'OK ' if t_ok == 0 and t_bad >= 6 else 'LỖI'} [en] đuôi sạch={t_ok} đuôi thừa={t_bad}")
    bad += not (t_ok == 0 and t_bad >= 6)
    print("selftest:", "ĐẠT" if not bad else f"TRƯỢT ({bad} ca)")
    sys.exit(1 if bad else 0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", choices=["vi", "en", "ja"])
    ap.add_argument("--dir")
    ap.add_argument("--manifest", help="tts_manifest_*.json (id, role, text)")
    ap.add_argument("--tail", action="store_true", help="đo thêm M3f: đọc thừa ở đuôi (ASR cả file)")
    ap.add_argument("--cer-rows", help="higgs_cer_rows_*.json: dùng lại ASR cả file nếu còn mới và đúng câu")
    ap.add_argument("--ids", help="file danh sách mã câu — chỉ đo các câu này (vd sau khi sinh lại)")
    ap.add_argument("--asr-model", default="base")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest()
    if not (a.lang and a.dir and a.manifest):
        ap.error("cần --lang --dir --manifest (hoặc --selftest)")

    mod, d = load_mod(a.lang), Path(a.dir)
    man = json.loads(Path(a.manifest).read_text(encoding="utf-8"))
    man = man if isinstance(man, list) else man.get("items", [])
    text = {it["id"]: it.get("text", "") for it in man}
    only = {x.strip() for x in Path(a.ids).read_text(encoding="utf-8").splitlines() if x.strip()} if a.ids else None
    items = [it for it in man if only is None or it["id"] in only]

    try:
        import whisper_fast as whisper  # noqa: PLC0415
    except ImportError:
        import whisper  # noqa: PLC0415
    model = whisper.load_model(a.asr_model, device="cpu")
    cached = reuse_rows(a.cer_rows, text, d, mod) if a.tail else {}

    rows, t0, confirm = [], time.time(), None
    with tempfile.TemporaryDirectory(prefix="qc_head_") as tmp:
        for n, it in enumerate(items, 1):
            sid, p = it["id"], d / sid_to_file(it["id"])
            r = {"id": sid, "role": it.get("role"), "file": p.name}
            if not p.exists():
                r.update(verdict="CUT", why="thiếu file", offset=None)
                rows.append(r)
                continue
            crop = Path(tmp) / f"{sid}.wav"
            crop_head(p, crop)
            frag = asr_text(model, crop, a.lang)
            off = head_offset(mod, a.lang, it.get("text", ""), frag)
            verdict = head_verdict(off)
            if verdict != "OK" and a.asr_model != CONFIRM_MODEL:
                if confirm is None:
                    confirm = whisper.load_model(CONFIRM_MODEL, device="cpu")
                r.update(base_offset=off, base_frag=frag[:120])
                frag = asr_text(confirm, crop, a.lang)
                off = head_offset(mod, a.lang, it.get("text", ""), frag)
                verdict = head_verdict(off)
            if verdict == "CUT" and a.lang in WARN_HEAD_LANGS:
                verdict = "UNKNOWN"
                r["why"] = "nghi mất đầu câu (2 model cùng báo) — nghe tay"
            r.update(verdict=verdict, offset=off, frag=frag[:120], ref=it.get("text", "")[:120])
            if a.tail:
                hyp = cached.get(sid) or asr_text(model, p, a.lang)
                ex = tail_extra(mod, a.lang, it.get("text", ""), hyp)
                r.update(tail_extra=ex, asr_tail=hyp[-60:])
                if ex and verdict != "CUT":
                    r["verdict"] = "EXTRA"
            rows.append(r)
            if r["verdict"] in ("CUT", "EXTRA") or n % 40 == 0:
                print(f"  [{n}/{len(items)}] {sid:9} {r['verdict']:7} off={off} frag={frag[:40]!r}", flush=True)

    cnt = {v: sum(r["verdict"] == v for r in rows) for v in ("OK", "UNKNOWN", "CUT", "EXTRA")}
    bad = [r["id"] for r in rows if r["verdict"] in ("CUT", "EXTRA")]
    out = {"dir": str(d), "lang": a.lang, "crop_sec": CROP_SEC, "cut_offset": CUT_OFFSET,
           "head_check": f"whisper {a.asr_model}+{CONFIRM_MODEL}",
           "tail": a.tail, "counts": cnt, "items": rows}
    (d / "qc_head_gate.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    (d / "regen_head_ids.txt").write_text("\n".join(bad) + ("\n" if bad else ""), encoding="utf-8")
    print(f"{len(rows)} câu · {cnt} · {(time.time() - t0) / 60:.1f} phút")
    unk = [r["id"] for r in rows if r["verdict"] == "UNKNOWN"]
    if unk:
        print(f"  UNKNOWN (chưa chứng minh sạch — nghe tay hoặc đo lại): {', '.join(unk[:30])}"
              + (" …" if len(unk) > 30 else ""))
    print("KẾT QUẢ:", "ĐẠT" if not bad else f"TRƯỢT — sinh lại {len(bad)} câu (regen_head_ids.txt)",
          f"· OK {cnt['OK']}/{len(rows)}" + (f" · UNKNOWN {cnt['UNKNOWN']}" if cnt["UNKNOWN"] else ""))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
