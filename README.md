# Manhattan 3D

A stylized 3D model of Manhattan that runs in the browser with three.js. It uses real building footprints and roof heights, real street
centerlines, ten detailed landmark models, traffic, and an astronomically computed night sky.

**Live page:** https://helmutqualtinger.github.io/manhattan-3d/ (the page is large, about 30 MB, so the first load takes a moment).

## What it shows

- About 45,000 buildings from NYC Open Data, extruded to their roof height (vertical exaggeration 1.5x), with procedural facade textures.
  Facade materials (brick, sandstone, concrete, glass) are assigned by a hash, not from real material data.
- Borough outlines, Central Park, water, and the real street grid, rotated 29 degrees from true north.
- Detailed models of the Empire State Building, One World Trade Center, Chrysler Building, Statue of Liberty,
  St. Patrick's Cathedral, The Dakota (stylized), Charging Bull, Alma Mater (Columbia University) and Guggenheim Museum. They glow yellow
  and can be targeted from the menu.
- Procedural Grand Central Terminal on the real footprint: 86 m south facade on 42nd Street with three arched windows between paired columns, cornice with the
- Extras, all procedural: a 120 m jet d'eau in the Reservoir (lit from below in changing colours at night), a Falcon 9 ("Falcon X") on a pad just beyond the end of the ride route, and looping fireworks where the route enters Central Park. Each has an entry in the Sights menu. The rocket lifts off when the rider reaches the finish. The Staten Island ferries are paddle steamers with colour LED strings, a foam wake and reflections; the skyline and the ferry lights are mirrored in the sea (checkbox "Reflections"). Sound effects are synthesised (Web Audio) and play only while the source is in view.
  Glory of Commerce group and clock, side walls with arched bays and the mansard roof; the arched windows glow at night.
- Procedural Rockefeller Center (30 Rock in setback tiers on the real footprint, Radio City Music Hall, sunken plaza with ice rink and skaters,
  Prometheus, Christmas tree with lights, flags, Channel Gardens) and the Staten Island Ferry: terminals at Whitehall and St. George with slips,
  and three double-ended ferries sailing between them. Both are simplified models, not photogrammetry.
- Traffic of about 4,000 vehicles on the street centerlines: yellow cabs, MTA-style buses and private cars (sedan, SUV, hatchback).
  There are no traffic lights or car-following rules, so vehicles can overlap.
- A night mode with the Sun, Moon (position, parallax and phase), about 5,000 stars and the 110 Messier objects for a chosen New York time.
- The Milky Way (NASA SVS Deep Star Maps, public domain) in the night sky; the "Moon" button jumps to the next dark time with the Moon up and looks at it.
- Clicking a Messier object in the night sky opens a window with a description and, for 29 objects, an embedded photograph from Wikimedia Commons (NASA/ESA public domain, a few CC0 or CC BY 4.0; credit and licence are shown, `messier_images.js`). 81 more load from the Huchenfeld Observatory.
  Windows switch on and off at random, and vehicles have headlights.

## Controls

One navigation mode: a first-person camera that moves at any height. Fly low to walk the streets.

| Action | Input |
|---|---|
| Look around, up to the zenith | Drag (the scene follows the pointer) |
| Move forward and back (zoom) | Mouse wheel, trackpad scroll or pinch |
| Move | `W`/`A`/`S`/`D` or arrows; `Space`/`E` up, `C`/`Q` down; `Shift` faster. Speed grows with the height above the street |
| Fly to a point | Click; double-click gets close; clicking the sky turns the view toward it |
| Sights | Panel list: flies next to a landmark and looks at it. `U` turns toward the Moon or the sky |
| Night mode | Panel, "Sky": New York time, speed, light pollution, Messier objects |
| Night mode by link | `?night=1`, optionally `&time=2026-12-24T22:30` (New York time; `time` alone also switches night mode on) |
| Fly to a sight by link | `&go=empire_state_building` (or a part of the name: `empire`, `times_square`, `ferry`, `liberty`, `bull`, `rockefeller`, `un`, `wtc`); e.g. `manhattan.html?night=1&go=empire` |
| Ergometer ride | Panel, "Ergometer ride": one-way ride on a yellow lane from the Whitehall ferry terminal to the Inwood Hill Nature Center at the northern tip of Manhattan (22 km); `&ride=1` starts it on load, `&ride=sim` starts it straight in simulation mode (no ergometer, arrow keys set the speed) (demo unless an ergometer answers) |

