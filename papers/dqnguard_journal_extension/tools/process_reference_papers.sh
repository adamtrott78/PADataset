#!/usr/bin/env bash
set -euo pipefail

ROOT="$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
REF_ROOT="$ROOT/papers/dqnguard_journal_extension/reference_notes"
STAGING="$REF_ROOT/staging"
LIBRARY="$REF_ROOT/papers"
EXPORT_ROOT="${REFERENCE_EXPORT_ROOT:-$REF_ROOT/reference_paper_exports}"
DPI="${DPI:-220}"
CONTACT_COLS="${CONTACT_COLS:-3}"
THUMB_WIDTH="${THUMB_WIDTH:-900}"
MOVE_INPUTS=0
SINGLE_SLUG=""

usage() {
  cat <<'EOF'
Usage:
  bash papers/dqnguard_journal_extension/tools/process_reference_papers.sh [options]

Options:
  --staging PATH       Folder containing PDFs to process.
  --slug SLUG          Force slug for a single staged PDF.
  --move               Move PDFs out of staging instead of copying.
  --dpi N              Render DPI. Default: 220.
  --help               Show help.

Set MATHPIX_CMD to generate real MMD, e.g.
  MATHPIX_CMD='mpx convert "{pdf}" "{out}"'
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --staging) STAGING="$2"; shift 2 ;;
    --slug) SINGLE_SLUG="$2"; shift 2 ;;
    --move) MOVE_INPUTS=1; shift ;;
    --dpi) DPI="$2"; shift 2 ;;
    --help|-h) usage; exit 0 ;;
    *) echo "Unknown argument: $1" >&2; usage; exit 2 ;;
  esac
done

for cmd in pdftoppm pdfinfo tar python3; do
  command -v "$cmd" >/dev/null 2>&1 || { echo "Missing required command: $cmd" >&2; exit 1; }
done
python3 - <<'PY'
import PIL
PY

mkdir -p "$STAGING" "$LIBRARY" "$EXPORT_ROOT"
mapfile -t PDFS < <(find "$STAGING" -maxdepth 1 -type f -iname '*.pdf' | sort)
[[ "${#PDFS[@]}" -gt 0 ]] || { echo "No PDFs found in $STAGING"; exit 0; }
[[ -z "$SINGLE_SLUG" || "${#PDFS[@]}" -eq 1 ]] || { echo "--slug requires exactly one staged PDF" >&2; exit 2; }

slugify() {
  local name="$1"
  name="${name%.*}"
  name="$(echo "$name" | tr '[:upper:]' '[:lower:]' | sed -E 's/[^a-z0-9]+/_/g; s/^_+//; s/_+$//; s/_+/_/g')"
  [[ -n "$name" ]] || name="paper"
  echo "$name"
}
choose_slug() {
  local base="$1" candidate="$1" n=2
  while [[ -e "$LIBRARY/$candidate" ]]; do candidate="${base}${n}"; n=$((n+1)); done
  echo "$candidate"
}
run_mathpix() {
  local pdf="$1" out="$2"
  if [[ -n "${MATHPIX_CMD:-}" ]]; then
    local cmd="${MATHPIX_CMD//\{pdf\}/$pdf}"
    cmd="${cmd//\{out\}/$out}"
    timeout "${MATHPIX_CMD_TIMEOUT:-300}" bash -lc "$cmd" || {
      [[ -s "$out" ]] || return 1
    }
    [[ -s "$out" ]] || return 1
  else
    cat >"$out" <<EOF
# Mathpix conversion pending
Source PDF: $(basename "$pdf")
EOF
  fi
}

for src in "${PDFS[@]}"; do
  base="$(slugify "${SINGLE_SLUG:-$(basename "$src")}")"
  slug="$(choose_slug "$base")"
  dir="$LIBRARY/$slug"
  pages="$dir/images/pages"
  mkdir -p "$pages"

  pdf="$dir/$slug.pdf"
  mmd="$dir/$slug.mmd"
  if [[ "$MOVE_INPUTS" -eq 1 ]]; then mv "$src" "$pdf"; else cp "$src" "$pdf"; fi

  page_count="$(pdfinfo "$pdf" | awk -F: '/^Pages:/ {gsub(/ /,"",$2); print $2}')"
  pdftoppm -png -r "$DPI" "$pdf" "$pages/raw"
  i=1
  for f in "$pages"/raw-*.png; do
    mv "$f" "$pages/${slug}-$(printf '%03d' "$i").png"; i=$((i+1))
  done

  python3 "$ROOT/papers/milcom2026/tools/make_pdf_contact_sheet.py"     --page-dir "$pages"     --out "$dir/images/contact_sheet.png"     --title "$slug" --cols "$CONTACT_COLS" --thumb-width "$THUMB_WIDTH"

  run_mathpix "$pdf" "$mmd" || true

  python3 - "$dir/manifest.json" "$slug" "$pdf" "$mmd" "$pages" "$DPI" "$page_count" <<'PY'
import hashlib, json, sys
from pathlib import Path
manifest, slug, pdf, mmd, pages, dpi, page_count = sys.argv[1:]
pdfp=Path(pdf)
pagefiles=sorted(str(p) for p in Path(pages).glob("*.png"))
data={
  "slug":slug,
  "pdf":pdf,
  "pdf_sha256":hashlib.sha256(pdfp.read_bytes()).hexdigest(),
  "markdown":mmd,
  "page_dir":pages,
  "render_dpi":int(dpi),
  "pdfinfo_pages":int(page_count),
  "rendered_pages":len(pagefiles),
  "pages":pagefiles,
}
Path(manifest).write_text(json.dumps(data,indent=2)+"\n")
PY

  tar -czf "$EXPORT_ROOT/${slug}_analysis_bundle.tar.gz" -C "$dir" .
  echo "PROCESSED_REFERENCE=$slug"
done
