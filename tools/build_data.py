#!/usr/bin/env python3
"""Convert raw NYC Open Data downloads into the compact Manhattan model data file.

Usage: python3 -I build_data.py RAW_DIR OUT_JSON

RAW_DIR must contain bld_*.json (Building Footprints 5zhs-2jue), boro.json,
boro_other.json (Borough Boundaries gthc-hcne), park.json (Parks Properties
enfh-gkve, Central Park) and st_*.json (Street Centerline inkn-q76z).
All downloaded data is treated as untrusted: only numbers/strings are read,
every value is type-checked and range-limited.

Local frame (matches manhattan.html): x = cross-island (east positive),
u = along the island axis (29 deg east of true north), both in metres from the
island's south-west corner offset; stored as integer decimetres.
"""
import base64, glob, json, math, os, struct, sys
from array import array

THETA = math.radians(29.0)
LAT0, LON0 = 40.7831, -73.9712
C, S = math.cos(THETA), math.sin(THETA)
FT = 0.3048


def proj_raw(lon, lat):
    n = (lat - LAT0) * 111132.0
    e = (lon - LON0) * 111320.0 * math.cos(math.radians(lat))
    return e * C - n * S, e * S + n * C   # (x, u) metres


def num(v, default=None):
    try:
        f = float(v)
        return f if math.isfinite(f) else default
    except (TypeError, ValueError):
        return default


def ring_ok(r):
    out = []
    if not isinstance(r, list):
        return None
    for p in r:
        if not (isinstance(p, list) and len(p) >= 2):
            return None
        lon, lat = num(p[0]), num(p[1])
        if lon is None or lat is None or not (-75 < lon < -73 and 40 < lat < 41.5):
            return None
        out.append((lon, lat))
    return out


def polys_of(geom):
    """Yield outer rings (list of (lon,lat)) from a Polygon/MultiPolygon."""
    if not isinstance(geom, dict):
        return
    co = geom.get('coordinates')
    t = geom.get('type')
    if t == 'Polygon':
        co = [co]
    elif t != 'MultiPolygon':
        return
    if not isinstance(co, list):
        return
    for poly in co:
        if isinstance(poly, list) and poly:
            r = ring_ok(poly[0])
            if r and len(r) >= 4:
                yield r


def dp(pts, tol):
    """Douglas-Peucker on an open polyline (list of (x,y))."""
    if len(pts) < 3:
        return pts
    keep = [False] * len(pts)
    keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        a, b = stack.pop()
        ax, ay = pts[a]; bx, by = pts[b]
        dx, dy = bx - ax, by - ay
        L = math.hypot(dx, dy)
        md, mi = -1.0, -1
        for i in range(a + 1, b):
            px, py = pts[i]
            d = abs((px - ax) * dy - (py - ay) * dx) / L if L > 0 else math.hypot(px - ax, py - ay)
            if d > md:
                md, mi = d, i
        if md > tol:
            keep[mi] = True
            stack.append((a, mi)); stack.append((mi, b))
    return [p for p, k in zip(pts, keep) if k]


def dp_ring(pts, tol):
    """DP on a closed ring given without the repeated last point."""
    if len(pts) < 4:
        return pts
    far = max(range(len(pts)), key=lambda i: (pts[i][0] - pts[0][0]) ** 2 + (pts[i][1] - pts[0][1]) ** 2)
    a = dp(pts[:far + 1], tol)
    b = dp(pts[far:] + [pts[0]], tol)
    return a[:-1] + b[:-1]


def area2(pts):
    return sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts)))


def load(path):
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)


def b64(a):
    return base64.b64encode(a.tobytes()).decode('ascii')


