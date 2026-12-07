mkdir -p medias/athena3d && cd medias/athena3d
UA="Mozilla/5.0 (X11; Linux x86_64) Atelier360-medias/1.0"
for q in nike victory winged arm hand; do curl -sL --max-time 120 -A "$UA" "https://api.smk.dk/api/v1/art/search/?keys=$q&filters=%5Bhas_3d_file%3Atrue%5D&offset=0&rows=60&lang=en" -o "smk_$q.json"; done
python3 - <<'P'
import json,glob
for f in sorted(glob.glob("smk_*.json")):
    d=json.load(open(f)); print("==",f,d.get("found"))
    for it in d.get("items",[]):
        t=(it.get("titles") or [{}])[0].get("title"); s3=it.get("files_3D") or []
        print(it.get("object_number"),"|",t,"|",[(x.get("url"),x.get("file_size")) for x in s3 if isinstance(x,dict)][:2])
P
