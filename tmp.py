# -*- coding: utf-8 -*-
from pathlib import Path

path = Path("lang.js")
lines = path.read_text(encoding="utf-8").splitlines()
result = []
state = 'other'
for line in lines:
    result.append(line)
    if '  en:' in line:
        state = 'en'
    elif '  ko:' in line:
        state = 'ko'
    elif line.strip().startswith('"hero.card3.body"') and state == 'en':
        # next line is appended automatically; we'll insert after next line? we need to wait for body line? We'll insert after next line.
        pass

# Instead easier: iterate with index
lines = path.read_text(encoding="utf-8").splitlines()
output = []
state = None
skip_insert_en = False
skip_insert_ko = False
for i,line in enumerate(lines):
    output.append(line)
    stripped = line.strip()
    if stripped == 'en: {':
        state = 'en'
    elif stripped == 'ko: {':
        state = 'ko'
    elif stripped == '},':
        state = None
    if '"hero.card3.body"' in stripped:
        # include next line (body text) before insertion
        continue
