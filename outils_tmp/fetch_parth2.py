import json, os, time, urllib.parse, urllib.request, io
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
UA = {"User-Agent": "Atelier360-medias/1.0 (cours d'histoire 6e; https://github.com/lefebvrepascal/atelier-360)"}
def get(url, tries=5):
    for k in range(tries):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=600).read()
        except Exception as e: print("retry", url[:90], e); time.sleep(5 * (k + 1))
def info(title):
    q = urllib.parse.urlencode({"action": "query", "format": "json", "titles": "File:" + title, "prop": "imageinfo", "iiprop": "url|size|extmetadata", "iiextmetadatafilter": "Artist|LicenseShortName|Credit"})
    p = list(json.loads(get("https://commons.wikimedia.org/w/api.php?" + q))["query"]["pages"].values())[0]
    return p["imageinfo"][0] if "imageinfo" in p else None
P = json.load(open("outils_tmp/parth_pick.json"))
for d in ("arts", "panos"): os.makedirs("medias/" + d, exist_ok=True)
cr = {}
for kind, mx in (("panos", 8192), ("arts", 2400)):
    for k, t in P[kind].items():
        ii = info(t)
        if not ii: print("ABSENT", t); continue
        b = get(ii["url"])
        if not b: print("ECHEC", t); continue
        im = Image.open(io.BytesIO(b))
        if im.mode in ("RGBA", "LA", "P"):
            im = im.convert("RGBA"); bg = Image.new("RGB", im.size, (255, 255, 255)); bg.paste(im, mask=im.split()[-1]); im = bg
        im = im.convert("RGB")
        if kind == "panos": w = min(8192, im.width // 2 * 2); im = im.resize((w, w // 2), Image.LANCZOS)
        else:
            s = min(1, mx / max(im.size)); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        im.save(f"medias/{kind}/{k}.jpg", quality=90)
        m = ii.get("extmetadata", {}); cr[k] = {"file": t, "artist": m.get("Artist", {}).get("value", ""), "license": m.get("LicenseShortName", {}).get("value", "")}
        print(k, im.size, cr[k]["license"]); time.sleep(0.5)
json.dump(cr, open("medias/credits.json", "w"), ensure_ascii=False, indent=1)
