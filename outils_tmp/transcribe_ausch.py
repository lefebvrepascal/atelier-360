import json, os, time, urllib.parse, urllib.request, subprocess
UA = {"User-Agent": "Atelier360-medias/1.0 (cours d'histoire; https://github.com/lefebvrepascal/atelier-360)"}
def get(url):
    for k in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=900).read()
        except Exception as e: print("retry", e); time.sleep(8 * (k + 1))
def url(title):
    q = urllib.parse.urlencode({"action": "query", "format": "json", "titles": "File:" + title, "prop": "imageinfo", "iiprop": "url"})
    return list(json.loads(get("https://commons.wikimedia.org/w/api.php?" + q))["query"]["pages"].values())[0]["imageinfo"][0]["url"]
V = {"v_ducastel00": ("06 Everyday life at Auschwitz-Birkenau (Lucien Ducastel).webm", "fr", "medium"),
     "v_construction": ("So wurde das KZ Auschwitz gebaut (CC BY 4.0).webm", "de", "small"), "v_selektion": ("Selektion in Auschwitz.webm", "de", "small"),
     "v_posten": ("Die Postenkette in Auschwitz-Birkenau.webm", "de", "small"), "v_tower": ("Birkenau from the Guard Tower.webm", None, "small"),
     "v_gas": ("Die Gaskammern in Auschwitz-Birkenau.webm", "de", "small")}
os.makedirs("medias/txt", exist_ok=True)
from faster_whisper import WhisperModel
M = {}
for k, (t, lang, size) in V.items():
    open(f"/tmp/{k}.webm", "wb").write(get(url(t)))
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"/tmp/{k}.webm", "-vn", "-ac", "1", "-ar", "16000", f"/tmp/{k}.wav"], check=True)
    if size not in M: M[size] = WhisperModel(size, device="cpu", compute_type="int8")
    import wave, numpy as np
    with wave.open(f"/tmp/{k}.wav") as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    segs, inf = M[size].transcribe(a, language=lang, vad_filter=False, beam_size=5)
    with open(f"medias/txt/{k}.txt", "w") as f:
        f.write(f"lang {inf.language}\n")
        for s in segs: f.write(f"[{s.start:7.1f} {s.end:7.1f}] {s.text.strip()}\n")
    print(k, "ok")
