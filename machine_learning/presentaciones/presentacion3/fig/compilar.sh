#!/usr/bin/env bash
# Compila cada diagrama_*.tex a ../img/diagrama_*.svg.
set -e
cd "$(dirname "$0")"
for f in diagrama_*.tex; do
  b="${f%.tex}"
  pdflatex -interaction=nonstopmode -halt-on-error "$f" > /dev/null || { echo "fallo $f"; tail -30 "$b.log"; exit 1; }
  pdftocairo -svg "$b.pdf" "../img/$b.svg"
  echo "$b -> img/$b.svg"
done
rm -f *.aux *.log
