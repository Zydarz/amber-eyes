# Dựng lại part_00 (0..10668 khung) của Tap48 JA sau khi thiếu file intro, rồi ghép lại picture.mp4
import math, subprocess
from multiprocessing import Pool
import build_video3 as B

if __name__ == "__main__":
    vd = B.ED.w("video3"); fx = vd / "fix"; fx.mkdir(exist_ok=True)
    end, n = 10668, 6
    step = math.ceil(end / n)
    jobs = [(k * step, min(end, (k + 1) * step), fx / f"sub_{k:02d}.mp4") for k in range(n)]
    with Pool(n) as p:
        codes = p.map(B.work, jobs)
    if any(codes):
        raise SystemExit(f"worker failed {codes}")
    def cat(files, lst, out):
        lst.write_text("".join(f"file '{f.as_posix()}'\n" for f in files), encoding="utf-8")
        subprocess.run([str(B.FF), "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(out)], check=True)
    cat([j[2] for j in jobs], fx / "sub.txt", vd / "part_00.mp4")
    cat([vd / f"part_{k:02d}.mp4" for k in range(6)], vd / "parts.txt", vd / "picture.mp4")
    print("FIX_OK")
