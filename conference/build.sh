#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../paper"
mkdir -p ../build
# Search installed packages before falling back to the supplied compatibility files.
export TEXINPUTS=".:$PWD/../build/tex::${PWD}/../styles//"
mkdir -p ../build/tex
cp ../styles/svproc.cls ../build/tex/
export BSTINPUTS="$PWD/../styles/bibtex:"
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=../build -jobname=conference_paper main.tex
pdf=../build/conference_paper.pdf
pages=$(pdfinfo "$pdf" | awk '/^Pages:/{print $2}')
echo "Manuscript length: $pages pages"
((pages >= 8 && pages <= 12))
for ((i=1; i<=pages; i++)); do
  page_text=$(pdftotext -f "$i" -l "$i" "$pdf" -)
  if [[ ! "$page_text" =~ [[:alnum:]] ]]; then
    echo "Page $i has no extractable text. Check for a blank page." >&2
    exit 1
  fi
done
if grep -Eq 'undefined references|Citation .* undefined|Overfull .hbox' ../build/conference_paper.log; then
  echo 'Resolve cross-references or horizontal overflow before submission.' >&2
  exit 1
fi
