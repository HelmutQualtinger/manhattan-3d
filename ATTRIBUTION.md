# Attribution

## Landmark 3D models (Sketchfab, CC BY 4.0)

The models were simplified (mesh reduction, textures resized to 512 px, WebP), rescaled to the real height or footprint of each
landmark and embedded in `sights_data.js`. They carry no endorsement by their authors.

| Landmark | Title | Author | Source |
|---|---|---|---|
| Empire State Building | Empire State Building | NanoRay | https://sketchfab.com/3d-models/empire-state-building-2174e71baa1d43e896461ed149dad54a |
| One World Trade Center | One World Trade Center | NanoRay | https://sketchfab.com/3d-models/one-world-trade-center-44e60b2d0d764fdab74d33703847d38e |
| Chrysler Building | Chrysler Building | NanoRay | https://sketchfab.com/3d-models/chrysler-building-26be9287b12d4234af009e4162135897 |
| Flatiron Building | not a Sketchfab model: built in code from the real building footprint (the available photo models were open shells or city blocks) | | |
| Statue of Liberty | Statue Of Liberty Low Poly | e-sfera | https://sketchfab.com/3d-models/e899267a0951468aaa868e5daf22c290 |
| St. Patrick's Cathedral | St Patrick's Cathedral | ishan.bs2015 | https://sketchfab.com/3d-models/9b5eabde34674054b488e95d5937195f |
| The Dakota (stylized, cartoon-like) | Stylized Dakota Building | Cristian Rangel | https://sketchfab.com/3d-models/stylized-dakota-building-0c770e8c05b540a894b9d563018b0bf9 |
| Charging Bull | Charging Bull | gelmi.com.br | https://sketchfab.com/3d-models/charging-bull-3c0ad02af35d490b8c4163b3bbab905e |
| Alma Mater (Columbia University) | Alma Mater | mkturkcan | https://sketchfab.com/3d-models/alma-mater-cdf8f9aef6354ee49c7cf801176d8a44 |
| Guggenheim Museum | Guggenheim NYC | vSpline | https://sketchfab.com/3d-models/guggenheim-nyc-11551548e9784079bd6e2f4d6eecbe96 |

License text: https://creativecommons.org/licenses/by/4.0/

## Data

- **Buildings, borough boundaries, parks, street centerlines:** NYC Open Data (Building Footprints `5zhs-2jue`, Borough Boundaries
  `gthc-hcne`, Parks Properties `enfh-gkve`, Street Centerline `inkn-q76z`), City of New York. The New Jersey shore is hand-drawn.
- **Stars and Messier objects:** [d3-celestial](https://github.com/ofrohn/d3-celestial) by Olaf Frohn (BSD-3-Clause), built from the Yale Bright Star
  Catalog / Hipparcos and the Messier catalog.
- **three.js:** MIT license, loaded from unpkg at runtime.

Vehicles, facade textures, the Moon surface and the launch sound are procedural; none uses third-party assets.

## OpenStreetMap

The footpaths and water bodies of Central Park come from OpenStreetMap, (c) OpenStreetMap contributors, licensed under the ODbL (https://www.openstreetmap.org/copyright). They were fetched with an Overpass query and processed by `tools/build_paths.py` and `tools/build_water.py`; the raw download is not committed (`data_raw/`).

## Terrain

Ground heights come from the AWS Open Data "Terrain Tiles" (Terrarium encoding, zoom 14; built from USGS 3DEP and other open elevation sources, https://registry.opendata.aws/terrain-tiles/), sampled on a 20 m grid by `tools/build_terrain.py`. The downloaded tiles are not committed (`data_raw/`).
