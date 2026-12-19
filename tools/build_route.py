#!/usr/bin/env python3
"""Route for the ergometer ride: Dijkstra with a turn penalty over the street centrelines of manhattan_buildings.json.

Usage: python3 -I tools/build_route.py manhattan_buildings.json OUT.json
Start: Whitehall ferry terminal, end: North Harlem. Writes {"route": [[x, u], ...]} in decimetres (island-local frame).
"""
import array, base64, heapq, json, math, sys, collections

START = (4000, 890)                      # centre of the Whitehall terminal, island-local decimetres (FERRY_WH in manhattan.html)
TERMINAL = (3400, 4600, 550, 1230)       # x0, x1, u0, u1 of the terminal building (900 x 380 dm) plus 15 m: the ride starts on the street outside it
CLEAR = 32                               # dm: the lane (2.8 m half width) plus a margin must not touch a building footprint
RADIUS = 140                             # dm: corner radius used by manhattan.html
END_LL = (40.8300, -73.9390)             # 155th Street at Frederick Douglass Boulevard: the northern end of West Harlem (Washington Heights begins here)
SNAP = 30                                # dm: endpoints closer than 3 m are one node
TURN = 4000                              # dm of extra cost per turn of more than 35 degrees (400 m)
CORRIDOR = 6000                          # dm: an edge this far from the straight start-end line costs twice its length (keeps the ride off the shore highways)


