import json, os, time, urllib.parse, urllib.request, io, subprocess
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
UA = {"User-Agent": "Atelier360-medias/1.0 (cours d'histoire; https://github.com/lefebvrepascal/atelier-360)"}
def get(url):
    for k in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=900).read()
        except Exception as e: print("retry", url[:80], e); time.sleep(8 * (k + 1))
def api(**kw):
    kw.update(action="query", format="json"); return json.loads(get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(kw)))
def info(title):
    p = list(api(titles="File:" + title, prop="imageinfo", iiprop="url|size|extmetadata", iiextmetadatafilter="Artist|LicenseShortName")["query"]["pages"].values())[0]
    return p["imageinfo"][0] if "imageinfo" in p else None
PANOS = {"p_gate_wagon": "Auschwitz II-Birkenau main entrance and train wagon.JPG", "p_gate": "Main entrance to the Auschwitz II-Birkenau.JPG",
 "p_tower": "Panorama Birkenau.jpeg", "p_tracks": "Auschwitz II (Birkenau) rail tracks.JPG", "p_amf": "Arbeit macht frei, Stammlager des KZ Auschwitz.JPG"}
ARTS = json.load(open("outils_tmp/ausch_arts.json"))
AUDIO = {"s_kaddish": "Gershon Sirota. Jisgadal wějiskadasch. 1903.ogg", "s_male": "Joseph Rosenblatt. EIL MOLEI RACHMIM. Face A.ogg",
 "s_brahms": "Brahms, Symphony No. 3 in F Major, Op. 90 - III. Poco allegretto.ogg"}
VIDS = {"v_construction": "So wurde das KZ Auschwitz gebaut (CC BY 4.0).webm", "v_selektion": "Selektion in Auschwitz.webm", "v_posten": "Die Postenkette in Auschwitz-Birkenau.webm",
 "v_tower": "Birkenau from the Guard Tower.webm", "v_deport42": "Deportation of Jews video (1942).webm", "v_gas": "Die Gaskammern in Auschwitz-Birkenau.webm"}
r = api(generator="search", gsrsearch="Ducastel filetype:video", gsrnamespace=6, gsrlimit=30, prop="info")
for i, pg in enumerate(sorted(r.get("query", {}).get("pages", {}).values(), key=lambda x: x["title"])): VIDS[f"v_ducastel{i:02d}"] = pg["title"][5:]
print(VIDS)
for d in ("arts", "panos", "audio", "videos", "sheets", "txt"): os.makedirs("medias/" + d, exist_ok=True)
credits = {}
def cred(k, t, ii):
    m = ii.get("extmetadata", {}); credits[k] = {"file": t, "artist": m.get("Artist", {}).get("value", ""), "license": m.get("LicenseShortName", {}).get("value", "")}
for k, t in PANOS.items():
    ii = info(t)
    if not ii: print("ABSENT", k); continue
    im = Image.open(io.BytesIO(get(ii["url"]))).convert("RGB"); s = min(1, 8192 / im.width)
    im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS).save(f"medias/panos/{k}.jpg", quality=92); cred(k, t, ii); print(k, im.size)
for k, t in ARTS.items():
    ii = info(t)
    if not ii: print("ABSENT", t); continue
    im = Image.open(io.BytesIO(get(ii["url"])))
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA"); bg = Image.new("RGB", im.size, (255, 255, 255)); bg.paste(im, mask=im.split()[-1]); im = bg
    im = im.convert("RGB"); s = min(1, 2400 / max(im.size))
    im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS).save(f"medias/arts/{k}.jpg", quality=92); cred(k, t, ii); print(k)
for k, t in AUDIO.items():
    ii = info(t)
    if not ii: print("ABSENT", k); continue
    ext = t.rsplit(".", 1)[1]; open(f"/tmp/{k}.{ext}", "wb").write(get(ii["url"]))
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"/tmp/{k}.{ext}", "-ac", "1", "-b:a", "128k", f"medias/audio/{k}.mp3"]); cred(k, t, ii); print(k)
from faster_whisper import WhisperModel
wm = WhisperModel("small", device="cpu", compute_type="int8")
for k, t in VIDS.items():
    ii = info(t)
    if not ii: print("ABSENT", k); continue
    ext = t.rsplit(".", 1)[1]; b = get(ii["url"])
    if not b: continue
    open(f"/tmp/{k}.{ext}", "wb").write(b)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"/tmp/{k}.{ext}", "-vf", "scale=-2:'min(720,ih)'", "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", f"medias/videos/{k}.mp4"])
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"medias/videos/{k}.mp4", "-vf", "fps=1/4,scale=320:-2,tile=6x8", "-frames:v", "3", f"medias/sheets/{k}_%d.jpg"])
    cred(k, t, ii); print(k, os.path.getsize(f"medias/videos/{k}.mp4"))
    try:
        segs, inf = wm.transcribe(f"medias/videos/{k}.mp4", vad_filter=True)
        with open(f"medias/txt/{k}.txt", "w") as f:
            f.write(f"lang {inf.language}\n")
            for s in segs: f.write(f"[{s.start:7.1f} {s.end:7.1f}] {s.text.strip()}\n")
    except Exception as e: print("whisper", k, e)
json.dump(credits, open("medias/credits.json", "w"), ensure_ascii=False, indent=1)
