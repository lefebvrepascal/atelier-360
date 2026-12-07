mkdir -p medias/athena3d && cd medias/athena3d
UA="Mozilla/5.0 (X11; Linux x86_64) Atelier360-medias/1.0"
for q in athena athene "athena+hoved" "kvindehoved" "hoved+marmor" "Lindos+hoved" "gudinde"; do
  curl -sL --max-time 60 -A "$UA" "https://samlinger.natmus.dk/search?query=$q&type=3d" -o "s_$q.html"
  curl -sL --max-time 60 -A "$UA" "https://samlinger.natmus.dk/search?query=$q" -o "t_$q.html"
done
for f in *.html; do echo "== $f"; grep -oE '/as/asset/[0-9]+' "$f" | sort -u | head -40 | tr '\n' ' '; echo; done
for id in $(cat *.html | grep -oE '/as/asset/[0-9]+' | grep -oE '[0-9]+' | sort -u | head -80); do
  curl -sL --max-time 30 -A "$UA" "https://samlinger.natmus.dk/as/asset/$id" -o p.html
  t=$(grep -oE '<title>[^<]*' p.html | head -1); g=$(grep -oE '[0-9A-Za-z_-]+\.glb' p.html | head -1); echo "$id | $t | $g"
done > liste.txt; cat liste.txt
