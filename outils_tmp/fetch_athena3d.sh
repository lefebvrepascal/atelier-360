mkdir -p medias/athena3d && cd medias/athena3d
UA="Mozilla/5.0 (X11; Linux x86_64) Atelier360-medias/1.0"
curl -sL --max-time 1200 -A "$UA" -o head_hope.stl "https://api.smk.dk/api/v1/download-3d/9g54xp28t_smk28-kas275-head-from-hope-athena.stl"
curl -sL --max-time 120 -A "$UA" -o head_hope.jpg "https://iip-thumb.smk.dk/iiif/jp2/v979v656v_KAS275_-_Head_of_Hope_Athena.tif.jp2/full/!1024,/0/default.jpg"
ls -la; file *
