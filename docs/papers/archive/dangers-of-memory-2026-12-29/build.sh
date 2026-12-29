#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
pandoc The_Dangers_of_Memory.md --standalone --pdf-engine=xelatex -V documentclass=article -V papersize=a4 -V fontsize=11pt -V geometry:margin=24mm -V mainfont='DejaVu Serif' -V sansfont='DejaVu Sans' -V monofont='DejaVu Sans Mono' -V colorlinks=true --include-in-header=pdf-header.tex -o The_Dangers_of_Memory.pdf
pandoc The_Dangers_of_Memory.md --standalone -t plain --wrap=auto -o The_Dangers_of_Memory.txt
