import json, os, time, urllib.parse, urllib.request, io
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
UA = {"User-Agent": "Atelier360-medias/1.0 (cours d'histoire 6e; https://github.com/lefebvrepascal/atelier-360)"}
def get(url, tries=4):
    for k in range(tries):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300).read()
        except Exception as e: print("retry", url[:90], e); time.sleep(4 * (k + 1))
def api(**q):
    q.update(format="json"); r = get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(q)); return json.loads(r) if r else {}
os.makedirs("medias/cand", exist_ok=True)
def thumb(url, path):
    b = get(url)
    if not b: return False
    try: Image.open(io.BytesIO(b)).convert("RGB").save(path, quality=78); return True
    except Exception as e: print("img", e); return False
def commons(qs, pano, n, tag):
    seen, out = set(), []
    for q in qs:
        d = api(action="query", generator="search", gsrsearch=q, gsrnamespace=6, gsrlimit=40, prop="imageinfo", iiprop="url|size|extmetadata|mime", iiurlwidth=640 if pano else 400,
                iiextmetadatafilter="Artist|LicenseShortName|ImageDescription")
        pages = sorted(d.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 99))
        k = 0
        for p in pages:
            t = p["title"]
            if t in seen or "imageinfo" not in p: continue
            ii = p["imageinfo"][0]; w, h = ii.get("width", 0), ii.get("height", 1)
            if not ii.get("mime", "").startswith(("image/jpeg", "image/png", "image/tiff")): continue
            if pano and (w < 4000 or not (1.95 < w / h < 2.05)): continue
            if not pano and min(w, h) < 600: continue
            seen.add(t); m = ii.get("extmetadata", {})
            key = "%s%03d" % (tag, len(out))
            rec = {"k": key, "q": q, "title": t[5:], "w": w, "h": h, "lic": m.get("LicenseShortName", {}).get("value", ""), "artist": m.get("Artist", {}).get("value", "")[:200],
                   "desc": m.get("ImageDescription", {}).get("value", "")[:300]}
            if thumb(ii.get("thumburl", ii["url"]), f"medias/cand/{key}.jpg"): out.append(rec); k += 1
            if k >= n: break
        time.sleep(0.3)
    return out
PANOQ = ["Parthenon equirectangular", "Parthenon panosphere", "Parthenon 360 panorama", "Athens acropolis 2023-05 panorama", "Acropolis Athens equirectangular", "Acropolis Athens panosphere",
 "Nashville Parthenon interior panorama", "Nashville Parthenon equirectangular", "Nashville Parthenon 360", "Athena Parthenos Nashville panorama",
 "Acropolis Museum equirectangular", "Acropolis Museum panorama 360", "Parthenon gallery Acropolis Museum panorama", "British Museum Parthenon gallery panorama", "Duveen Gallery panorama", "British Museum equirectangular",
 "Erechtheion panorama 360", "Propylaia panorama 360", "Greek temple equirectangular", "Segesta temple 360 panorama", "Paestum temple equirectangular", "Temple of Hephaestus panorama 360", "Hephaisteion equirectangular"]
ARTQ = {
 "fri": ["Parthenon frieze horsemen British Museum", "Parthenon frieze west slab horsemen", "Parthenon frieze chariot", "Parthenon frieze cattle sacrifice", "Parthenon frieze hydria bearers",
         "Parthenon frieze peplos scene", "Parthenon frieze east gods seated", "Parthenon frieze maidens ergastines Louvre", "Plaque des Ergastines Louvre", "Parthenon frieze Poseidon Apollo Artemis",
         "Parthenon frieze north musicians", "Parthenon frieze marshals", "Parthenon frieze Acropolis Museum", "Parthenon frieze cast colour", "Parthenon frieze diagram"],
 "tem": ["Parthenon west facade", "Parthenon east facade", "Parthenon from northwest", "Parthenon columns detail", "Parthenon capital doric", "Parthenon metope centaur lapith", "Parthenon metopes in situ",
         "Parthenon east pediment sculptures British Museum", "Parthenon west pediment reconstruction", "Parthenon pediment horse Selene", "Parthenon plan", "Parthenon cross section", "Doric order diagram",
         "Doric order elements labeled", "Greek temple parts diagram", "Parthenon polychromy reconstruction", "Parthenon model reconstruction", "Acropolis model reconstruction", "Parthenon cella reconstruction",
         "Pentelic marble quarry", "Parthenon restoration crane", "Erechtheion caryatids", "Propylaea Athens"],
 "ath": ["Athena Parthenos Nashville", "Nashville Parthenon interior", "Varvakeion Athena", "Athena Parthenos reconstruction Royal Ontario Museum", "Nashville Parthenon exterior", "Phidias", "Pericles bust",
         "Panathenaic amphora", "Panathenaic procession", "Panathenaic stadium", "peplos", "Athena Lemnia"],
}
res = {}
res["pano"] = commons(PANOQ, True, 4, "pano"); print("pano", len(res["pano"]))
for tag, qs in ARTQ.items(): res[tag] = commons(qs, False, 3, tag); print(tag, len(res[tag]))
json.dump(res, open("medias/cand/cand.json", "w"), ensure_ascii=False, indent=1)
