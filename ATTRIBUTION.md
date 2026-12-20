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

## Messier photographs (NASA / ESA public domain, plus CC0 and CC BY 4.0)

The photographs in the window that opens when a Messier object is clicked in the night sky come from Wikimedia Commons. Only files whose Commons licence is
"Public domain" and whose credit names NASA, ESA, STScI or a similar agency are used, plus a few photos under CC0 (M7, M48) or CC BY 4.0 (M97, M109) for objects
without such an image; their credit and licence are shown in the photo window (`tools/build_messier_images.py` checks the licences again when it runs).
They are scaled to 320 px and embedded in `messier_images.js`; the raw downloads are not committed (`data_raw/`). For the public domain images no credit is legally required, it is given anyway.
The descriptions are written for this project.

| Object | Commons file | Credit |
|---|---|---|
| M1 | Crab Nebula.jpg | NASA , ESA , J. Hester and A. Loll (Arizona State University) |
| M3 | NASA’s Hubble Spots Star-Spangled Cosmic Scene (M3).jpg | NASA, ESA, and A. Sarajedini (Florida Atlantic University); Processing: Gladys Kober (NASA/Catholic University of America) |
| M28 | M28 - HST-U-V-IR.jpg | Credits: NASA, ESA, STScI, R. Buonanno (Universita di Roma Tor Vergata), K. Gebhardt (University of Texas at Austin), J. Grindlay (Harvard U |
| M42 | Orion Nebula - Hubble 2006 mosaic 18000.jpg | NASA, ESA, M. Robberto (Space Telescope Science Institute/ESA) and the Hubble Space Telescope Orion Treasury Project Team |
| M43 | M43 HST.jpg | NASA, ESA, M. Robberto (Space Telescope Science Institute/ESA) and the Hubble Space Telescope Orion Treasury Project Team |
| M51 | Messier51 sRGB.jpg | NASA and European Space Agency |
| M56 | Messier 56 Hubble WikiSky.jpg | en:NASA , en:STScI , en:WikiSky |
| M63 | M63 (NGC 5055).jpg | NASA/ESA - The Hubble Legacy Archive (HLA): Space Telescope Science Institute (STScI), the Space Telescope European Coordinating Facility (S |
| M65 | Messier 65 through the years.jpg | ESA/Hubble NASA |
| M68 | Messier 68 Hubble WikiSky.jpg | en:NASA , en:STScI , en:WikiSky |
| M72 | M72 Hubble WikiSky.jpg | en:NASA , en:STScI , en:WikiSky |
| M74 | Webb and Hubble’s Views of Spiral Galaxy NGC 628 (2024-105).png | Image: NASA, ESA, CSA, STScI, Janice Lee (STScI), Thomas Williams (Oxford), PHANGS Team |
| M77 | Messier 77 spiral galaxy by HST.jpg | NASA, ESA A. van der Hoeven |
| M81 | Messier 81 HST.jpg | NASA, ESA and the Hubble Heritage Team (STScI/AURA) |
| M82 | M82 HST ACS 2006-14-a-large web.jpg | NASA, ESA, and The Hubble Heritage Team (STScI/AURA) |
| M87 | Messier 87 Hubble WikiSky.jpg | en:NASA , en:STScI , en:WikiSky |
| M92 | M92 Hubble WikiSky.jpg | en:NASA , en:STScI , en:WikiSky |
| M106 | Messier 106 visible and infrared composite.jpg | NASA, ESA, the Hubble Heritage Team (STScI/AURA), and R. Gendler (for the Hubble Heritage Team). Acknowledgment: J. GaBany |
| M107 | Messier 107 Hubble WikiSky.jpg | en:NASA , en:STScI , en:WikiSky |
| M7 | Messier 7 (52109057649).jpg | Stephen Rahn (CC0) |
| M48 | Messier 48 (49606671857).jpg | Stephen Rahn from Macon, GA, USA (CC0) |
| M61 | Messier 61 looks straight into the camera.jpg | ESA/Hubble NASA Acknowledgements: G. Chapdelaine, L. Limatola, and R. Gendler. (Public domain) |
| M70 | Messier 70 Hubble WikiSky.jpg | en:NASA , en:STScI , en:WikiSky (Public domain) |
| M85 | Messier 85 Hubble WikiSky.jpg | en:NASA , en:STScI , en:WikiSky (Public domain) |
| M94 | Messier 94 - GALEX - WIKISKY.png | NASA/JPL-Caltech (Public domain) |
| M97 | Owl Nebula, M97, NGC 3587 (noao0310a).jpg | Karen Kwitter (Williams College), Ron Downes (STScI), You-Hua Chu (University of Illinois) and NOIRLab/ NSF /AURA (CC BY 4.0) |
| M102 | Ngc5866 hst big.jpg | NASA, ESA, and The Hubble Heritage Team (STScI/AURA) (Public domain) |
| M108 | Messier 108 Hubble WikiSky.jpg | en:NASA , en:STScI , en:WikiSky (Public domain) |
| M109 | M109, NGC 3992 (noao-m109).jpg | NOIRLab/ NSF /AURA (CC BY 4.0) |

## OpenStreetMap

The footpaths, water bodies, meadows, woods and pitches of Central Park come from OpenStreetMap, (c) OpenStreetMap contributors, licensed under the ODbL (https://www.openstreetmap.org/copyright). They were fetched with an Overpass query and processed by `tools/build_paths.py`, `tools/build_water.py` and `tools/build_meadows.py`; the raw download is not committed (`data_raw/`).

## Terrain

Ground heights come from the AWS Open Data "Terrain Tiles" (Terrarium encoding, zoom 14; built from USGS 3DEP and other open elevation sources, https://registry.opendata.aws/terrain-tiles/), sampled on a 20 m grid by `tools/build_terrain.py`. The downloaded tiles are not committed (`data_raw/`).

## Messier photos of the Huchenfeld Observatory (linked, not copied)

For Messier objects without an embedded NASA/ESA photo the info window shows a photo from the series of the Sternwarte Huchenfeld (Bernd Weisheit),
https://www.pro-bw.de/messier/. The rights to these photos belong to the observatory. They are **not** part of this repository: `messier_photo_urls.js`
(built by `tools/build_messier_urls.py`) only lists their addresses, and the visitor's browser loads each image from the original server when the window
is opened (without a referrer). The window names the author and links to the page. Without `messier_photo_urls.js` the window shows only the embedded NASA/ESA photos.

## Milky Way

The Milky Way in the night sky is the NASA Scientific Visualization Studio image "Deep Star Maps 2020" (starmap_2020_4k_print.jpg, 1024 x 512, equatorial
coordinates), https://svs.gsfc.nasa.gov/4851/, credit NASA/Goddard Space Flight Center Scientific Visualization Studio, Gaia DR2: ESA/Gaia/DPAC, Ernie Wright.
NASA media are not copyrighted. The image was blurred slightly and embedded as `milkyway_data.js`. It is hidden by the "City light pollution" option and
dimmed by a bright Moon.

## Rider model (Ergometer ride)

"Cyclist - racing position - free 3d printable" by Andy woodhead, https://sketchfab.com/3d-models/cyclist-racing-position-free-3d-printable-f97acacd76be484dbf0243d82f6a1c44,
licensed CC BY 4.0 (http://creativecommons.org/licenses/by/4.0/). Changes: cobblestone base, chain and the legs below the hips removed (replaced by procedural pedalling legs), meshes decimated (about 35,000 triangles),
wheels separated so they can roll, jersey and helmet recoloured per rider, texture reduced to 1024 px WebP; embedded as `rider_data.js`. Companions get a coloured frame. There is no fallback rider: the riders appear once the model is parsed.

## Panther model (Ergometer ride)

"black panther" by kenchoo, https://sketchfab.com/3d-models/black-panther-7fca11c89cca4362a525c891a8345112, licensed CC BY 4.0
(http://creativecommons.org/licenses/by/4.0/). The model is a simple animation of "Panther 3D Model" by ₦₥₵ ฿₵ (https://skfb.ly/oQWsU, CC BY 4.0).
Changes: the animation was removed (the page drives the skeleton itself: walk, trot, gallop), unused buffers dropped, textures re-encoded as 1024 px JPEG;
embedded as `panther_data.js` by `tools/build_panther_data.py`. It follows the rider during the ride (option "Panther chases the rider").

## Hyena model (Ergometer ride) - the one non-CC-BY asset

"Hyena" by Robert_the_whale, https://sketchfab.com/3d-models/hyena-c7c1733136824c79b564f9f6c9fc7afa, licensed **CC BY-NC-SA 4.0**
(http://creativecommons.org/licenses/by-nc-sa/4.0/): attribution, **non-commercial use only**, adaptations shared under the same licence.
Changes: root translation of the gallop clip removed (the page moves the animal and sets the playback rate from the speed), unused buffers dropped,
texture re-encoded as 1024 px JPEG; embedded as `hyena_data.js` by `tools/build_panther_data.py ... keep`. `hyena_data.js` is therefore itself under
CC BY-NC-SA 4.0 and this page must stay non-commercial (no ads, no sales, no paid access) while it is included. To make the page usable commercially,
delete `hyena_data.js` (the page then runs without it) or replace it with a CC BY model.

## St. Patrick's Cathedral

Built in code (`buildPatrick()` in `manhattan.html`) on the real building footprint from NYC Open Data; no third-party model. It replaces the earlier Sketchfab scan by ishan.bs2015, which has been removed.

## Grand Central Terminal

Built in code (`buildGrandCentral()` in `manhattan.html`) on the real building footprint from NYC Open Data; no third-party model.
