#!/bin/zsh
# Export the Word CV on the Desktop to files/Brandon_Cohen_CV.pdf (uses Microsoft Word), then re-render the site.
# Works on a temporary copy, so the original is safe even if it's open in Word.
set -e
DOCX="$HOME/Desktop/Brandon Cohen CV 2026.docx"
SITE="$(cd "$(dirname "$0")" && pwd)"
TMP="$SITE/.cv-tmp"
mkdir -p "$TMP"
cp "$DOCX" "$TMP/site_cv_copy.docx"
osascript <<APPLESCRIPT
tell application "Microsoft Word"
  open (POSIX file "$TMP/site_cv_copy.docx")
  set d to active document
  if name of d does not start with "site_cv_copy" then error "Word did not open the CV copy"
  save as d file name "$TMP/site_cv_copy.pdf" file format format PDF
  close d saving no
end tell
APPLESCRIPT
cp "$TMP/site_cv_copy.pdf" "$SITE/files/Brandon_Cohen_CV.pdf"
rm -f "$TMP/site_cv_copy.docx" "$TMP/site_cv_copy.pdf"
rmdir "$TMP" 2>/dev/null || true
cd "$SITE" && /usr/local/bin/quarto render
echo "CV updated from: $DOCX"
