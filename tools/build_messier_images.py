#!/usr/bin/env python3
"""Build messier_images.js: public-domain NASA/ESA photos of Messier objects from Wikimedia Commons.

Usage: python3 -I tools/build_messier_images.py [OUT.js]
For every file in FILES the script asks the Commons API for licence and credit again and keeps the image only if the licence is
public domain and the credit names NASA, ESA, STScI, JPL, Hubble or a similar agency, or if the licence is CC0 or CC BY 4.0 (then the page shows credit and licence). Downloads are untrusted: the magic bytes are checked,
files go into a fresh directory under data_raw/messier_img/ and are converted to JPEG (320 px wide) with ImageMagick before they are embedded.
Output: window.MESSIER_IMG = {"M1": {"d": data URI, "c": credit, "t": Commons file name, "l": licence}, ...}
"""
import base64, json, os, re, shutil, subprocess, sys, time, urllib.parse

OUT = sys.argv[1] if len(sys.argv) > 1 else 'messier_images.js'
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15'
FILES = {
    'M1': 'Crab_Nebula.jpg',
    'M3': 'NASA’s_Hubble_Spots_Star-Spangled_Cosmic_Scene_(M3).jpg',
    'M28': 'M28_-_HST-U-V-IR.jpg',
    'M42': 'Orion_Nebula_-_Hubble_2006_mosaic_18000.jpg',
    'M43': 'M43_HST.jpg',
    'M51': 'Messier51_sRGB.jpg',
    'M56': 'Messier_56_Hubble_WikiSky.jpg',
    'M63': 'M63_(NGC_5055).jpg',
    'M65': 'Messier_65_through_the_years.jpg',
    'M68': 'Messier_68_Hubble_WikiSky.jpg',
    'M72': 'M72_Hubble_WikiSky.jpg',
    'M74': 'Webb_and_Hubble’s_Views_of_Spiral_Galaxy_NGC_628_(2024-105).png',
    'M77': 'Messier_77_spiral_galaxy_by_HST.jpg',
    'M81': 'Messier_81_HST.jpg',
    'M82': 'M82_HST_ACS_2006-14-a-large_web.jpg',
    'M87': 'Messier_87_Hubble_WikiSky.jpg',
    'M92': 'M92_Hubble_WikiSky.jpg',
    'M106': 'Messier_106_visible_and_infrared_composite.jpg',
    'M107': 'Messier_107_Hubble_WikiSky.jpg',
    # replacements for objects without a photo: public domain agency images, then CC0 / CC BY 4.0 photos (the credit and licence are shown in the window)
    'M61': 'Messier_61_looks_straight_into_the_camera.jpg',
    'M70': 'Messier_70_Hubble_WikiSky.jpg',
    'M85': 'Messier_85_Hubble_WikiSky.jpg',
    'M94': 'Messier_94_-_GALEX_-_WIKISKY.png',
    'M102': 'Ngc5866_hst_big.jpg',
    'M108': 'Messier_108_Hubble_WikiSky.jpg',
    'M7': 'Messier_7_(52109057649).jpg',
    'M48': 'Messier_48_(49606671857).jpg',
    'M97': 'Owl_Nebula,_M97,_NGC_3587_(noao0310a).jpg',
    'M109': 'M109,_NGC_3992_(noao-m109).jpg',
}
FREE = re.compile(r'^(cc0|cc[ -]by 4\.0)$', re.I)
AGENCY = re.compile(r'NASA|ESA|STScI|Hubble|JPL|Spitzer|Chandra|CXC|GALEX|WISE|Webb', re.I)


def curl(args, binary=False):
    time.sleep(1.0)
    r = subprocess.run(['curl', '-s', '-L', '-m', '90', '-A', UA] + args, capture_output=True)
    return r.stdout if binary else r.stdout.decode('utf-8', 'replace')


def clean(s, n=140):
    s = re.sub(r'<[^>]+>', ' ', s or '')
    s = re.sub(r'&[a-z]+;|&#\d+;', ' ', s)
    s = re.sub(r'\s+', ' ', s).strip()
    return s[:n]


def main():
    work = os.path.join('data_raw', 'messier_img')
    if os.path.exists(work):
        shutil.rmtree(work)
    os.makedirs(work)
    names = list(FILES.items())
    info = {}
    for k in range(0, len(names), 20):
        chunk = names[k:k + 20]
        q = urllib.parse.urlencode({'action': 'query', 'format': 'json', 'formatversion': '2', 'prop': 'imageinfo', 'iiprop': 'url|extmetadata',
                                    'iiurlwidth': 360, 'iiextmetadatafilter': 'LicenseShortName|Artist|Credit',
                                    'titles': '|'.join('File:' + f for _, f in chunk)})
        data = json.loads(curl(['https://commons.wikimedia.org/w/api.php?' + q]))
        for p in data['query']['pages']:
            ii = (p.get('imageinfo') or [None])[0]
            if ii:
                info[p['title'][5:].replace(' ', '_')] = ii
    out = {}
    for m, f in names:
        ii = info.get(f.replace(' ', '_'))
        if not ii:
            print('skip', m, 'no imageinfo'); continue
        md = ii.get('extmetadata', {})
        lic, cred, art = (clean(md.get(k, {}).get('value', ''), 400) for k in ('LicenseShortName', 'Credit', 'Artist'))
        pd = ('public domain' in lic.lower() or lic.upper().startswith('PD')) and AGENCY.search(cred + ' ' + art)
        if not (pd or FREE.match(lic.strip())):
            print('skip', m, 'licence/credit not accepted:', lic, '|', cred[:60]); continue
        url = ii.get('thumburl') or ii.get('url')
        if not re.match(r'https://(upload|thumb)\.wikimedia\.org/', url):
            print('skip', m, 'unexpected host'); continue
        raw = curl([url], binary=True)
        if not (raw[:3] == b'\xff\xd8\xff' or raw[:8] == b'\x89PNG\r\n\x1a\n'):
            print('skip', m, 'not a JPEG/PNG'); continue
        src = os.path.join(work, m + ('.png' if raw[:2] == b'\x89P' else '.jpg')); jpg = os.path.join(work, m + '_s.jpg')
        open(src, 'wb').write(raw)
        r = subprocess.run(['magick', src + '[0]', '-resize', '320x', '-background', 'black', '-flatten', '-strip', '-quality', '78', jpg], capture_output=True)
        if r.returncode or not os.path.exists(jpg):
            print('skip', m, 'convert failed'); continue
        credit = clean(art if art else cred)
        out[m] = {'d': 'data:image/jpeg;base64,' + base64.b64encode(open(jpg, 'rb').read()).decode(), 'c': credit, 't': f, 'l': lic}
        print('ok', m, len(out[m]['d']) // 1024, 'KB', lic, '|', credit[:60])
    open(OUT, 'w', encoding='utf-8').write('window.MESSIER_IMG=' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';\n')
    print(len(out), 'images,', os.path.getsize(OUT) // 1024, 'KB ->', OUT)


main()
