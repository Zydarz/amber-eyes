#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bộ điều phối SINH + QC audio Higgs (Mac) — chạy MỘT lệnh, không cần AI ngồi canh.

    python3 .work/run_audio_qc.py --ep 43 --lang en                # chạy / chạy tiếp từ chỗ dừng
    python3 .work/run_audio_qc.py --ep 43 --lang en --dry-run      # chỉ in kế hoạch lệnh
    python3 .work/run_audio_qc.py --ep 43 --lang vi --rounds 3 --notify
    python3 .work/run_audio_qc.py --selftest                       # kiểm logic chọn take

Xem trạng thái lúc đang chạy (không cần AI): .work/logs/run_audio_qc_<TAG>.status.json
Log đầy đủ: .work/logs/run_audio_qc_<TAG>_<thời điểm>.log

ĐIỀU KIỆN: script sinh của tập `.work/generate_higgs_prod_tXX.py` phải có `--phase`
(gen|asr|utmos|finalize) như Tập 42/43. Script kiểu cũ (một lèo) ⇒ DỪNG ngay, báo rõ.

LUỒNG (mỗi bước là một tiến trình riêng ⇒ M2: không nạp Higgs + Whisper + UTMOS cùng lúc):
  0. G9    qc_voice_distance --pre    hai vai nói liền nhau phải cách ≥ 4 nửa cung (đo trên bản Higgs đọc).
           Giọng chưa có số đo ⇒ đọc thử 12 câu/vai (đạt thì dùng lại). TRƯỢT ⇒ DỪNG trước khi sinh cả tập (exit 1).
           Người dùng chấp nhận hai giọng gần nhau (L4) ⇒ chạy lại với --accept-g9 "lý do".
  1. gen   v0                         → .work/audio_s_higgs{SUF}_tXX/
  2. M3b   qc_voice_sentence --fix --asr
  3. ASR   pha asr (CER từng câu)     → higgs_cer_rows_<TAG>.json
  4. ĐẦU   qc_head_gate --tail        (M3e/M3h/M3f, dùng lại ASR bước 3)
  5. VÒNG  r = 1..--rounds, khi còn câu lỗi:
           gen --regen <câu lỗi> --variant N --out-dir …_varN   (N = số var kế tiếp, không ghi đè var cũ)
           M3b + ASR + ĐẦU trên thư mục take
           CHỌN TAKE (làm tại đây, KHÔNG dùng pha pick của tập — pha đó không xét đầu câu):
             · take hợp lệ = M3b ≠ REGEN  VÀ  đầu câu = OK (UNKNOWN không được tính là sạch)
             · câu gốc lỗi CỨNG (M3b REGEN / đầu CUT / đuôi EXTRA) ⇒ nhận take hợp lệ
             · câu gốc chỉ CER cao ⇒ nhận take hợp lệ VÀ CER thấp hơn
             · bản gốc bị thay được sao lưu sang …/_truoc_doi_take/vongR/ (L5)
  6. A16   qc_voice_sentence --fix --asr trên BỘ FILE CUỐI
     G9    qc_voice_distance trên BỘ FILE CUỐI; trượt mà chưa được chấp nhận ⇒ exit 1
  7. utmos, finalize (timeline + srt + build_audio3 + master + CanNghe) của script tập

LỖI CỨNG = M3b REGEN · đầu câu CUT · đuôi EXTRA ⇒ còn sau mọi vòng thì exit 1, liệt kê đích danh.
LỖI MỀM = CER > ngưỡng (VI/JA 15 %, EN 2 %) ⇒ vẫn sinh lại, nhưng CER VI/JA là cận trên (A15) nên
           còn lại thì chỉ đưa vào danh sách nghe, KHÔNG làm trượt.
UNKNOWN đầu câu ⇒ danh sách "cần nghe tay" (không bao giờ báo là sạch).

AN TOÀN VẬN HÀNH (L11, T3):
  · watchdog: tiến trình con im lặng > --stall-min phút (mặc định 30) ⇒ kill, thử lại 1 lần, rồi DỪNG.
  · nhịp tim: cứ 30 phút ghi 1 dòng tình trạng vào log + status.json.
  · khoá: chỉ 1 bộ điều phối / tập × ngôn ngữ; pha gen của tập tự chờ tiến trình Higgs khác.
  · chạy lại = chạy tiếp: bước đã xong ghi trong .work/run_audio_qc_<TAG>.state.json; --fresh để làm lại.
