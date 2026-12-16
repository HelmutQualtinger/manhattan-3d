#!/usr/bin/env python3
"""Write messier_photo_urls.js: addresses of the Messier photo series of the Huchenfeld Observatory (https://www.pro-bw.de/messier/).

Usage: python3 -I tools/build_messier_urls.py [PAGE.html] [OUT.js]
The photos are NOT copied: the file only holds their addresses, and the page loads each image from the original server when its window is opened.
The photos belong to the observatory (Bernd Weisheit, Sternwarte Huchenfeld); see ATTRIBUTION.md. Without PAGE.html the page is fetched with curl.
"""
import html, json, re, subprocess, sys

page = sys.argv[1] if len(sys.argv) > 1 else None
out = sys.argv[2] if len(sys.argv) > 2 else 'messier_photo_urls.js'
if page:
    s = open(page, encoding='utf-8', errors='replace').read()
else:
    s = subprocess.run(['curl', '-sL', '-m', '60', '-A', 'Mozilla/5.0 (Macintosh) AppleWebKit/605.1.15', 'https://www.pro-bw.de/messier/'],
                       capture_output=True).stdout.decode('utf-8', 'replace')
urls = {}
for tag in re.findall(r'<img[^>]+>', s):
    m = re.search(r'src="(https://www\.pro-bw\.de/wp-content/uploads/[^"]*/(M\d+)[^"/]*\.(?:jpg|png))"', tag)
    if not m:
        continue
    best = m.group(1)
    bw = 0
    for u, w in re.findall(r'(https://www\.pro-bw\.de/wp-content/uploads/[^\s"]+) (\d+)w', tag):     # largest version up to 1024 px
        if bw < int(w) <= 1024:
            best, bw = u, int(w)
    if not re.fullmatch(r'https://www\.pro-bw\.de/wp-content/uploads/[A-Za-z0-9_./%-]+\.(jpg|png)', best):
        continue
    urls.setdefault(m.group(2), html.unescape(best))
open(out, 'w', encoding='utf-8').write('window.MESSIER_URL=' + json.dumps(urls, separators=(',', ':')) + ';\n')
print(len(urls), 'addresses ->', out)