Buildings block the camera below their roofs, and the street is the floor.

## Run locally

Open `manhattan.html` (or `index.html`) in a browser. All data is embedded, so no server is needed. three.js is loaded from unpkg, so an
internet connection is required.

## Rebuild the data

The raw downloads and source models are not in the repository (about 130 MB). Scripts in `tools/` rebuild the embedded data:

```sh
# buildings, streets, boroughs, park: put the NYC Open Data downloads in data_raw/ (see the docstring of build_data.py)
python3 -I tools/build_data.py data_raw manhattan_buildings.json
python3 -I tools/inline_data.py manhattan.html manhattan_buildings.json

# stars and Messier objects (d3-celestial GeoJSON files)
python3 -I tools/build_stars_data.py stars.6.json messier.json stars_data.js
# Messier photographs (public domain NASA/ESA, from Wikimedia Commons; needs curl and ImageMagick)
python3 -I tools/build_messier_images.py messier_images.js

# landmark models: download CC BY models from Sketchfab (needs a free API token in SKETCHFAB_TOKEN), then optimize and embed
SKETCHFAB_TOKEN=... python3 -I tools/fetch_sights.py sights_models
npx @gltf-transform/cli optimize sights_models/KEY/scene.gltf sights_opt/KEY.glb --compress false --texture-compress webp --texture-size 512
python3 -I tools/build_sights_data.py sights_opt sights_data.js KEY ...
```

## Known limits

- The page was checked for syntax errors and the sky formulas against known events (a solar eclipse, a full moon, Polaris, Sirius). Large parts were
  not verified in a browser: model orientation on their sites, frame rate, and the look of the night sky.
- The Moon is drawn at twice its real angular size, without libration. Planets, the Milky Way and atmospheric refraction are not modelled.
- Landmark models have no verified yaw. Some are stylized (The Dakota) or simplified.
- No building interiors, no bridges or tunnels, no water collision for the walker.

## Prompt history

