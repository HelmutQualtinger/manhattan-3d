#!/usr/bin/env python3
"""Add a terrain height grid to manhattan_buildings.json as key "terrain".

Usage: python3 -I build_terrain.py TILE_DIR DATA_JSON
Elevation comes from the public AWS "Terrain Tiles" (Terrarium PNG, zoom 14; ~10 m, derived from USGS 3DEP and other open
sources, see https://registry.opendata.aws/terrain-tiles/). Tiles are downloaded into TILE_DIR (a new directory) and cached.
Output: {"x0","u0","step" (decimetres), "nx","nu", "z": base64 Int16 elevation in decimetres, row-major with x fastest}.
"""
import base64, json, math, os, ssl, sys, urllib.request
import numpy as np
from PIL import Image

tiles_dir, dst = sys.argv[1], sys.argv[2]
os.makedirs(tiles_dir, exist_ok=True)
data = json.load(open(dst, encoding='utf-8'))
M = data['meta']
TH = math.radians(M['gridDeg']); C, S = math.cos(TH), math.sin(TH)
Z = 14
CTX = ssl.create_default_context(cafile='/etc/ssl/cert.pem')
X0, X1, U0, U1, STEP = -28000, 29000, -2000, 212000, 200       # decimetres, 20 m grid


def inv(x_dm, u_dm):                                        # island-local decimetres -> lat, lon
    X, U = x_dm / 10 + M['ox'], u_dm / 10 + M['ou']
    e, n = X * C + U * S, -X * S + U * C
    lat = M['lat0'] + n / 111132.0
    return lat, M['lon0'] + e / (111320.0 * math.cos(math.radians(lat)))


def world_px(lat, lon):                                      # web-mercator pixel at zoom Z
    n = 2 ** Z * 256
    return (lon + 180) / 360 * n, (1 - math.log(math.tan(math.radians(lat)) + 1 / math.cos(math.radians(lat))) / math.pi) / 2 * n


nx, nu = (X1 - X0) // STEP + 1, (U1 - U0) // STEP + 1
lat = np.zeros((nu, nx)); lon = np.zeros((nu, nx))
for j in range(nu):
    for i in range(nx):
        lat[j, i], lon[j, i] = inv(X0 + i * STEP, U0 + j * STEP)
px = np.zeros((nu, nx)); py = np.zeros((nu, nx))
for j in range(nu):
    for i in range(nx):
        px[j, i], py[j, i] = world_px(lat[j, i], lon[j, i])
tx0, tx1, ty0, ty1 = int(px.min() // 256), int(px.max() // 256), int(py.min() // 256), int(py.max() // 256)
print('tiles', (tx1 - tx0 + 1) * (ty1 - ty0 + 1))
big = np.zeros(((ty1 - ty0 + 1) * 256, (tx1 - tx0 + 1) * 256))
for ty in range(ty0, ty1 + 1):
    for tx in range(tx0, tx1 + 1):
        path = os.path.join(tiles_dir, '%d_%d.png' % (tx, ty))
        if not os.path.exists(path):
            req = urllib.request.Request('https://s3.amazonaws.com/elevation-tiles-prod/terrarium/%d/%d/%d.png' % (Z, tx, ty), headers={'User-Agent': 'manhattan-3d-viewer/1.0'})
            open(path, 'wb').write(urllib.request.urlopen(req, timeout=60, context=CTX).read())
        a = np.asarray(Image.open(path).convert('RGB'), dtype=np.float64)
        big[(ty - ty0) * 256:(ty - ty0 + 1) * 256, (tx - tx0) * 256:(tx - tx0 + 1) * 256] = a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768
fx, fy = px - tx0 * 256 - 0.5, py - ty0 * 256 - 0.5
ix, iy = np.floor(fx).astype(int), np.floor(fy).astype(int)
ax, ay = fx - ix, fy - iy
g = lambda yy, xx: big[np.clip(yy, 0, big.shape[0] - 1), np.clip(xx, 0, big.shape[1] - 1)]
el = g(iy, ix) * (1 - ax) * (1 - ay) + g(iy, ix + 1) * ax * (1 - ay) + g(iy + 1, ix) * (1 - ax) * ay + g(iy + 1, ix + 1) * ax * ay
el = np.clip(el, 0, 200)                                     # land only: no negative (river bed) values
z = np.round(el * 10).astype(np.int16)
print('elevation m: min %.1f max %.1f mean %.1f' % (el.min(), el.max(), el.mean()))
data['terrain'] = {'x0': X0, 'u0': U0, 'step': STEP, 'nx': int(nx), 'nu': int(nu), 'z': base64.b64encode(z.astype('<i2').tobytes()).decode()}
json.dump(data, open(dst, 'w', encoding='utf-8'), separators=(',', ':'))
print('grid', nx, 'x', nu)
