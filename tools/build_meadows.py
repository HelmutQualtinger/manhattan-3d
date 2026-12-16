#!/usr/bin/env python3
"""Add the meadows, woods and pitches of Central Park (OpenStreetMap, ODbL) to manhattan_buildings.json as key "meadows".

Usage: python3 -I build_meadows.py OVERPASS_JSON DATA_JSON
OVERPASS_JSON: Overpass "out geom" result for grass / meadow / wood / scrub / pitch ways and relations around Central Park.
Output: list of {"k": 0 meadow | 1 wood | 2 pitch, "o": outer ring, "h": [inner rings]} as flat integer decimetre lists in the island-local frame.
Only areas whose centre lies inside the Central Park outline are kept.
"""
import json, math, sys

src, dst = sys.argv[1], sys.argv[2]
raw = json.load(open(src, encoding='utf-8'))
data = json.load(open(dst, encoding='utf-8'))
M = data['meta']
TH = math.radians(M['gridDeg']); C, S = math.cos(TH), math.sin(TH)


def proj(lat, lon):
    n = (lat - M['lat0']) * 111132.0
    e = (lon - M['lon0']) * 111320.0 * math.cos(math.radians(lat))
    return (e * C - n * S - M['ox']) * 10, (e * S + n * C - M['ou']) * 10


def area(r):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(r, r[1:] + r[:1]))) / 2


park = max(data['park'], key=lambda r: area(list(zip(r[0::2], r[1::2]))))
poly = list(zip(park[0::2], park[1::2]))


def inside(x, u):
    c, j = False, len(poly) - 1
    for i in range(len(poly)):
        if (poly[i][1] > u) != (poly[j][1] > u) and x < (poly[j][0] - poly[i][0]) * (u - poly[i][1]) / (poly[j][1] - poly[i][1]) + poly[i][0]:
            c = not c
        j = i
    return c


def pts_of(geom):
    out = []
    for q in geom or []:
        try:
            lat, lon = float(q['lat']), float(q['lon'])
        except (KeyError, TypeError, ValueError):
            continue
        if 40 < lat < 41.5 and -75 < lon < -73:
            out.append(proj(lat, lon))
    return out


def rings(segs):
    """Join open way pieces into closed rings by matching end points."""
    segs = [s for s in segs if len(s) >= 2]
    closed, key = [], lambda p: (round(p[0]), round(p[1]))
    while segs:
        cur = segs.pop(0)
        while key(cur[0]) != key(cur[-1]):
            for i, s in enumerate(segs):
                if key(s[0]) == key(cur[-1]): cur = cur + s[1:]
                elif key(s[-1]) == key(cur[-1]): cur = cur + s[::-1][1:]
                elif key(s[-1]) == key(cur[0]): cur = s + cur[1:]
                elif key(s[0]) == key(cur[0]): cur = s[::-1] + cur[1:]
                else: continue
                segs.pop(i); break
            else:
                break
        if key(cur[0]) == key(cur[-1]) and len(cur) >= 4:
            closed.append(cur[:-1])
    return closed


flat = lambda r: [int(round(v)) for p in r for v in p]


def kind(t):
    if t.get('leisure') == 'pitch': return 2
    if t.get('natural') in ('wood', 'scrub') or t.get('landuse') == 'forest': return 1
    if t.get('natural') == 'grassland' or t.get('landuse') in ('grass', 'meadow'): return 0
    return None


out = []
for e in raw.get('elements', []):
    k = kind(e.get('tags') or {})
    if k is None:
        continue
    if e['type'] == 'way':
        outer, inner = rings([pts_of(e.get('geometry'))]), []
    else:
        outer = rings([pts_of(m.get('geometry')) for m in e.get('members', []) if m.get('role') == 'outer'])
        inner = rings([pts_of(m.get('geometry')) for m in e.get('members', []) if m.get('role') == 'inner'])
    for o in outer:
        cx, cu = sum(p[0] for p in o) / len(o), sum(p[1] for p in o) / len(o)
        if not inside(cx, cu):
            continue
        hs = [h for h in inner if inside(*h[0])]
        out.append({'k': k, 'o': flat(o), 'h': [flat(h) for h in hs]})
data['meadows'] = out
json.dump(data, open(dst, 'w', encoding='utf-8'), separators=(',', ':'))
print(len(out), 'areas; meadow/wood/pitch =', [sum(1 for a in out if a['k'] == k) for k in range(3)])
