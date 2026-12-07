set -x
mkdir -p medias/athena3d && cd medias/athena3d
UA="Mozilla/5.0 (X11; Linux x86_64) Atelier360-medias/1.0"
curl -sL -A "$UA" -D h1.txt -o athena_lindos.glb "https://cumulus.natmus.dk/CIP/asset/download/AS/51284"
curl -sL -A "$UA" -o athena_lindos.jpg "https://samlinger.natmus.dk/as/asset/51284.jpg?maxsize=1200"
curl -sL -A "$UA" -o athena_lindos.svx.json "https://samlinger.natmus.dk/as/asset/51284.svx.json"
curl -sL -A "$UA" -o projet.html "https://samlinger.natmus.dk/assetbrowse?category=AS+%7e+Tema+%7e+Projekter+%7e+I+gudindens+bolig+(2021)"
cat h1.txt; ls -la; file *
