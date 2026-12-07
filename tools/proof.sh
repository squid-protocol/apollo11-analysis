#!/usr/bin/env bash
# Plain-text proof copies of the blog posts, in series order, for reading in a terminal or printing.
# Usage: tools/proof.sh [repo root]   -> blog/proof/NN-name.txt (git-ignored)
# Read:  less blog/proof/01-the-fourth-astronaut.txt      Print: lpr blog/proof/01-*.txt
set -euo pipefail
root=$(cd "${1:-$(dirname "$0")/..}" && pwd); out="$root/blog/proof"; mkdir -p "$out"
posts=(
  "00|blog/00-introduction.md"
  "01|blog/06-the-fourth-astronaut.md"
  "01s|blog/06-the-fourth-astronaut-short.md"
  "02|blog/09-computer-inside.md"
  "03|blog/08-many-tenants.md"
  "04|blog/15-every-bit-had-a-price.md"
  "05|blog/16-math-against-the-clock.md"
  "06|blog/04-program-alarm.md"
  "07|blog/12-carry-on.md"
  "08|blog/13-the-only-way-home.md"
  "09|blog/14-never-would-happen.md"
  "10|blog/17-the-bugs-that-flew.md"
  "11|blog/11-two-spacecraft-one-program.md"
  "12|blog/07-frequent-flyers.md"
  "13|blog/10-the-people-in-the-code.md"
  "14|blog/18-would-modern-tooling-have-helped.md"
  "15|blog/19-would-we-build-it-differently.md"
  "16|blog/20-closing-thoughts.md"
)
for e in "${posts[@]}"; do
  n=${e%%|*}; f=$root/${e#*|}; [ -f "$f" ] || { echo "missing: ${e#*|}"; continue; }
  name=$(basename "$f" .md | sed 's/^[0-9]*-//'); dst="$out/$n-$name.txt"
  title=$(sed -n 's/^title: *"\?\(.*\)"\?$/\1/p' "$f" | head -1 | sed 's/"$//')
  sub=$(sed -n 's/^subtitle: *"\?\(.*\)"\?$/\1/p' "$f" | head -1 | sed 's/"$//')
  { echo "POST $n: ${title:-$name}"; [ -n "$sub" ] && echo "$sub" | fold -s -w 80; echo "(source: ${e#*|})"; printf '%.0s=' {1..80}; echo; echo
    # <sup>308</sup> -> ^308, so a power does not run into its base in plain text (10308)
    sed 's/<sup>\([^<]*\)<\/sup>/\\^\1/g' "$f" | pandoc -f markdown -t plain --columns=80 --wrap=auto 2>/dev/null; } > "$dst"
  printf '%s  %5s words\n' "$dst" "$(wc -w < "$dst")"
done
# Methods pages ("How we measured"), one file: blog/proof/methods.txt
m="$out/methods.txt"; : > "$m"
for f in "$root"/blog/methods/index.md "$root"/blog/methods/[0-9]*.md; do
  [ -f "$f" ] || continue
  title=$(sed -n 's/^title: *"\?\(.*\)"\?$/\1/p' "$f" | head -1 | sed 's/"$//')
  { echo "${title:-$(basename "$f" .md)}"; echo "(source: ${f#"$root"/})"; printf '%.0s=' {1..80}; echo; echo
    pandoc "$f" -f markdown -t plain --columns=80 --wrap=auto 2>/dev/null; echo; echo; } >> "$m"
done
printf '%s  %5s words\n' "$m" "$(wc -w < "$m")"
