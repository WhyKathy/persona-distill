#!/usr/bin/env bash
# OCR a scanned PDF into a page-marked text file using macOS Vision.
# Requires macOS (PDFKit + Vision). No brew/pip packages needed.
#
# Usage:
#   bash scripts/ocr_scan.sh <pdf> <output.md> [start_page] [end_page]
#
# Examples:
#   bash scripts/ocr_scan.sh ~/Books/scan.pdf /tmp/book.txt          # all pages
#   bash scripts/ocr_scan.sh ~/Books/scan.pdf /tmp/toc.txt 5 7       # TOC only
#
# Output format: one "=== PAGE N ===" marker per page, then the recognized text.
# Pages default to 1..N. Text is plain UTF-8; anchor with PDF page number.
set -euo pipefail

if [[ "$(uname -s)" != "Darwin" ]]; then
  echo "ocr_scan.sh requires macOS (PDFKit + Vision framework)." >&2
  exit 1
fi

if [[ $# -lt 2 ]]; then
  echo "Usage: bash scripts/ocr_scan.sh <pdf> <output.md> [start_page] [end_page]" >&2
  exit 1
fi

PDF="$1"
OUT="$2"
START="${3:-1}"
END="${4:-}"

if [[ ! -f "$PDF" ]]; then
  echo "PDF not found: $PDF" >&2
  exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BIN="$SCRIPT_DIR/.ocr_pdf_bin"
SRC="$SCRIPT_DIR/ocr_pdf.swift"

# Recompile when the binary is missing or the source changed.
if [[ ! -x "$BIN" || "$SRC" -nt "$BIN" ]]; then
  echo "[ocr] compiling Vision helper..." >&2
  swiftc -O "$SRC" -o "$BIN"
fi

if [[ -z "$END" ]]; then
  # First line of output is TOTAL_PAGES=N; get it with a cheap 1-page probe.
  TOTAL=$("$BIN" "$PDF" 1 1 | grep -m1 '^TOTAL_PAGES=' | cut -d= -f2)
  END="$TOTAL"
fi

echo "[ocr] pages $START..$END -> $OUT" >&2
"$BIN" "$PDF" "$START" "$END" > "$OUT"
echo "[ocr] done: $(wc -l < "$OUT") lines" >&2
