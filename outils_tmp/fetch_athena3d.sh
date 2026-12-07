set -x
mkdir -p medias/athena3d && cd medias/athena3d
UA="Mozilla/5.0 (X11; Linux x86_64) Atelier360-medias/1.0"
for k in 1 2 3; do curl -sL --max-time 600 -A "$UA" -D h1.txt -o athena_lindos.glb "https://samlinger.natmus.dk/as/asset/51284.glb" && [ -s athena_lindos.glb ] && break; sleep 10; done
curl -sL --max-time 120 -A "$UA" -o athena_lindos.jpg "https://samlinger.natmus.dk/as/asset/51284.jpg?maxsize=1200"
cat h1.txt; ls -la; file *
