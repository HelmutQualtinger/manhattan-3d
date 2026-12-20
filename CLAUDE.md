# CLAUDE.md

Notes for Claude Code sessions working on this repository.

## What this is

`manhattan.html` is one self-contained page (ES module, three.js 0.160 from unpkg, no build step). Data is embedded in or next to it:
`manhattan_buildings.json` (also inlined in the HTML as `<script id="manhattanData">`), `sights_data.js` (landmark GLBs as base64) and
`stars_data.js` (stars and Messier objects), `messier_images.js` (public-domain NASA/ESA photos for the Messier click window; optional, the page guards `window.MESSIER_IMG`). `index.html` only redirects, for GitHub Pages.

## Conventions that are easy to break

- **Units and axes:** 1 unit = 100 m. The island-local frame is (x, u): x cross-island east, u along the island. Scene position is `(x, y, -u)`.
  The `island` group is rotated by -29 degrees; `content` is shifted by `MID_U` so the island is centred. World axes: x east, y up, -z true north.
  `ll(lat, lon)` converts to local (x, u). Building data is in integer decimetres.
- **Vertical exaggeration:** `VE = 1.5` applies to buildings and landmark models, not to vehicles. `GROUND_Y = 0.2` is sea level (the land slab); real ground height comes from `terrainY(x, u)` (elevation grid `DATA.terrain`, 20 m, VE applied) and everything that stands on the ground (buildings, roads, paths, trees, vehicles, landmarks, camera floor via `groundAt`) must use it.
- **Landmarks** are defined in `LANDMARKS`. `hx`/`hu` (half size in plan) remove generic footprints under a model (`underLandmark`) and define
  collision (`SKIP`). `fitM` scales by footprint instead of `heightM`. A `hx` of 0 means no footprint removal.
- **Data must work from `file://`:** do not replace the embedded data with `fetch()` of local files. The JSON fetch is only a fallback.
- **Sky:** the sky is a separate scene (`skyScene`) rendered first with `skyCamera`; the city scene is rendered second without clearing colour.
  `renderer.autoClear = false`, so both `renderer.clear()` and `clearDepth()` are called explicitly in the animation loop.
- **Navigation** is one mode (`nav`, `stepNav`): a first-person camera with yaw/pitch, free height, grab-style drag, wheel dolly, WASD, click-to-fly (`flyTo`). There is no
  OrbitControls and no separate walk mode; do not reintroduce one. `camera.near/far` follow the height above the street.
- **Collision** (`COLL.blocked(x, u, y)`) uses building footprints with roof heights; points at or above a roof are free. The camera uses it through `moveBy`.
- **Shaders:** window lights (`BLD_MAT.onBeforeCompile`) use a per-vertex `aSeed`; traffic uses `aGlow`. Both patch `#include <emissivemap_fragment>`
  of three r160 chunks, so check them when upgrading three.

## Checking changes

There is no test suite. Extract the module script and run `node --check`:

```sh
python3 -I - <<'PY'
import re
s = open('manhattan.html').read()
open('/tmp/mod_check.mjs', 'w').write(re.search(r'<script type="module">(.*?)</script>', s, re.S).group(1))
PY
node --check /tmp/mod_check.mjs
```

Geometry code can be run under node with `npm i three@0.160.0` (see the vehicle model builders). Headless Chrome with software rendering hung on this
page (about 45,000 buildings), so visual changes are best checked in a normal browser. Say plainly when something was not seen rendering.

## Data and licensing

- Raw data and source models are not committed (`data_raw/`, `sights_models/`, `sights_opt/`, `data_stars/`). Treat downloads as untrusted; the scripts
  in `tools/` validate input. Run Python with `-I`.
- Never write API tokens into files or commit messages. `tools/fetch_sights.py` reads `SKETCHFAB_TOKEN` from the environment.
- Landmark models are CC BY 4.0: keep `ATTRIBUTION.md` and the credits in the page panel in sync when adding or removing a model. Do not add models with
  NoDerivs or NonCommercial licenses; the one exception, decided by the owner (the site is non-commercial), is the hyena (`hyena_data.js`, CC BY-NC-SA 4.0, see `ATTRIBUTION.md`).
- Do not publish the session transcripts (`Prompt.md`, `Three.js*`); they contain a token.

## Ergometer ride (`RIDE`)

- `BIKE_ROUTE_DM` is the route (island-local decimetres) made by `tools/build_route.py` from the street centrelines; `RIDE` rounds the corners, resamples every 2 m and takes heights from `roadY`. The real gradient is `(roadY - GROUND_Y) / VE`, never the exaggerated height.
- While `RIDE.on` the main loop calls `RIDE.step()` instead of `stepNav()`; the camera and `nav.yaw/pitch` are set there, so leaving the ride continues from the same view.
- The physics, the Web Bluetooth code (`BT`, FTMS 0x1826) and the resistance rule are taken from `~/roma/roma3d.html`; keep them in step when one changes.
- Seen only in node with stubs (`/tmp` harness), not rendering in a browser and not with a real ergometer.
- Rider model: `rider_data.js` (`window.RIDER_GLB`, base64 GLB, CC BY, see `ATTRIBUTION.md`) is the only rider body (the old fully procedural rider was removed; riders stay hidden until it parses, `makeBike` only builds the pedalling legs, cranks and chainring); the model has no legs (cut off in Blender), nodes `WheelF`/`WheelR` roll, the pedalling legs are the procedural ones (`MODELG` hip/bottom bracket/leg lengths), jersey/helmet colours come from `recolour()` on the model texture. Rendered only in a stub scene.
- Hyena: `hyena_data.js` (`window.HYENA_GLB`, built with `tools/build_panther_data.py ... HYENA_GLB keep`) keeps the model's own gallop clip; `makeHyena` removes the non-bone position tracks (root sawtooth) and sets the playback rate from the speed; it runs beside the panther (`HYE`, `putAnimal`).
- Panther: `panther_data.js` (`window.PANTHER_GLB`, CC BY, `ATTRIBUTION.md`) is parsed in `RIDE` (`PAN`, `stepPanther`); `makePanther` (before `RIDE`) sets every driven bone to an absolute pitch/yaw/roll about the model axes (x lateral, y up, +z forward, bone names with `_`), gait blends walk/trot/gallop by speed. The glTF clip is stripped. Gait seen only in a stub scene (side-view strips); placement on the route not seen rendering.
- UI: the old single `#panel` is now `#dock` with floating `.fp` panels (`pView`, `pErgo`) and the Sights popup menu (`#sightsBtn`, `#sightMenu`, filled into `#sightList` by the script) and `pDash` (speedometer, shown during a ride, drawn by `DASH.draw()` in `RIDE`); drag/minimize is a small classic script before `sights_data.js`. Seen only in a stub page.
- Languages: `i18n.js` holds the dictionary `[en, de, it, fr, ru]` keyed by the English text of a text node (whitespace collapsed); it swaps text nodes and title/aria-label in place and `tr('English')` is used for texts made in script. A new UI text needs an entry there, or it stays English. Seen only in a stub page.
- Settings are stored in localStorage `manhattanSettings` by the panel script (restored at DOMContentLoaded, user changes only: `isTrusted`). A new option checkbox/input needs its id in `IDS` there.
