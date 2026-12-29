#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ghi log ổ cứng + swap + RAM để tìm thứ làm đầy ổ. Chỉ ĐỌC, không xoá, không dừng tiến trình nào.

    python3 .work/giam_sat_o_cung.py                  # chạy tới khi Ctrl-C
    python3 .work/giam_sat_o_cung.py --tom-tat        # đọc log mới nhất, nói thứ gì đã tăng
run_audio_all.py tự bật script này (--theo-pid). Log: .work/logs/o_cung_<ngày_giờ>.{csv,log}"""
import argparse, csv, os, plistlib, re, shutil, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOGS = ROOT / ".work/logs"
HOME = Path.home()
DIRS = [ROOT / ".work", ROOT / "02_SAN_XUAT", HOME / ".cache", HOME / "Library/Caches",
        Path("/private/var/folders"), Path("/private/tmp"), Path("/System/Volumes/Preboot"),
        Path("/System/Library/AssetsV2")]
VOLS = ("Data", "VM", "Preboot")
COT = ["gio", "trong_gb", "swap_dung_gb", "swapfile_gb", "so_swapfile"] + [f"vol_{v}_gb" for v in VOLS] + ["buoc"]
GB = 1e9


def run(*cmd, timeout=120):
    try:
        return subprocess.run(cmd, capture_output=True, timeout=timeout).stdout.decode("utf-8", "replace")
    except (OSError, subprocess.TimeoutExpired) as e:
        return f"(lỗi {cmd[0]}: {e})\n"


def mau():
    d = dict(gio=time.strftime("%Y-%m-%d %H:%M:%S"),
             trong_gb=round(shutil.disk_usage("/System/Volumes/Data").free / GB, 2))
    m = re.search(r"used = ([\d.]+)M", run("sysctl", "-n", "vm.swapusage"))
    d["swap_dung_gb"] = round(float(m.group(1)) * 1048576 / GB, 2) if m else ""
    sw = []
    for f in Path("/System/Volumes/VM").glob("swapfile*"):
        try:
            sw.append(f.stat().st_size)
        except OSError:
            pass
    d["swapfile_gb"], d["so_swapfile"] = round(sum(sw) / GB, 2), len(sw)
    try:  # dung lượng từng volume APFS: chỉ ra ngay phần nào phình
        pl = plistlib.loads(subprocess.run(["diskutil", "apfs", "list", "-plist"], capture_output=True, timeout=60).stdout)
        for c in pl["Containers"]:
            if any("Data" in v.get("Roles", []) for v in c["Volumes"]):
                for v in c["Volumes"]:
                    if v["Name"] in VOLS or "Data" in v.get("Roles", []):
                        k = "Data" if "Data" in v.get("Roles", []) else v["Name"]
                        d[f"vol_{k}_gb"] = round(v["CapacityInUse"] / GB, 2)
    except Exception:
        pass
    st = sorted(LOGS.glob("run_audio_qc*.status.json"), key=lambda p: p.stat().st_mtime)
    try:
        t = st[-1].read_text(encoding="utf-8")
        d["buoc"] = st[-1].name.split(".")[0][13:] + ":" + re.search(r'"step": "([^"]*)"', t).group(1)
    except Exception:
        d["buoc"] = ""
    return d


def tien_trinh():
    out = run("top", "-l", "1", "-o", "mem", "-n", "8", "-stats", "pid,mem,command")
    return "\n".join(out.splitlines()[-9:])


def chup_sau(t0):
    s = ["--- tiến trình ăn RAM nhiều nhất (kể cả phần đã đẩy ra swap)", tien_trinh(), "--- dung lượng thư mục"]
    s += [run("du", "-sh", str(p), timeout=300).strip() or f"(không đọc được) {p}" for p in DIRS if p.exists()]
    s.append("--- file > 200 MB sửa từ lúc bắt đầu giám sát")
    moi = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(t0))
    s.append(run("find", str(HOME), "/private/var", "/private/tmp", "-type", "f", "-size", "+200M",
                 "-newermt", moi, "-exec", "ls", "-lh", "{}", "+", timeout=300).strip())
    s.append("--- file đã xoá nhưng còn bị giữ mở (> 200 MB)")
    s += [l for l in run("lsof", "-nP", "+L1").splitlines()[1:]
          if len(l.split()) > 6 and l.split()[6].isdigit() and int(l.split()[6]) > 2e8]
    return "\n".join(s)


def ghi(path, text, cho):
    """Ổ đầy thì giữ trong RAM, ghi bù ở nhịp sau."""
    cho.setdefault(path, []).append(text)
    try:
        with open(path, "a", encoding="utf-8") as f:
            f.write("".join(cho[path]))
        cho[path] = []
    except OSError:
        pass


def tom_tat(p):
    rows = list(csv.DictReader(open(p, encoding="utf-8")))
    if not rows:
        return print("Log rỗng:", p)
    a, b = rows[0], min(rows, key=lambda r: float(r["trong_gb"]))
    print(f"{p}\nBắt đầu {a['gio']}: trống {a['trong_gb']} GB\nThấp nhất {b['gio']}: trống {b['trong_gb']} GB"
          f" (bước {b['buoc']})\nThay đổi từ lúc bắt đầu tới lúc thấp nhất:")
    for k in COT[2:-1]:
        if a.get(k) and b.get(k):
            print(f"  {k:16} {float(a[k]):8.2f} → {float(b[k]):8.2f}  ({float(b[k]) - float(a[k]):+.2f})")
    print("Chi tiết (tiến trình, thư mục, file):", Path(p).with_suffix(".log"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chu-ky", type=float, default=30, help="giây giữa 2 mẫu")
    ap.add_argument("--theo-pid", type=int, help="tự thoát khi tiến trình này kết thúc")
    ap.add_argument("--so-mau", type=int, default=0, help="số mẫu rồi thoát (0 = không giới hạn)")
    ap.add_argument("--tom-tat", nargs="?", const="", metavar="CSV")
    a = ap.parse_args()
    if a.tom_tat is not None:
        cs = sorted(LOGS.glob("o_cung_*.csv"))
        return tom_tat(a.tom_tat or cs[-1]) if a.tom_tat or cs else print("Chưa có log")
    LOGS.mkdir(parents=True, exist_ok=True)
    base = LOGS / f"o_cung_{time.strftime('%Y%m%d_%H%M%S')}"
    fc, fl, cho, t0 = base.with_suffix(".csv"), base.with_suffix(".log"), {}, time.time()
    ghi(fc, ",".join(COT) + "\n", cho)
    moc, n, canh = None, 0, False
    while True:
        d = mau()
        ghi(fc, ",".join(str(d.get(k, "")).replace(",", " ") for k in COT) + "\n", cho)
        free = d["trong_gb"]
        # chụp sâu: lúc đầu, mỗi khi tụt thêm 5 GB, và khi xuống dưới 10 GB
        if moc is None or free <= moc - 5 or (free < 10 and not canh):
            ghi(fl, f"\n===== {d['gio']} · trống {free} GB · swapfile {d['swapfile_gb']} GB · {d['buoc']}\n"
                    f"{chup_sau(t0)}\n", cho)
            moc = free
            if free < 10 and not canh:
                run("osascript", "-e", f'display notification "Chỉ còn {free} GB" with title "Amber eyes: ổ sắp đầy"')
        canh = free < 10
        moc = max(moc, free)
        n += 1
        if a.so_mau and n >= a.so_mau:
            break
        if a.theo_pid:
            try:
                os.kill(a.theo_pid, 0)
            except ProcessLookupError:
                break
        time.sleep(a.chu_ky)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(0)
