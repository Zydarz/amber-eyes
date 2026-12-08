# -*- coding: utf-8 -*-
"""Khoi phuc script_tap36_EN/NA.json tu backup _cu (truoc khi patch parity)."""
import shutil
import sys

sys.stdout.reconfigure(encoding='utf-8')
B = 'D:/TEST/Gax/amber-eyes/.work/_cu/t36_scripts_parity_20261207_210916'
W = 'D:/TEST/Gax/amber-eyes/.work'
for f in ('script_tap36_EN.json', 'script_tap36_JA.json'):
    shutil.copy2(f'{B}/{f}', f'{W}/{f}')
    print('restored', f)
