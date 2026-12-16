#!/usr/bin/env python3
"""Add the footpaths of Central Park (OpenStreetMap, ODbL) to manhattan_buildings.json as key "paths".

Usage: python3 -I build_paths.py OVERPASS_JSON DATA_JSON
OVERPASS_JSON: result of an Overpass query "out geom" for highway=footway|path|pedestrian|cycleway|bridleway|steps.
Only parts inside the Central Park outline (the largest ring of DATA.park) are kept. Output: list of
{"k": kind, "p": [x0,u0,x1,u1,...]} with integer decimetres in the island-local frame.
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
    return (e * C - n * S - M['ox']) * 10, (e * S + n * C - M['ou']) * 10      # decimetres


def area(r):
    pts = list(zip(r[0::2], r[1::2]))
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))) / 2


ring = max(data['park'], key=area)
poly = list(zip(ring[0::2], ring[1::2]))


def inside(x, u):
    c = False
    j = len(poly) - 1
    for i in range(len(poly)):
        if (poly[i][1] > u) != (poly[j][1] > u) and x < (poly[j][0] - poly[i][0]) * (u - poly[i][1]) / (poly[j][1] - poly[i][1]) + poly[i][0]:
            c = not c
        j = i
    return c


out, seen = [], set()
for e in raw.get('elements', []):
    t = e.get('tags') or {}
    if e.get('type') != 'way' or e.get('id') in seen or t.get('footway') in ('sidewalk', 'crossing'):
        continue
    seen.add(e.get('id'))
    g = e.get('geometry') or []
    pts = []
    for q in g:
        try:
            lat, lon = float(q['lat']), float(q['lon'])
        except (KeyError, TypeError, ValueError):
            pts.append(None); continue
        if not (40 < lat < 41.5 and -75 < lon < -73):
            pts.append(None); continue
        x, u = proj(lat, lon)
        pts.append((x, u) if inside(x, u) else None)
    run = []
    for q in pts + [None]:
        if q is not None:
            run.append(q)
            continue
        if len(run) >= 2:
            kind = 0 if t.get('highway') in ('footway', 'path', 'pedestrian') else 1 if t.get('highway') == 'steps' else 2
            out.append({'k': kind, 'p': [int(round(v)) for xy in run for v in xy]})
        run = []
data['paths'] = out
json.dump(data, open(dst, 'w', encoding='utf-8'), separators=(',', ':'))
print(len(out), 'path pieces,', sum(len(o['p']) // 2 for o in out), 'points')