[prompt.html](prompt.html) lists the prompts used to build this model, as collapsible dialogs with a short result each
(https://helmutqualtinger.github.io/manhattan-3d/prompt.html).

## Attribution

See [ATTRIBUTION.md](ATTRIBUTION.md). The landmark models are CC BY 4.0 and credit their authors; map data comes from NYC Open Data.

## License

No license has been chosen for the code yet; all rights are reserved until one is added. Third-party assets keep their own licenses.

## Brooklyn Bridge

Procedural model (towers with pointed arches, deck with promenade, anchorages, approaches, main cables, suspenders, diagonal stays, night lights on the cables), built in code from the published main dimensions; vertical exaggeration as for the buildings.

## Ergometer ride

A one-way ride from the Whitehall ferry terminal to the Inwood Hill Nature Center (Indian Road, Inwood Hill Park, northern tip of Manhattan; about 22 km, route from `tools/build_route.py`: shortest way over the street centrelines with a penalty for turns and for leaving the straight line start-end (keeps it off the shore highways, so it runs up Fifth Avenue), streets whose lane would touch a building footprint are left out, the start is on the street outside the terminal, corners rounded, drawn as a yellow lane).

- **Speed from the ergometer:** the speed follows from the measured power with the physics of the roma project: `P * 0.97 = (0.006 * m * g * cos + m * g * sin + 0.5 * 1.2 * 0.38 * v^2) * v`, with the weight of rider and bike (default 88 kg) and the real gradient of the road (terrain without the 1.5 times vertical exaggeration).
- **Connect:** *Connect ergometer (Bluetooth)* pairs a Christopeit AX 4000 directly (Web Bluetooth, FTMS; Chrome, Edge or Brave, also on GitHub Pages). Alternatively serve the page from the ergometer server (`uv run ergometer.py --panel --site <this folder>`, then open `http://127.0.0.1:8050/site/manhattan.html?ride=1`). The ergometer accepts only one connection. Without an ergometer the ride is a simulation: the Up/Down arrow keys set the speed (1 km/h per press, 5 with Shift, start at 25 km/h) and the power is calculated from it.
- **Resistance:** the mean gradient of the next 100 m is scaled onto the levels 7 to 15 (new level only after more than 0.75 levels of change, at most every 3 s), as in roma.
- **Four more riders** have the same weight and a power scattered round the reference power (normal distribution, spread in per cent, plus slow swings). The table shows order, power, speed and gap.
- Frame rate: the current fps is shown at the bottom right. Park trees are deciduous (trunk plus a lumpy broad crown).
- Help: the long texts (about the model, navigation, sky markers, the ride, credits and data sources) are in a separate, movable *Help* window opened by the **?** button next to the flag.
- Settings: panel positions and minimized state, the display options, the sky speed and the ride settings (weight, reference power, scatter) are kept in the browser (localStorage, key `manhattanSettings`; the language in `lang`). URL switches such as `?night=1` win and are not stored.
- Languages: the interface is available in English, German, Italian, French and Russian (`i18n.js`). The flag button next to the compass opens a menu; the choice is kept in the browser, `?lang=de|it|fr|ru|en` sets it from the URL, and the first visit follows the browser language. Place names, the 3D model credits, the Messier descriptions and the CSV column names stay as they are.
- Panels: the controls are three floating panels (*View*, *Ergometer*, *Sights*) and, during a ride, a *Speedometer* panel (gauge, elevation profile, overview map with a red dot for you and yellow dots for the other four). Drag a panel by its title bar to place it, click the button (or double-click the bar) to minimize it; Ergometer and Sights start minimized.
- Ride log: one row per second of ride time with the columns of the EUR and Donauinsel logs (time, heart rate, speed, power, altitude, lat/lon, scene x/z, distance, work, energy, cadence, grade, resistance sent/read, reference power) plus weight and mode (live/sim); *Download ride log (CSV)* in the panel or *Log (CSV)* in the ride HUD saves `manhattan_log_YYYYMMDD_HHMM.csv` (UTF-8 with BOM), also after the ride has ended.
- Traffic: during the ride vehicles stop for a rider within 14 m ahead of or beside them, also across junctions (and drive on faster if one comes up from behind); no vehicle is hidden.
- Camera: a drone 9 m behind and 3.5 m above the rider that swings 25 degrees left and right (18 s period) and follows with a lag; V (or the Camera button) cycles through three zoom-out stages (22, 45 and 90 m behind, up to 60 m high; from the second stage on the view looks over the rider onto the road ahead) the rider's eyes and a drone that circles the rider (one lap in 24 s, 14 m out, 4-6 m up). Keys: P pauses, Esc ends the ride.
- Not tested with a real ergometer yet; the Bluetooth part is taken over from the roma project.

A black panther (CC BY model, `panther_data.js`, built by `tools/build_panther_data.py`) chases the rider: it waits at the start, sets off once you are 3 m ahead and keeps 3 m behind you, walking, trotting or galloping with your speed (the skeleton is driven in code, the model only has a standing clip); a hyena (CC BY-NC-SA model, `hyena_data.js`, non-commercial only, see `ATTRIBUTION.md`) gallops beside it; checkbox "Panther and hyena chase the rider".

The riders use a decimated CC BY road-cyclist model (`rider_data.js`, credit in `ATTRIBUTION.md`); the wheels roll and the legs (procedural, two-bone IK) pedal; jersey and helmet colours are recoloured per rider from the model texture.
