#!/usr/bin/env python3
"""Embed optimized landmark GLB files in sights_data.js (base64) so manhattan.html works from file://.

Usage: python3 -I build_sights_data.py GLB_DIR OUT_JS key1 key2 ...
Each key is the GLB file name without extension (see LANDMARKS in manhattan.html).
Create the GLBs first, for example:
  npx @gltf-transform/cli optimize in/scene.gltf out/KEY.glb --compress false --texture-compress webp --texture-size 512
"""
import base64, json, os, sys

glb_dir, out = sys.argv[1], sys.argv[2]
with open(out, 'w') as f:
    f.write('window.SIGHTS={\n')
    for k in sys.argv[3:]:
        with open(os.path.join(glb_dir, k + '.glb'), 'rb') as g:
            f.write('%s:"%s",\n' % (json.dumps(k), base64.b64encode(g.read()).decode()))
    f.write('};\n')
print(os.path.getsize(out), 'bytes')
