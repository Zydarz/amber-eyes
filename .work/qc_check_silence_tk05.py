import subprocess
import glob
from pathlib import Path

files = sorted(glob.glob("02_SAN_XUAT/TIKTOK/Tap05_EN/master_audio_TK*.wav") + glob.glob("02_SAN_XUAT/TIKTOK/Tap05_JA/master_audio_TK*.wav"))

print(f"Checking silence on {len(files)} files...")
all_ok = True
for f in files:
    cmd = [
        "ffmpeg", "-i", f,
        "-af", "silencedetect=noise=-60dB:d=0.3",
        "-f", "null", "-"
    ]
    p = subprocess.run(cmd, stderr=subprocess.PIPE, stdout=subprocess.DEVNULL, text=True)
    if "silence_start" in p.stderr:
        print(f"  [FAIL] Silence > 0.3s found in {f}")
        all_ok = False
    else:
        print(f"  [PASS] 0 silence > 0.3s @ -60dB: {Path(f).name} ({Path(f).parent.name})")

print(f"\nRule A1 / V4 result: {'ALL PASSED' if all_ok else 'SOME FAILED'}")
