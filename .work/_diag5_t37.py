import os, sys, re
sys.stdout.reconfigure(encoding='utf-8')

print("=== map_shot_anh.py (head 250 lines) ===")
txt=open('.work/map_shot_anh.py',encoding='utf-8',errors='replace').read()
lines=txt.splitlines()
for i,l in enumerate(lines[:250],1):
    print(f"{i}: {l}")
print("\n=== map_shot_anh.py lines 250-end (shots logic) ===")
for i,l in enumerate(lines[250:],251):
    print(f"{i}: {l}")
