#!/usr/bin/env python3
"""Build stars_data.js (stars to magnitude 6 and the Messier catalog) from d3-celestial GeoJSON files.

Usage: python3 -I build_stars_data.py stars.6.json messier.json OUT_JS
Sources: https://github.com/ofrohn/d3-celestial (data/stars.6.json, data/messier.json), BSD-3-Clause.
"""
import array, base64, json, re, sys

stars_path, messier_path, out = sys.argv[1:4]
a, n = array.array('f'), 0
for f in json.load(open(stars_path))['features']:
    ra, dec = f['geometry']['coordinates']
    try:
        bv = float(f['properties'].get('bv') or 0.6)
    except ValueError:
        bv = 0.6
    a.extend([ra % 360, dec, f['properties']['mag'], bv]); n += 1
rows = []
for f in json.load(open(messier_path))['features']:
    p = f['properties']; ra, dec = f['geometry']['coordinates']
    dim = [float(x) for x in re.findall(r'[\d.]+', p.get('dim') or '')]
    mag = p.get('mag') if p.get('mag') not in (None, '') else 9.0
    rows.append([p['name'], p.get('alt') or '', p.get('type') or '', mag, max(dim) if dim else 5.0, round(ra % 360, 4), round(dec, 4)])
with open(out, 'w') as f:
    f.write('window.STARS={n:%d,data:"%s"};\n' % (n, base64.b64encode(a.tobytes()).decode()))
    f.write('window.MESSIER=' + json.dumps(rows, separators=(',', ':')) + ';\n')
print(n, 'stars,', len(rows), 'Messier objects')
