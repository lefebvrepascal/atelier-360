mkdir -p medias/athena3d && cd medias/athena3d
UA="Mozilla/5.0 (X11; Linux x86_64) Atelier360-medias/1.0"
curl -sL --max-time 120 -A "$UA" "https://api.smk.dk/api/v1/art/search/?keys=athena&offset=0&rows=60&lang=en" -o smk_athena.json
curl -sL --max-time 120 -A "$UA" "https://api.smk.dk/api/v1/art/search/?keys=athena%20hope&offset=0&rows=20&lang=en" -o smk_hope.json
python3 - <<'P'
import json,re
for f in ["smk_athena.json","smk_hope.json"]:
    d=json.load(open(f)); print(f, d.get("found"))
    for it in d.get("items",[]):
        t=(it.get("titles") or [{}])[0].get("title"); s3=it.get("files_3d") or []
        print(it.get("object_number"), "|", t, "|", [x.get("url") if isinstance(x,dict) else x for x in s3][:4], "|", it.get("rights"))
P
URL=$(python3 - <<'P'
import json
for f in ["smk_hope.json","smk_athena.json"]:
    for it in json.load(open(f)).get("items",[]):
        t=((it.get("titles") or [{}])[0].get("title") or "").lower()
        if "hope" in t and "head" in t or "farnese" in t:
            for x in it.get("files_3d") or []:
                u=x.get("url") if isinstance(x,dict) else x
                if u: print(u); raise SystemExit
P
)
echo "URL=$URL"
[ -n "$URL" ] && curl -sL --max-time 900 -A "$UA" -o head_hope.bin "$URL"; ls -la; file *
