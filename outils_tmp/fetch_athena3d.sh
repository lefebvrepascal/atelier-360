set -x
mkdir -p medias/athena3d && cd medias/athena3d
UA="Atelier360-medias/1.0 (cours d'histoire; https://github.com/lefebvrepascal/atelier-360)"
curl -sL -A "$UA" "https://samlinger.natmus.dk/as/asset/51284" -o page.html; wc -c page.html
grep -oE '(https?:)?//[^"'"'"' ]+(\.glb|download)[^"'"'"' ]*' page.html | sort -u | head -40 > liens.txt; cat liens.txt
grep -oE '"[^"]*(api|asset|download|glb)[^"]*"' page.html | sort -u | head -60 > liens2.txt; cat liens2.txt
for u in "https://samlinger.natmus.dk/as/asset/51284/download" "https://api.natmus.dk/search/public/raw?query=id:51284" "https://samlinger.natmus.dk/api/asset/51284" "https://samlinger.natmus.dk/as/asset/51284/download/original" "https://cumulus.natmus.dk/CIP/asset/download/Samlinger/51284/original" ; do
  echo "== $u"; curl -sL -A "$UA" -D - -o /tmp/t.bin "$u" | grep -iE "^HTTP|content-type|content-disposition|content-length"; file /tmp/t.bin; head -c 300 /tmp/t.bin | strings | head -5
  if file /tmp/t.bin | grep -qiE "data|glTF|zip"; then cp /tmp/t.bin "cand_$(echo $u | md5sum | cut -c1-6).bin"; fi
done
ls -la