def main(raw, out):
    if sys.byteorder != 'little':
        raise SystemExit('little-endian host required')
    # ---- Manhattan outline (defines the offsets) ----
    boro = load(os.path.join(raw, 'boro.json'))
    man_rings = []
    for rec in boro:
        for r in polys_of(rec.get('the_geom')):
            man_rings.append([proj_raw(lon, lat) for lon, lat in r[:-1]])
    big = max(man_rings, key=lambda r: abs(area2(r)))
    xs = [p[0] for p in big]; us = [p[1] for p in big]
    OX = (min(xs) + max(xs)) / 2.0
    OU = min(us)
    ISLAND_LEN = max(us) - OU
    print('island length m', round(ISLAND_LEN), 'width m', round(max(xs) - min(xs)))

    def local(lon, lat):
        x, u = proj_raw(lon, lat)
        return x - OX, u - OU

    def enc(pts):   # decimetres, flat list
        o = []
        for x, u in pts:
            o.append(int(round(x * 10))); o.append(int(round(u * 10)))
        return o

    def ring_local(r, tol):
        pts = dp_ring([local(lon, lat) for lon, lat in r[:-1]], tol)
        if area2(pts) < 0:
            pts.reverse()
        return pts

    land = [enc(ring_local(r, 1.0)) for rec in boro for r in polys_of(rec.get('the_geom'))]

    # ---- surrounding boroughs ----
    others = []
    for rec in load(os.path.join(raw, 'boro_other.json')):
        for r in polys_of(rec.get('the_geom')):
            pts = ring_local(r, 25.0)
            if any(-20000 < x < 20000 and -8000 < u < 30000 for x, u in pts) and len(pts) >= 4:
                others.append(enc(pts))

    # ---- New Jersey: hand-drawn approximate west shore (not from a dataset) ----
    nj = [(40.95, -73.915), (40.90, -73.935), (40.87, -73.955), (40.84, -73.962), (40.82, -73.9725),
          (40.80, -73.9765), (40.79, -73.995), (40.77, -74.018), (40.745, -74.030), (40.72, -74.035),
          (40.70, -74.050), (40.68, -74.068), (40.655, -74.075), (40.655, -74.6), (40.95, -74.6)]
    njp = [local(lon, lat) for lat, lon in nj]
    if area2(njp) < 0:
        njp.reverse()

    # ---- Central Park ----
    park = []
    for rec in load(os.path.join(raw, 'park.json')):
        for r in polys_of(rec.get('multipolygon')):
            park.append(enc(ring_local(r, 1.0)))

    # ---- streets ----
    streets = []
    for f in sorted(glob.glob(os.path.join(raw, 'st_*.json'))):
        for rec in load(f):
            if rec.get('rw_type') not in ('1', '2', '3'):
                continue
            g = rec.get('the_geom')
            if not isinstance(g, dict) or g.get('type') != 'MultiLineString':
                continue
            for line in g.get('coordinates') or []:
                pts = []
                for p in line:
                    if isinstance(p, list) and len(p) >= 2:
                        lon, lat = num(p[0]), num(p[1])
                        if lon is not None and lat is not None and -75 < lon < -73 and 40 < lat < 41.5:
                            pts.append(local(lon, lat))
                pts = dp(pts, 1.5)
                if len(pts) >= 2:
                    streets.append(enc(pts))

    # ---- buildings ----
    blds = []
    skipped = 0
    for f in sorted(glob.glob(os.path.join(raw, 'bld_*.json'))):
        for rec in load(f):
            if rec.get('last_status_type') in ('Marked for Demolition',):
                skipped += 1; continue
            h = num(rec.get('height_roof'))
            h = h * FT if h and h > 0 else 9.0           # fallback: ~3 storeys
            h = min(max(h, 3.0), 600.0)
            for r in polys_of(rec.get('the_geom')):
                pts = [local(lon, lat) for lon, lat in r[:-1]]
                if abs(area2(pts)) / 2 < 12.0:           # < 12 m2: sheds, booths
                    skipped += 1; continue
                tol = 0.4
                sp = dp_ring(pts, tol)
                while len(sp) > 255:
                    tol *= 1.6; sp = dp_ring(pts, tol)
                if len(sp) < 3 or abs(area2(sp)) / 2 < 8.0:
                    skipped += 1; continue
                if area2(sp) < 0:
                    sp.reverse()
                q = [(int(round(x * 10)), int(round(u * 10))) for x, u in sp]
                if any(abs(q[i][0] - q[i - 1][0]) > 32000 or abs(q[i][1] - q[i - 1][1]) > 32000 for i in range(len(q))):
                    skipped += 1; continue
                blds.append((q, int(round(h * 10))))
    blds.sort(key=lambda b: min(v[1] for v in b[0]))      # by southern extent
    nv = array('B'); hh = array('H'); start = array('i'); deltas = array('h')
    for q, h in blds:
        nv.append(len(q)); hh.append(min(h, 65000))
        start.extend(q[0])
        for i in range(1, len(q)):
            deltas.append(q[i][0] - q[i - 1][0]); deltas.append(q[i][1] - q[i - 1][1])
    print('buildings', len(blds), 'skipped', skipped, 'vertices', sum(nv), 'streets', len(streets))

    data = {
        'meta': {
            'source': 'NYC Open Data: Building Footprints (5zhs-2jue), Borough Boundaries (gthc-hcne), '
                      'Parks Properties (enfh-gkve), Street Centerline (inkn-q76z); New Jersey shore hand-drawn',
            'gridDeg': 29, 'lat0': LAT0, 'lon0': LON0, 'ox': OX, 'ou': OU,
            'islandLen': ISLAND_LEN, 'unit': 'decimetres', 'buildings': len(blds)
        },
        'land': land, 'others': others, 'nj': enc(njp), 'park': park, 'streets': streets,
        'b': {'n': len(blds), 'nv': b64(nv), 'h': b64(hh), 'start': b64(start), 'd': b64(deltas)}
    }
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(data, f, separators=(',', ':'))
    print('wrote', out, os.path.getsize(out), 'bytes')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])