def load_buildings(d):
    B = d["b"]
    def dec(s, code):
        a = array.array(code); a.frombytes(base64.b64decode(s)); return a
    nv, st, dl = dec(B["nv"], "B"), dec(B["start"], "i"), dec(B["d"], "h")
    polys, di = [], 0
    for b in range(B["n"]):
        x, u = st[2 * b], st[2 * b + 1]; xs, us = [x], [u]
        for _ in range(1, nv[b]):
            x += dl[di]; u += dl[di + 1]; di += 2; xs.append(x); us.append(u)
        polys.append((xs, us, min(xs), max(xs), min(us), max(us)))
    grid = collections.defaultdict(list)
    for k, p in enumerate(polys):
        for i in range(int(p[2] // 500), int(p[3] // 500) + 1):
            for j in range(int(p[4] // 500), int(p[5] // 500) + 1): grid[(i, j)].append(k)
    def inside(x, u):
        for k in grid.get((int(x // 500), int(u // 500)), ()):
            xs, us, x0, x1, u0, u1 = polys[k]
            if x < x0 or x > x1 or u < u0 or u > u1: continue
            ins, j = False, len(xs) - 1
            for i in range(len(xs)):
                if (us[i] > u) != (us[j] > u) and x < (xs[j] - xs[i]) * (u - us[i]) / (us[j] - us[i]) + xs[i]: ins = not ins
                j = i
            if ins: return True
        return False
    return inside


def hits(inside, a, b, step=20):
    """True when a lane along a-b (half width CLEAR) touches a building."""
    L = math.dist(a, b); n = max(1, int(L / step)); tx, tu = (b[0] - a[0]) / (L or 1), (b[1] - a[1]) / (L or 1)
    for q in range(n + 1):
        x = a[0] + (b[0] - a[0]) * q / n; u = a[1] + (b[1] - a[1]) * q / n
        for off in (-CLEAR, 0, CLEAR):
            if inside(x - tu * off, u + tx * off): return True
    return False


def rounded(pts):                                           # the same corner rounding as RIDE in manhattan.html
    out = [pts[0]]
    for i in range(1, len(pts) - 1):
        a, b, c = pts[i - 1], pts[i], pts[i + 1]; l1, l2 = math.dist(a, b), math.dist(b, c); dd = min(RADIUS, l1 * .45, l2 * .45)
        A = (b[0] + (a[0] - b[0]) / l1 * dd, b[1] + (a[1] - b[1]) / l1 * dd); Bp = (b[0] + (c[0] - b[0]) / l2 * dd, b[1] + (c[1] - b[1]) / l2 * dd)
        for k in range(7):
            t = k / 6; q = 1 - t; out.append((q * q * A[0] + 2 * q * t * b[0] + t * t * Bp[0], q * q * A[1] + 2 * q * t * b[1] + t * t * Bp[1]))
    out.append(pts[-1]); return out


def main(src, dst):
    d = json.load(open(src))
    m = d["meta"]
    th = math.radians(m["gridDeg"]); c, s = math.cos(th), math.sin(th)
    lat, lon = END_LL
    n = (lat - m["lat0"]) * 111132; e = (lon - m["lon0"]) * 111320 * math.cos(math.radians(lat))
    end = ((e * c - n * s - m["ox"]) * 10, (e * s + n * c - m["ou"]) * 10)
    inside = load_buildings(d)
    key = lambda x, y: (round(x / SNAP), round(y / SNAP))
    pos, adj = {}, collections.defaultdict(list)
    for st in d["streets"]:
        pts = [(st[i], st[i + 1]) for i in range(0, len(st), 2)]
        for a, b in zip(pts, pts[1:]):
            ka, kb = key(*a), key(*b)
            if ka == kb: continue
            pos.setdefault(ka, a); pos.setdefault(kb, b)
            w = math.dist(a, b)
            adj[ka].append((kb, w)); adj[kb].append((ka, w))
    def line_x(u):                                      # x of the straight line from start to end at height u
        return START[0] + (end[0] - START[0]) * (u - START[1]) / (end[1] - START[1])
    comp, seen = {}, set()                              # only the big connected part of the street graph is usable
    for k0 in pos:
        if k0 in seen: continue
        stack, members = [k0], []; seen.add(k0)
        while stack:
            k = stack.pop(); members.append(k)
            for k2, _ in adj[k]:
                if k2 not in seen: seen.add(k2); stack.append(k2)
        for k in members: comp[k] = len(members)
    big = max(comp.values())
    outside = lambda k: comp[k] == big and not (TERMINAL[0] <= pos[k][0] <= TERMINAL[1] and TERMINAL[2] <= pos[k][1] <= TERMINAL[3])
    near = lambda p, ok=lambda k: True: min((k for k in pos if ok(k)), key=lambda k: math.dist(pos[k], p) + (0 if len(adj[k]) > 1 else 1e6))
    b = near(end, lambda k: comp[k] == big)
    a = None
    banned, cache = set(), {}
    def free(k, k2):                                    # the lane along this street does not touch a building
        if (k, k2) in banned or (k2, k) in banned: return False
        if (k, k2) not in cache: cache[(k, k2)] = cache[(k2, k)] = not hits(inside, pos[k], pos[k2])
        return cache[(k, k2)]
    def solve():
        best, prev, pq = {(a, None): 0}, {}, [(0, a, None)]       # state = (node, previous node); the turn penalty needs the incoming direction
        while pq:
            cost, k, p = heapq.heappop(pq)
            if cost > best.get((k, p), 1e18): continue
            if k == b:
                path, st = [], (k, p)
                while st: path.append(st[0]); st = prev.get(st)
                return path[::-1]
            for k2, w in adj[k]:
                if k2 == p or not free(k, k2): continue          # no U-turns
                pen = 0
                if p is not None:
                    v1 = (pos[k][0] - pos[p][0], pos[k][1] - pos[p][1]); v2 = (pos[k2][0] - pos[k][0], pos[k2][1] - pos[k][1])
                    ang = abs(math.atan2(v1[0] * v2[1] - v1[1] * v2[0], v1[0] * v2[0] + v1[1] * v2[1]))
                    if ang > math.radians(35): pen = TURN
                mx, mu = (pos[k][0] + pos[k2][0]) / 2, (pos[k][1] + pos[k2][1]) / 2
                nc = cost + w * (1 + abs(mx - line_x(mu)) / CORRIDOR) + pen
                if nc < best.get((k2, k), 1e18):
                    best[(k2, k)] = nc; prev[(k2, k)] = (k, p); heapq.heappush(pq, (nc, k2, k))
        sys.exit("no route")
    def simplify(path):                                 # drop collinear points
        pts = [pos[k] for k in path]; out = [pts[0]]
        for i in range(1, len(pts) - 1):
            v1 = (pts[i][0] - out[-1][0], pts[i][1] - out[-1][1]); v2 = (pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1])
            if abs(v1[0] * v2[1] - v1[1] * v2[0]) > 0.02 * math.hypot(*v1) * math.hypot(*v2): out.append(pts[i])
        out.append(pts[-1]); return out
    cands = sorted((k for k in pos if outside(k)), key=lambda k: math.dist(pos[k], START))
    reach = {}                                          # nodes reachable from the goal over free edges: the start must be one of them
    stack = [b]; reach[b] = 1
    while stack:
        k = stack.pop()
        for k2, _ in adj[k]:
            if k2 not in reach and free(k, k2): reach[k2] = 1; stack.append(k2)
    a = next(k for k in cands if k in reach)
    print("start node", pos[a], "(", round(math.dist(pos[a], START) / 10), "m from the terminal centre )")
    for rnd in range(30):                               # corners are rounded on the page: check the rounded lane and ban the street at a bad corner
        path = solve(); out = simplify(path)
        r = rounded(out); bad = [(p, q) for p, q in zip(r, r[1:]) if hits(inside, p, q)]
        if not bad: break
        px, pu = bad[0][0]; k = min(path, key=lambda k: math.dist(pos[k], (px, pu))); i = path.index(k)
        for j in (i - 1, i + 1):
            if 0 <= j < len(path): banned.add((path[j], k))
        print("round", rnd, "lane touches a building near", (round(px), round(pu)), "- street banned")
    else:
        sys.exit("no route clear of buildings")
    dev = max(abs(x - line_x(u)) for x, u in out)
    length = sum(math.dist(p, q) for p, q in zip(out, out[1:])) / 10
    print("max distance from the straight line:", round(dev / 10), "m;", len(path), "nodes,", len(out), "points,", round(length / 1000, 2), "km;", len(banned), "streets banned")
    json.dump({"route": [[round(x), round(y)] for x, y in out]}, open(dst, "w"))


main(sys.argv[1], sys.argv[2])