Exit: 0 ĐẠT · 1 còn lỗi cứng (cần người) · 2 lỗi vận hành (kẹt, crash, thiếu điều kiện).
"""
import argparse
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
LOGS = HERE / "logs"
PY = sys.executable
CER_TRIGGER = {"vi": 0.15, "en": 0.02, "ja": 0.15}
HARD = ("m3b", "head")


# ---------------------------------------------------------------- tên file theo quy ước Tập 42/43
class Paths:
    def __init__(self, ep, lang):
        self.ep, self.lang = ep, lang
        self.suf = {"vi": "", "en": "_EN", "ja": "_JA"}[lang]
        self.tag = {"vi": f"t{ep}", "en": f"EN_t{ep}", "ja": f"JA_t{ep}"}[lang]
        self.gen_script = HERE / f"generate_higgs_prod_t{ep}.py"
        self.main = HERE / f"audio_s_higgs{self.suf}_t{ep}"
        self.manifest = HERE / f"tts_manifest{self.suf}_t{ep}.json"
        self.cer_rows = HERE / f"higgs_cer_rows_{self.tag}.json"
        self.regen_cer = HERE / f"_regen_cer_{self.tag}.txt"
        self.state = HERE / f"run_audio_qc_{self.tag}.state.json"
        self.lock = HERE / f".run_audio_qc_{self.tag}.lock"
        self.status = LOGS / f"run_audio_qc_{self.tag}.status.json"
        self.report = LOGS / f"run_audio_qc_{self.tag}_ketqua.md"
        self.g9 = LOGS / f"run_audio_qc_{self.tag}_g9.json"
        self.g9_ids = HERE / f"_g9_ids_{self.tag}.txt"
        self.g9_thu = HERE / f"{self.main.name}_g9thu"

    def var_dirs(self):
        out = []
        for d in self.main.parent.glob(self.main.name + "_var*"):
            m = re.fullmatch(re.escape(self.main.name) + r"_var(\d+)", d.name)
            if m and d.is_dir():
                out.append((int(m.group(1)), d))
        return sorted(out)

    def next_var(self):
        vs = self.var_dirs()
        return (vs[-1][0] + 1) if vs else 1


def fname(sid):
    ma, k = sid.split("#")
    a, b = ma.split(".")
    return f"s{a}_{b}_{int(k):02d}.wav"


def rel(p):
    """Đường dẫn tương đối với repo để in báo cáo; ngoài repo thì in nguyên (không được làm sập lượt chạy)."""
    try:
        return Path(p).resolve().relative_to(ROOT)
    except ValueError:
        return Path(p)


def rjson(p, default=None):
    p = Path(p)
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def wjson(p, obj):
    Path(p).write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")


# ---------------------------------------------------------------- chạy tiến trình con có watchdog
class Runner:
    def __init__(self, P, log_path, stall_min, dry):
        self.P, self.log_path, self.stall, self.dry = P, log_path, stall_min * 60, dry
        self.t_start = time.time()
        self.step = "-"
        self.last_line = ""
        self.last_beat = time.time()
        LOGS.mkdir(exist_ok=True)

    def log(self, msg):
        line = f"[{time.strftime('%H:%M:%S')}] {msg}"
        print(line, flush=True)
        if not self.dry:
            with open(self.log_path, "a", encoding="utf-8") as f:
                f.write(line + "\n")

    def status(self, **extra):
        if self.dry:
            return
        wjson(self.P.status, dict(tag=self.P.tag, step=self.step, pid=os.getpid(),
                                  elapsed_min=round((time.time() - self.t_start) / 60, 1),
                                  last_line=self.last_line[-200:],
                                  updated=time.strftime("%Y-%m-%d %H:%M:%S"), **extra))

    def run(self, step, cmd, ok_codes=(0,), env_extra=None):
        """Chạy lệnh; trả về mã thoát. Kẹt (im lặng > stall) ⇒ kill, thử lại 1 lần, rồi raise."""
        self.step = step
        show = " ".join(str(c) for c in cmd)
        if self.dry:
            print(f"  [dry] {step}: {show}")
            return 0
        env = os.environ.copy()
        env.update({"PYTHONIOENCODING": "utf-8", "PYTHONUNBUFFERED": "1",
                    "AE_EP": self.P.ep, "AE_LANG": self.P.lang})
        env.update(env_extra or {})
        for attempt in (1, 2):
            self.log(f"▶ {step} (lần {attempt}): {show}")
            t0 = time.time()
            proc = subprocess.Popen([str(c) for c in cmd], cwd=str(ROOT), env=env,
                                    stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                    text=True, encoding="utf-8", errors="replace", bufsize=1)
            last = [time.time()]

            def pump():
                with open(self.log_path, "a", encoding="utf-8") as f:
                    for line in proc.stdout:
                        last[0] = time.time()
                        self.last_line = line.rstrip()
                        f.write(line)
                        f.flush()
            th = threading.Thread(target=pump, daemon=True)
            th.start()
            stalled = False
            while proc.poll() is None:
                time.sleep(5)
                now = time.time()
                if now - self.last_beat >= 1800:          # L11: nhịp tim 30 phút
                    self.last_beat = now
                    self.log(f"♥ nhịp tim: bước {step} chạy {(now - t0) / 60:.0f} phút · "
                             f"dòng cuối: {self.last_line[-120:]!r}")
                self.status()
                if now - last[0] > self.stall:
                    stalled = True
                    self.log(f"!! KẸT: {step} im lặng {(now - last[0]) / 60:.0f} phút ⇒ dừng tiến trình")
                    proc.send_signal(signal.SIGTERM)
                    try:
                        proc.wait(60)
                    except subprocess.TimeoutExpired:
                        proc.kill()
                    break
            th.join(10)
            rc = proc.wait()
            self.log(f"■ {step}: mã thoát {rc} · {(time.time() - t0) / 60:.1f} phút")
            if not stalled and rc in ok_codes:
                return rc
            if attempt == 1:
                self.log(f"!! {step} {'kẹt' if stalled else f'lỗi (mã {rc})'} ⇒ thử lại 1 lần")
        raise RuntimeError(f"{step} thất bại 2 lần (kẹt hoặc mã thoát ngoài {ok_codes})")


# ---------------------------------------------------------------- đọc kết quả các cổng
def read_m3b(d):
    q = rjson(Path(d) / "qc_voice_sentence.json", {"items": []})
    return {r["id"]: {"verdict": r["verdict"], "why": r.get("why", []), "sha": r.get("sha256")}
            for r in q["items"]}


def read_head(d):
    q = rjson(Path(d) / "qc_head_gate.json", {"items": []})
    return {r["id"]: {"verdict": r["verdict"], "offset": r.get("offset"), "frag": r.get("frag", "")}
            for r in q["items"]}


def read_cer(p):
    return {r["id"]: r for r in rjson(p, [])}


def problems(st, lang):
    """{id: [lý do]} — lỗi cứng có tiền tố CỨNG, lỗi mềm có tiền tố CER."""
    out = {}
    for sid, v in st["m3b"].items():
        if v["verdict"] == "REGEN":
            out.setdefault(sid, []).append("CỨNG M3b: " + "; ".join(v.get("why", [])))
    for sid, v in st["head"].items():
        if v["verdict"] == "CUT":
            out.setdefault(sid, []).append(f"CỨNG đầu câu bị cắt (offset {v.get('offset')})")
        elif v["verdict"] == "EXTRA":
            out.setdefault(sid, []).append("CỨNG đọc thừa ở đuôi")
    for sid, r in st["cer"].items():
        if r.get("cer", 0) > CER_TRIGGER[lang]:
            out.setdefault(sid, []).append(f"CER {r['cer'] * 100:.1f}%")
    return out


def is_hard(reasons):
    return any(x.startswith("CỨNG") for x in reasons)


def decide(old_reasons, take_m3b, take_head, take_cer, old_cer):
    """Nhận take hay không. take_m3b / take_head: verdict hoặc None (chưa đo)."""
    if take_m3b is None or take_head is None:
        return False, "take chưa đo đủ M3b + đầu câu"
    if take_m3b == "REGEN":
        return False, "take lỗi M3b"
    if take_head != "OK":
        return False, f"take đầu câu {take_head}"
    if is_hard(old_reasons):
        return True, "gốc lỗi cứng, take sạch"
    if take_cer is not None and old_cer is not None and take_cer < old_cer:
        return True, f"CER {old_cer * 100:.1f}%→{take_cer * 100:.1f}%"
    return False, "CER take không tốt hơn"


def selftest():
    C = [  # (lý do gốc, m3b take, đầu take, cer take, cer gốc, kỳ vọng)
        (["CỨNG đầu câu bị cắt (offset 4)"], "OK", "OK", 0.30, 0.0, True),
        (["CỨNG M3b: câm giữa 1.9s"], "OK", "UNKNOWN", 0.0, 0.1, False),
        (["CỨNG M3b: câm giữa 1.9s"], "REGEN", "OK", 0.0, 0.1, False),
        (["CER 20.0%"], "OK", "OK", 0.10, 0.20, True),
        (["CER 20.0%"], "OK", "OK", 0.25, 0.20, False),
        (["CER 20.0%"], "OK", "CUT", 0.05, 0.20, False),
        (["CER 20.0%"], None, "OK", 0.05, 0.20, False),
    ]
    bad = 0
    for i, (o, m, h, tc, oc, want) in enumerate(C, 1):
        got, why = decide(o, m, h, tc, oc)
        bad += got != want
        print(f"  {'OK ' if got == want else 'LỖI'} ca {i}: nhận={got} ({why})")
    st = {"m3b": {"a": {"verdict": "REGEN", "why": ["x"]}}, "head": {"b": {"verdict": "CUT", "offset": 3},
          "c": {"verdict": "UNKNOWN"}}, "cer": {"d": {"cer": 0.03}, "e": {"cer": 0.01}}}
    pr = problems(st, "en")
    okp = set(pr) == {"a", "b", "d"} and is_hard(pr["a"]) and not is_hard(pr["d"])
    bad += not okp
    print(f"  {'OK ' if okp else 'LỖI'} phân loại lỗi: {sorted(pr)}")
    cap = {"g9": {"cap": [{"cap": "D-H", "dat": False}, {"cap": "C-H", "dat": True}]}}
    okg = len(g9_fail(cap)) == 1 and not g9_fail({**cap, "g9_accept": "x"}) and not g9_fail({})
    bad += not okg
    print(f"  {'OK ' if okg else 'LỖI'} khoảng cách giọng: trượt / được chấp nhận / chưa đo")
    print("selftest:", "ĐẠT" if not bad else f"TRƯỢT ({bad} ca)")
    sys.exit(1 if bad else 0)


class G9Stop(Exception):
    """Khoảng cách giọng trượt trước khi sinh ⇒ dừng, chờ người dùng quyết."""


def g9_fail(st):
    """Các cặp vai trượt G9 mà người dùng chưa chấp nhận."""
    if st.get("g9_accept"):
        return []
    return [r for r in (st.get("g9") or {}).get("cap", []) if not r["dat"]]


# ---------------------------------------------------------------- các bước
class Pipeline:
    def __init__(self, a):
        self.a = a
        self.P = Paths(a.ep, a.lang)
        stamp = time.strftime("%Y%m%d_%H%M%S")
        self.R = Runner(self.P, LOGS / f"run_audio_qc_{self.P.tag}_{stamp}.log", a.stall_min, a.dry_run)
        self.st = rjson(self.P.state, None) if not a.fresh else None
        if self.st is None:
            self.st = {"done": [], "m3b": {}, "head": {}, "cer": {}, "rounds": [], "created": stamp}
        if a.accept_g9:
            self.st["g9_accept"] = a.accept_g9

    # --- trạng thái chạy tiếp
    def save(self):
        if not self.a.dry_run:
            wjson(self.P.state, self.st)

    def once(self, key, fn):
        if key in self.st["done"]:
            self.R.log(f"· bỏ qua {key} (đã xong ở lượt trước)")
            return
        fn()
        self.st["done"].append(key)
        self.save()

    # --- tiền kiểm
    def preflight(self):
        P = self.P
        if not P.gen_script.exists():
            raise SystemExit(f"thiếu {P.gen_script.name}")
        if '"--phase"' not in P.gen_script.read_text(encoding="utf-8"):
            raise SystemExit(f"{P.gen_script.name} là script kiểu cũ (không có --phase gen|asr|utmos|finalize). "
                             f"Cần bản tách pha như generate_higgs_prod_t43.py.")
        for s in ("qc_voice_sentence.py", "qc_head_gate.py", "qc_voice_distance.py"):
            if not (HERE / s).exists():
                raise SystemExit(f"thiếu .work/{s}")
        if self.a.dry_run:
            return
        if P.lock.exists():
            pid = P.lock.read_text().strip()
            if os.name != "posix":   # Windows: os.kill(pid, 0) là TerminateProcess ⇒ KHÔNG dùng để kiểm
                raise SystemExit(f"có khoá {P.lock.name} (pid {pid}) ⇒ kiểm tasklist (T3), xoá khoá nếu đã chết")
            try:
                os.kill(int(pid), 0)
                alive = True
            except ProcessLookupError:
                alive = False
            except PermissionError:      # tiến trình còn sống, thuộc người dùng khác
                alive = True
            except ValueError:
                alive = False
            if alive:
                raise SystemExit(f"đang có bộ điều phối khác chạy {P.tag} (pid {pid}) ⇒ dừng (T3)")
            self.R.log(f"· khoá cũ pid {pid} đã chết ⇒ chạy tiếp")
        P.lock.write_text(str(os.getpid()))

    def release(self):
        if not self.a.dry_run and self.P.lock.exists():
            self.P.lock.unlink()

    # --- lệnh của từng cổng
    def gen(self, step, extra=()):
        self.R.run(step, [PY, self.P.gen_script, "--lang", self.a.lang, "--phase", "gen", *extra])

    def g9(self, step, pre):
        """Cổng khoảng cách giọng; kết quả vào st["g9"]."""
        P = self.P
        cmd = [PY, HERE / "qc_voice_distance.py", "--json", P.g9]
        if pre:
            rc = self.R.run(step, cmd + ["--pre", "--ids-out", P.g9_ids], ok_codes=(0, 1, 3))
            if rc == 3:
                self.gen("G9 đọc thử", ["--regen", P.g9_ids, "--variant", "0", "--out-dir", P.g9_thu])
                self.R.run(step + " (sau đọc thử)", cmd + ["--pre", "--probe", P.g9_thu], ok_codes=(0, 1))
        else:
            self.R.run(step, cmd, ok_codes=(0, 1))
        if self.a.dry_run:
            return
        self.st["g9"] = rjson(P.g9)
        self.save()
        for r in self.st["g9"]["cap"]:
            if not r["dat"]:
                self.R.log(f"!! G9: {r['cap']} chỉ cách {r['nua_cung']} nửa cung ({r['cho_noi']} chỗ nối)"
                           + (f" — đã chấp nhận: {self.st['g9_accept']}" if self.st.get("g9_accept") else ""))
        if pre and g9_fail(self.st):
            raise G9Stop()
        if pre and P.g9_thu.exists():
            self.reuse_probe()

    def reuse_probe(self):
        """Đưa câu đọc thử (v0, cùng seed) vào bộ chính để pha gen không sinh lại. Chỉ nhận câu đúng giọng hiện tại."""
        P = self.P
        role = rjson(HERE / f"g9_role_map{P.suf}_t{P.ep}.json")
        thu, man_p = rjson(P.g9_thu / "higgs_manifest.json", {}), P.main / "higgs_manifest.json"
        man = rjson(man_p, {})
        P.main.mkdir(parents=True, exist_ok=True)
        n = 0
        for sid, m in thu.items():
            src = P.g9_thu / fname(sid)
            if sid not in man and m["ref_wav"] == role[m["role"]] and src.exists():
                shutil.copy2(src, P.main / fname(sid))
                man[sid] = m
                n += 1
        wjson(man_p, man)
        self.R.log(f"· dùng lại {n} câu đọc thử cho bộ chính")

    def m3b(self, step, d, manifest, asr=True):
        cmd = [PY, HERE / "qc_voice_sentence.py", "--dir", d, "--manifest", manifest, "--fix"]
        if asr:
            cmd.append("--asr")
        self.R.run(step, cmd, ok_codes=(0, 1))   # 1 = cổng trượt (không phải lỗi vận hành)

    def asr(self, step, d=None):
        cmd = [PY, self.P.gen_script, "--lang", self.a.lang, "--phase", "asr"]
        if d is not None:
            cmd += ["--dirs", str(d)]
        self.R.run(step, cmd)

    def head(self, step, d, manifest, cer_rows, ids=None):
        cmd = [PY, HERE / "qc_head_gate.py", "--lang", self.a.lang, "--dir", d, "--manifest", manifest,
               "--tail", "--cer-rows", cer_rows]
        if ids:
            cmd += ["--ids", ids]
        self.R.run(step, cmd, ok_codes=(0, 1))

    # --- vòng sinh lại
    def one_round(self, r):
        P, lang = self.P, self.a.lang
        prob = problems(self.st, lang)
        if self.a.dry_run and r == 1:
            prob = {"<câu lỗi>": ["CỨNG (ví dụ)"]}       # dry-run: in mẫu lệnh của 1 vòng
        if not prob:
            return False
        n = P.next_var() if not self.a.dry_run else 1
        vdir = P.main.parent / f"{P.main.name}_var{n}"
        ids_p = HERE / f"_regen_vong{r}_{P.tag}.txt"
        sub_man = vdir / "_manifest_vong.json"
        hard_n = sum(is_hard(v) for v in prob.values())
        self.R.log(f"=== VÒNG {r}: {len(prob)} câu cần sinh lại ({hard_n} lỗi cứng) → {vdir.name}")
        if not self.a.dry_run:
            ids_p.write_text("\n".join(sorted(prob)) + "\n", encoding="utf-8")
            vdir.mkdir(exist_ok=True)
            man = rjson(P.manifest, [])
            man = man if isinstance(man, list) else man.get("items", [])
            wjson(sub_man, [m for m in man if m["id"] in prob])
        self.gen(f"vòng{r}:gen", ["--regen", ids_p, "--variant", str(n), "--out-dir", vdir])
        self.m3b(f"vòng{r}:M3b", vdir, sub_man)
        self.asr(f"vòng{r}:ASR", vdir)
        cer_v = HERE / f"higgs_cer_rows_{P.tag}_{vdir.name}.json"
        self.head(f"vòng{r}:ĐẦU", vdir, sub_man, cer_v, ids_p)
        if self.a.dry_run:
            return False
        self.pick(r, vdir, prob, cer_v)
        return True

    def pick(self, r, vdir, prob, cer_v):
        P = self.P
        tm3b, thead, tcer = read_m3b(vdir), read_head(vdir), read_cer(cer_v)
        vman = rjson(vdir / "higgs_manifest.json", {})
        mman_p = P.main / "higgs_manifest.json"
        mman = rjson(mman_p, {})
        cer_all = rjson(P.cer_rows, [])
        cer_by = {x["id"]: x for x in cer_all}
        bak = P.main / "_truoc_doi_take" / f"vong{r}"
        took, kept = [], []
        for sid, reasons in sorted(prob.items()):
            src = vdir / fname(sid)
            tc, oc = tcer.get(sid, {}).get("cer"), self.st["cer"].get(sid, {}).get("cer")
            ok, why = (False, "take không có file") if not src.exists() else \
                decide(reasons, tm3b.get(sid, {}).get("verdict"), thead.get(sid, {}).get("verdict"), tc, oc)
            if not ok:
                kept.append((sid, why))
                continue
            bak.mkdir(parents=True, exist_ok=True)
            dst = P.main / fname(sid)
            if dst.exists():
                shutil.copy2(dst, bak / dst.name)           # L5
            shutil.copy2(src, dst)
            if sid in mman and sid in vman:
                mman[sid].update({k: vman[sid].get(k) for k in ("seed", "variant", "f0") if k in vman[sid]})
            if sid in cer_by and sid in tcer:
                cer_by[sid].update({k: tcer[sid][k] for k in ("cer", "asr", "f0", "variant", "seed") if k in tcer[sid]})
            self.st["m3b"][sid] = tm3b[sid]
            self.st["head"][sid] = thead[sid]
            if sid in tcer:
                self.st["cer"][sid] = {"cer": tcer[sid]["cer"]}
            took.append((sid, why))
        wjson(mman_p, mman)
        wjson(P.cer_rows, cer_all)
        self.st["rounds"].append({"round": r, "dir": vdir.name, "asked": len(prob),
                                  "taken": len(took), "kept": len(kept)})
        self.save()
        self.R.log(f"=== VÒNG {r}: nhận {len(took)}/{len(prob)} take · giữ gốc {len(kept)} "
                   f"(sao lưu bản gốc: {rel(bak) if took else '-'})")
        for sid, why in took:
            self.R.log(f"    nhận  {sid}: {why}")
        for sid, why in kept[:40]:
            self.R.log(f"    giữ   {sid}: {why}")

    # --- luồng chính
    def refresh_main(self):
        self.st["m3b"] = read_m3b(self.P.main)
        self.st["cer"] = {k: {"cer": v["cer"]} for k, v in read_cer(self.P.cer_rows).items()}
        self.save()

    def run(self):
        P, a = self.P, self.a
        self.preflight()
        self.R.log(f"BẮT ĐẦU {P.tag} · script {P.gen_script.name} · tối đa {a.rounds} vòng · "
                   f"watchdog {a.stall_min} phút · state {P.state.name}")
        try:
            if not a.skip_gen:
                if "gen0" not in self.st["done"]:
                    self.once("g9pre", lambda: self.g9("G9 trước khi sinh", pre=True))
                self.once("gen0", lambda: self.gen("gen v0"))
            self.once("m3b0", lambda: self.m3b("M3b bộ gốc", P.main, P.manifest))
            def asr0():   # đọc M3b + CER bộ gốc ĐÚNG MỘT LẦN: chạy tiếp sau vòng 1 không được đọc lại
                self.asr("ASR bộ gốc")   # (bản M3b cũ của câu đã nhận take ⇒ sẽ sinh lại vô ích)
                if not a.dry_run:
                    self.refresh_main()
            self.once("asr0", asr0)

            def head0():
                self.head("ĐẦU bộ gốc", P.main, P.manifest, P.cer_rows)
                if not a.dry_run:
                    self.st["head"] = read_head(P.main)
            self.once("head0", head0)

            for r in range(1, a.rounds + 1):
                key = f"vong{r}"
                if key in self.st["done"]:
                    continue
                more = self.one_round(r)
                self.st["done"].append(key)
                if more:
                    # Vòng mới có thể đã đổi take ⇒ A16/UTMOS/finalize của lượt trước không còn đúng
                    # với bộ file hiện tại (A11 #211, JL 19/12/2026) ⇒ gỡ cờ để các bước này chạy lại.
                    self.st["done"] = [d for d in self.st["done"]
                                       if d not in ("a16", "g9", "utmos", "finalize")]
                self.save()
                if not more:
                    break

            def final_m3b():   # A16: đo lại M3b trên BỘ FILE CUỐI sau khi đổi take
                self.m3b("A16 M3b bộ cuối", P.main, P.manifest)
                if not a.dry_run:
                    self.st["m3b"] = read_m3b(P.main)
            self.once("a16", final_m3b)
            self.once("g9", lambda: self.g9("G9 bộ cuối", pre=False))
            if not a.no_utmos:
                self.once("utmos", lambda: self.R.run("UTMOS", [PY, P.gen_script, "--lang", a.lang, "--phase", "utmos"]))
            if not a.no_finalize:
                self.once("finalize", lambda: self.R.run("FINALIZE", [PY, P.gen_script, "--lang", a.lang,
                                                                       "--phase", "finalize"]))
        except G9Stop:
            self.R.log("!! DỪNG trước khi sinh: khoảng cách giọng trượt. Đổi giọng mẫu trong bảng gán vai "
                       "(cần người dùng duyệt, L4) rồi chạy lại, hoặc --accept-g9 \"lý do\"")
            return self.finish()
        except RuntimeError as e:
            self.R.log(f"!! DỪNG vì lỗi vận hành: {e}")
            self.finish(error=str(e))
            return 2
        finally:
            self.release()
        return self.finish()

    def finish(self, error=None):
        if self.a.dry_run:
            return 0
        P, lang = self.P, self.a.lang
        prob = problems(self.st, lang)
        hard = {k: v for k, v in prob.items() if is_hard(v)}
        soft = {k: v for k, v in prob.items() if not is_hard(v)}
        unk = sorted(k for k, v in self.st["head"].items() if v["verdict"] == "UNKNOWN")
        n = len(self.st["m3b"]) or len(self.st["cer"])
        gf = g9_fail(self.st)
        verdict = "LỖI VẬN HÀNH" if error else ("CÒN LỖI CỨNG" if hard else
                                                "TRƯỢT KHOẢNG CÁCH GIỌNG" if gf else "ĐẠT")
        L = [f"# Kết quả sinh + QC audio {P.tag} — {time.strftime('%d/%m/%Y %H:%M')}", "",
             f"**{verdict}** · {n} câu · lỗi cứng {len(hard)} · CER cao {len(soft)} · đầu câu UNKNOWN {len(unk)}"
             + (f" · lỗi: {error}" if error else ""), "",
             "| Vòng | Thư mục take | Câu sinh lại | Nhận | Giữ gốc |", "|---:|---|---:|---:|---:|"]
        L += [f"| {x['round']} | `{x['dir']}` | {x['asked']} | {x['taken']} | {x['kept']} |" for x in self.st["rounds"]]
        if self.st.get("g9"):
            L += ["", "## Khoảng cách giọng giữa các vai nói liền nhau (G9, ngưỡng 4 nửa cung)", ""]
            L += [f"- {r['cap']}: {r['nua_cung']} nửa cung · {r['cho_noi']} chỗ nối · {'ĐẠT theo tai người dùng' if r.get('tai_duyet') else 'ĐẠT' if r['dat'] else 'TRƯỢT'}"
                  for r in self.st["g9"]["cap"]]
            if self.st.get("g9_accept"):
                L += [f"- Người dùng chấp nhận: {self.st['g9_accept']}"]
        if hard:
            L += ["", "## Lỗi cứng còn lại — cần người quyết (sửa câu / sinh thêm / chấp nhận)", ""]
            L += [f"- `{k}`: {'; '.join(v)}" for k, v in sorted(hard.items())]
        if unk:
            L += ["", "## Đầu câu UNKNOWN — nghe tay 2,5 s đầu (chưa chứng minh sạch)", "",
                  ", ".join(f"`{k}`" for k in unk)]
        if soft:
            L += ["", f"## CER > {CER_TRIGGER[lang] * 100:.0f}% — nghe xác nhận"
                  + (" (VI/JA: CER là cận trên, A15)" if lang != "en" else ""), ""]
            L += [f"- `{k}`: {'; '.join(v)}" for k, v in sorted(soft.items())]
        L += ["", f"Log: `{rel(self.R.log_path)}` · trạng thái: `{rel(P.state)}`"]
        P.report.write_text("\n".join(L) + "\n", encoding="utf-8")
        self.R.step = "XONG"
        self.R.status(verdict=verdict, hard=len(hard), soft=len(soft), unknown=len(unk), g9_truot=len(gf))
        self.R.log(f"KẾT QUẢ {P.tag}: {verdict} · cứng {len(hard)} · CER {len(soft)} · UNKNOWN {len(unk)} · "
                   f"G9 trượt {len(gf)} cặp → {rel(P.report)}")
        if self.a.notify:
            notify(f"Amber eyes {P.tag}", f"{verdict}: cứng {len(hard)}, CER {len(soft)}, nghe {len(unk)}")
        return 2 if error else (1 if hard or gf else 0)


def notify(title, msg):
    try:
        if sys.platform == "darwin":
            subprocess.run(["osascript", "-e", f'display notification "{msg}" with title "{title}" sound name "Glass"'],
                           check=False)
    except Exception:
        pass


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--ep", help="số tập 2 chữ số, vd 43")
    ap.add_argument("--lang", choices=["vi", "en", "ja"])
    ap.add_argument("--rounds", type=int, default=3, help="số vòng sinh lại tối đa (mặc định 3)")
    ap.add_argument("--stall-min", type=float, default=30, help="watchdog: phút im lặng thì coi là kẹt (L11)")
    ap.add_argument("--skip-gen", action="store_true", help="đã có bộ gốc, bỏ bước gen v0")
    ap.add_argument("--accept-g9", metavar="LÝ_DO", help="người dùng đã chấp nhận hai giọng gần nhau (L4)")
    ap.add_argument("--no-utmos", action="store_true")
    ap.add_argument("--no-finalize", action="store_true", help="dừng trước timeline/master")
    ap.add_argument("--fresh", action="store_true", help="bỏ trạng thái cũ, làm lại từ đầu (không xoá audio)")
    ap.add_argument("--dry-run", action="store_true", help="chỉ in các lệnh sẽ chạy")
    ap.add_argument("--notify", action="store_true", help="thông báo macOS khi xong")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest()
    if not (a.ep and a.lang):
        ap.error("cần --ep và --lang (hoặc --selftest)")
    # T18: khoá số luôn 2 chữ số; tập đặc biệt ngoài chuỗi số (JL/JH) giữ nguyên mã chữ (19/12/2026)
    a.ep = ("%02d" % int(a.ep)) if a.ep.isdigit() else a.ep.upper()
    sys.exit(Pipeline(a).run())


if __name__ == "__main__":
    main()
