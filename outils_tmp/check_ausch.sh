set +e
mkdir -p medias
{
S=https://atelier360-sacre-coeur.netlify.app; M=https://atelier360-medias.netlify.app
for u in "$S/" "$S/cours/auschwitz-birkenau-comprendre-et-transmettre/" "$S/cours/auschwitz-birkenau-comprendre-et-transmettre/audio/voix.js" "$S/cours/la-seconde-guerre-mondiale-une-guerre-d-aneantisse/" "$S/lib/aframe.min.js" \
 "$M/auschwitz-birkenau-comprendre-et-transmettre/ausch-temoins-360-zj2v.mp4" "$M/auschwitz-birkenau-comprendre-et-transmettre/ausch-memoire-360-edsu.mp4" "$M/la-seconde-guerre-mondiale-une-guerre-d-aneantisse/ww2-archives-360-wvt7.mp4" "$M/asr/"; do
  echo "== $u"; curl -s -o /dev/null -w "%{http_code} %{size_download}\n" "$u"; curl -sI -H "Origin: https://x.org" "$u" | grep -i -E "^(content-length|access-control-allow-origin)" ; done
echo "== cartes"; curl -s "$S/" | grep -o 'class="card"' | wc -l
curl -s "$S/" | grep -o 'href="cours/auschwitz[^"]*"'
} > medias/check.txt 2>&1
{ echo "== scenes"; curl -s "https://atelier360-sacre-coeur.netlify.app/cours/auschwitz-birkenau-comprendre-et-transmettre/" | grep -o 'Le camp des femmes\|Dans une baraque\|Le block 11 et le mur\|Le Monument international et la m' | sort | uniq -c; curl -s https://atelier360-sacre-coeur.netlify.app/ | grep -o '11 scènes · environ [0-9]* min' ; } >> medias/check.txt 2>&1
