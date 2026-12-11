import json, os, time, urllib.parse, urllib.request
UA = {"User-Agent": "Atelier360-medias/1.0 (cours d'histoire; https://github.com/lefebvrepascal/atelier-360)"}
def get(url):
    for k in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300).read()
        except Exception as e: print("retry", url[:80], e); time.sleep(5 * (k + 1))
Q = {"pano": ["Auschwitz equirectangular", "Birkenau equirectangular", "Auschwitz 360 panorama", "Birkenau 360 panorama", "Auschwitz Kugelpanorama", "Birkenau Kugelpanorama",
  "Auschwitz spherical panorama", "Oświęcim equirectangular", "Auschwitz panorama", "Birkenau panorama", "KL Auschwitz 360"],
 "img": ["Auschwitz Album", "Birkenau ramp selection 1944", "Birkenau gate", "Arbeit macht frei Auschwitz", "Birkenau barracks interior", "Birkenau wooden barracks",
  "Auschwitz liberation 1945 children", "Auschwitz Birkenau map", "Auschwitz deportation map", "Birkenau International Monument", "Birkenau crematorium ruins",
  "Auschwitz Block 11", "Auschwitz Death Wall", "Auschwitz exhibition shoes", "Auschwitz exhibition suitcases", "Simone Veil", "Primo Levi", "Birkenau railway wagon memorial",
  "Auschwitz watchtower fence", "Auschwitz Birkenau aerial photograph 1944", "Birkenau Sauna", "Auschwitz prisoner uniform", "Auschwitz Memorial visitors", "Ginette Kolinka", "Birkenau women barracks"],
 "audio": ["Auschwitz filetype:audio", "Kaddish filetype:audio", "El male rachamim filetype:audio", "Holocaust survivor testimony filetype:audio", "Holocaust filetype:audio"],
 "video": ["Auschwitz filetype:video", "Birkenau filetype:video", "Holocaust memorial filetype:video", "Auschwitz liberation filetype:video"]}
os.makedirs("medias/thumbs", exist_ok=True); out = {}
for kind, qs in Q.items():
    for q in qs:
        p = urllib.parse.urlencode({"action": "query", "format": "json", "generator": "search", "gsrsearch": q, "gsrnamespace": 6, "gsrlimit": 40,
             "prop": "imageinfo", "iiprop": "url|size|mime|extmetadata", "iiurlwidth": 480, "iiextmetadatafilter": "Artist|LicenseShortName|ImageDescription|DateTimeOriginal"})
        r = get("https://commons.wikimedia.org/w/api.php?" + p)
        if not r: continue
        pages = json.loads(r).get("query", {}).get("pages", {})
        res = []
        for pg in sorted(pages.values(), key=lambda x: x.get("index", 0)):
            ii = (pg.get("imageinfo") or [None])[0]
            if not ii: continue
            m = ii.get("extmetadata", {})
            d = {"title": pg["title"][5:], "w": ii.get("width"), "h": ii.get("height"), "mime": ii.get("mime"), "size": ii.get("size"), "dur": ii.get("duration"),
                 "lic": m.get("LicenseShortName", {}).get("value", ""), "artist": m.get("Artist", {}).get("value", "")[:200], "date": m.get("DateTimeOriginal", {}).get("value", "")[:40],
                 "desc": m.get("ImageDescription", {}).get("value", "")[:300]}
            if kind == "pano" and not (d["w"] and d["h"] and d["w"] / d["h"] > 1.9): continue
            if kind in ("pano", "img") and ii.get("thumburl") and d["mime"] and d["mime"].startswith("image"):
                fn = f"medias/thumbs/{abs(hash(d['title'])) % 10**9}.jpg"; b = get(ii["thumburl"])
                if b: open(fn, "wb").write(b); d["thumb"] = fn
            res.append(d)
        out[f"{kind}|{q}"] = res; print(kind, q, len(res))
json.dump(out, open("medias/search.json", "w"), ensure_ascii=False, indent=1)
