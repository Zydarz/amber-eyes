import os, sys, subprocess
sys.stdout.reconfigure(encoding="utf-8")
W = "D:/TEST/Gax/amber-eyes/.work"
code = (
    "import sys; sys.stdout.reconfigure(encoding='utf-8');"
    "sys.path.insert(0, r'%s');"
    "import edition as ED;"
    "print('EP_intro_key_present=', 'intro' in ED.EP);"
    "print('EP_intro=', repr(ED.EP.get('intro')));"
    "print('INTRO_MOV=', ED.INTRO_MOV.name, ED.INTRO_MOV.exists());"
    "print('CARD_A=', ED.CARD_A[0][:30] if isinstance(ED.CARD_A,(list,tuple)) else ED.CARD_A[:30])"
) % W.replace("\\", "/")

for ep in ("33", "34", "35"):
    for lang in ("vi", "en", "ja"):
        env = dict(os.environ, AE_EP=ep, AE_LANG=lang, PYTHONIOENCODING="utf-8")
        r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, env=env, cwd=W)
        print(f"--- ep{ep} {lang} ---")
        print((r.stdout or r.stderr).strip())
