#!/usr/bin/env python3
"""Inline the data JSON into manhattan.html so the page also works from file://.

Usage: python3 -I inline_data.py HTML_FILE DATA_JSON
Replaces the content of <script type="application/json" id="manhattanData">...</script>.
"""
import json, re, sys

html_path, data_path = sys.argv[1], sys.argv[2]
with open(data_path, 'r', encoding='utf-8') as f:
    raw = f.read()
json.loads(raw)                       # validate
raw = raw.replace('</', '<\\/')       # cannot occur in our data, but keep the script tag safe
with open(html_path, 'r', encoding='utf-8') as f:
    html = f.read()
pat = re.compile(r'(<script type="application/json" id="manhattanData">).*?(</script>)', re.S)
if not pat.search(html):
    raise SystemExit('placeholder script tag not found')
html = pat.sub(lambda m: m.group(1) + raw + m.group(2), html, count=1)
with open(html_path, 'w', encoding='utf-8') as f:
    f.write(html)
print('inlined', len(raw), 'bytes into', html_path)
