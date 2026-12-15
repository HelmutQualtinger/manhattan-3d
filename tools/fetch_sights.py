import os, sys, json, re, ssl, urllib.request, urllib.parse, zipfile
CTX = ssl.create_default_context(cafile='/etc/ssl/cert.pem')
out = sys.argv[1]
tok = os.environ["SKETCHFAB_TOKEN"]
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/120 Safari/537.36"
OK = {"CC Attribution", "CC0 Public Domain"}
MAXF = 150000
OVERRIDE = {"guggenheim_museum":"11551548e9784079bd6e2f4d6eecbe96","empire_state_building":"2174e71baa1d43e896461ed149dad54a","dakota_building":"0c770e8c05b540a894b9d563018b0bf9","charging_bull":"3c0ad02af35d490b8c4163b3bbab905e","alma_mater_columbia":"cdf8f9aef6354ee49c7cf801176d8a44","one_world_trade_center":"44e60b2d0d764fdab74d33703847d38e","chrysler_building":"26be9287b12d4234af009e4162135897"}
ONLY = set(sys.argv[2:])
sights = {
 "dakota_building": "", "charging_bull": "", "alma_mater_columbia": "",
 "empire_state_building": "empire state building",
 "one_world_trade_center": "one world trade center",
 "chrysler_building": "chrysler building",
 "flatiron_building": "flatiron building",
 "grand_central_terminal": "grand central terminal",
 "rockefeller_center": "rockefeller center 30 rock",
 "statue_of_liberty": "statue of liberty",
 "brooklyn_bridge": "brooklyn bridge",
 "st_patricks_cathedral": "st patricks cathedral new york",
 "metropolitan_museum_of_art": "metropolitan museum of art new york",
 "guggenheim_museum": "guggenheim museum new york",
 "un_headquarters": "united nations headquarters new york",
 "radio_city_music_hall": "radio city music hall",
 "whitney_museum": "whitney museum",
 "american_museum_of_natural_history": "american museum of natural history",
 "times_square": "times square",
 "vessel_hudson_yards": "vessel hudson yards",
 "woolworth_building": "woolworth building",
 "new_york_stock_exchange": "new york stock exchange",
 "moma": "museum of modern art new york",
}
def get(url, auth=False):
    h = {"User-Agent": UA}
    if auth: h["Authorization"] = "Token " + tok
    return urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=120, context=CTX)
rows = []
for key, q in sights.items():
    if ONLY and key not in ONLY: continue
    if key in OVERRIDE:
        r = json.load(get("https://api.sketchfab.com/v3/models/" + OVERRIDE[key]))
        r["viewerUrl"] = r.get("viewerUrl") or r["uri"]
    else:
        try:
            u = "https://api.sketchfab.com/v3/search?" + urllib.parse.urlencode({"type":"models","q":q,"downloadable":"true","count":24})
            res = json.load(get(u))["results"]
        except Exception as e:
            print(key, "search failed", e); continue
        words = [w for w in re.findall(r"[a-z]+", q) if len(w) > 3]
        c = [r for r in res if (r.get("license") or {}).get("label") in OK
             and 2000 <= r["faceCount"] <= MAXF
             and all(w in r["name"].lower() for w in words[:2])]
        c.sort(key=lambda r: -r["faceCount"])
        if not c:
            print(key, "no suitable CC-BY model"); continue
        r = c[0]
    d = os.path.join(out, key); os.makedirs(d, exist_ok=True)
    try:
        info = json.load(get("https://api.sketchfab.com/v3/models/%s/download" % r["uid"], True))
        z = os.path.join(d, "model.zip")
        with open(z, "wb") as f: f.write(get(info["gltf"]["url"]).read())
        with zipfile.ZipFile(z) as zf:
            for n in zf.namelist():
                p = os.path.realpath(os.path.join(d, n))
                if not p.startswith(os.path.realpath(d) + os.sep) or n.endswith("/"): continue
                os.makedirs(os.path.dirname(p), exist_ok=True)
                with open(p, "wb") as f: f.write(zf.read(n))
        os.remove(z)
    except Exception as e:
        print(key, "download failed", e); continue
    rows.append((key, r["name"], r["user"]["displayName"], r["license"]["label"], r["faceCount"], r["viewerUrl"]))
    print("OK", key, "|", r["name"], "|", r["faceCount"])
with open(os.path.join(out, "ATTRIBUTION_SKETCHFAB_new.md"), "w") as f:
    f.write("# Sketchfab-Modelle\n\n| Ordner | Titel | Urheber | Lizenz | Flächen | Quelle |\n|---|---|---|---|---|---|\n")
    for k, n, a, l, fc, v in rows:
        f.write("| %s | %s | %s | %s | %d | %s |\n" % (k, n.replace("|","/"), a.replace("|","/"), l, fc, v))
