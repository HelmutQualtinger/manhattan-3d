#!/usr/bin/env python3
"""Pack the Sketchfab model "black panther" (kenchoo, CC BY 4.0) into panther_data.js.

The original GLB is 6.5 MB. The page animates the skeleton itself (the model only has a
standing/looking-around clip), so this script drops the animation, keeps only the buffer
views that meshes and skins use, and re-encodes the 1024 px PNG textures as JPEG.

Usage:  python3 -I tools/build_panther_data.py "<unzipped>/source/black panther.glb" panther_data.js
        python3 -I tools/build_panther_data.py hyena.glb hyena_data.js HYENA_GLB keep    (keeps the animation clip, names the global)
The input is untrusted data: it is only parsed, never executed.
"""
import base64, io, json, struct, sys
from PIL import Image

src, dst = sys.argv[1], sys.argv[2]
VAR = sys.argv[3] if len(sys.argv) > 3 else 'PANTHER_GLB'
KEEP = len(sys.argv) > 4 and sys.argv[4] == 'keep'
b = open(src, 'rb').read()
assert b[:4] == b'glTF'
L, = struct.unpack('<I', b[12:16])
g = json.loads(b[20:20 + L])
binchunk = b[20 + L + 8:]

# 1) drop animations
if not KEEP: g.pop('animations', None)

# 2) accessors that are still used
used = set()
for an in g.get('animations', []):
    for sm in an['samplers']: used.update((sm['input'], sm['output']))
for m in g['meshes']:
    for p in m['primitives']:
        used.update(p['attributes'].values())
        if 'indices' in p: used.add(p['indices'])
        for t in p.get('targets', []): used.update(t.values())
for s in g.get('skins', []):
    if 'inverseBindMatrices' in s: used.add(s['inverseBindMatrices'])
order = sorted(used)
amap = {o: i for i, o in enumerate(order)}
newacc = [g['accessors'][o] for o in order]
for m in g['meshes']:
    for p in m['primitives']:
        p['attributes'] = {k: amap[v] for k, v in p['attributes'].items()}
        if 'indices' in p: p['indices'] = amap[p['indices']]
        for t in p.get('targets', []):
            for k in t: t[k] = amap[t[k]]
for s in g.get('skins', []):
    if 'inverseBindMatrices' in s: s['inverseBindMatrices'] = amap[s['inverseBindMatrices']]
for an in g.get('animations', []):
    for sm in an['samplers']: sm['input'] = amap[sm['input']]; sm['output'] = amap[sm['output']]

# 3) buffer views still used (copy whole views, keep stride)
vused = sorted({a['bufferView'] for a in newacc if 'bufferView' in a})
out = bytearray()
newbv, vmap = [], {}
def add_view(data, extra=None):
    while len(out) % 4: out.append(0)
    v = {'buffer': 0, 'byteOffset': len(out), 'byteLength': len(data)}
    if extra: v.update(extra)
    out.extend(data)
    newbv.append(v)
    return len(newbv) - 1
for vi in vused:
    v = g['bufferViews'][vi]
    o = v.get('byteOffset', 0)
    extra = {k: v[k] for k in ('byteStride', 'target') if k in v}
    vmap[vi] = add_view(binchunk[o:o + v['byteLength']], extra)
for a in newacc:
    if 'bufferView' in a: a['bufferView'] = vmap[a['bufferView']]
g['accessors'] = newacc

# 4) textures: PNG -> JPEG
for im in g['images']:
    v = g['bufferViews'][im['bufferView']]
    o = v.get('byteOffset', 0)
    img = Image.open(io.BytesIO(binchunk[o:o + v['byteLength']])).convert('RGB')
    if max(img.size) > 1024: img = img.resize((1024, 1024 * img.size[1] // img.size[0]) if img.size[0] >= img.size[1] else (1024 * img.size[0] // img.size[1], 1024), Image.LANCZOS)
    buf = io.BytesIO()
    img.save(buf, 'JPEG', quality=86, optimize=True)
    im['bufferView'] = add_view(buf.getvalue())
    im['mimeType'] = 'image/jpeg'
g['bufferViews'] = newbv
g['buffers'] = [{'byteLength': len(out)}]

# 5) write GLB
js = json.dumps(g, separators=(',', ':')).encode()
js += b' ' * (-len(js) % 4)
while len(out) % 4: out.append(0)
glb = b'glTF' + struct.pack('<II', 2, 12 + 8 + len(js) + 8 + len(out)) \
    + struct.pack('<I', len(js)) + b'JSON' + js + struct.pack('<I', len(out)) + b'BIN\0' + bytes(out)
open(dst, 'w').write('window.' + VAR + ' = "' + base64.b64encode(glb).decode() + '";\n')
print('glb', len(glb), 'bytes, js', len(glb) * 4 // 3, 'bytes')
