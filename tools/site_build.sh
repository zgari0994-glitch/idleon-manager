#!/usr/bin/env bash
# Shared Cloudflare Pages deploy for idleon-brother.pages.dev (step C, 2026-11-29).
# Both Actions call this, so a deploy from one never wipes the other's pages:
#   index.html = brother's dashboard, upload.html / zack.html = upload pages, cards.html = Zack's checklist cards, cards-new.html = new Layer 2 cards (queue 61), cards96.html + systems/ = queue 96 cards and system pages.
# Needs env CLOUDFLARE_API_TOKEN, CLOUDFLARE_ACCOUNT_ID, UPLOAD_PASSCODE, UPLOAD_GH_TOKEN.
set -euo pipefail
cd "$(dirname "$0")/.."
OUT=$(mktemp -d)
cp accounts/brother/dashboard/index.html accounts/brother/site/upload.html accounts/brother/site/zack.html \
   accounts/brother/site/manifest.webmanifest accounts/brother/site/manifest-new.webmanifest accounts/brother/site/icon-*.png accounts/brother/site/status-banner.js "$OUT/"
# T229 swap (A: Zack "Swap"): new cards are cards.html; cards-new.html stays as a copy so old shortcuts work; old checklist kept as cards-old.html.
[ -f plans/checklist.html ] && cp plans/checklist.html "$OUT/cards-old.html" || echo "::warning::no plans/checklist.html yet"
if [ -f plans/cards_new.html ]; then
  cp plans/cards_new.html "$OUT/cards.html"; cp plans/cards_new.html "$OUT/cards-new.html"
else
  echo "::warning::new cards failed this pull; cards.html falls back to the old checklist"
  [ -f plans/checklist.html ] && sed '0,/<body[^>]*>/s//&<div style="background:#600;color:#fff;padding:10px;font:15px sans-serif"><b>New cards failed this pull.<\/b> Showing the old cards.<\/div>/' plans/checklist.html > "$OUT/cards.html"
fi
# queue 96 step 2 (e), T241: new 5-layer cards beside cards.html (old cards stay per PLAN 5.4) + one page per system
if [ -f plans/cards96.html ] && [ -d plans/systems ]; then cp plans/cards96.html "$OUT/cards96.html"; [ -f plans/readynow.html ] && cp plans/readynow.html "$OUT/readynow.html"; cp -r plans/systems "$OUT/systems"; else echo "::warning::no queue 96 cards this pull (plans/cards96.html or plans/systems missing)"; fi
# queue 91 (T228): red failure banner on Zack's pages (reads status from the public repo, so it works even if a pull failed)
for f in cards.html cards-new.html cards-old.html cards96.html zack.html; do [ -f "$OUT/$f" ] && sed -i '0,/<body[^>]*>/s//&<script src="status-banner.js"><\/script>/' "$OUT/$f" || true; done
cd accounts/brother/site   # wrangler picks up ./functions (the upload endpoints) from here
npx -y wrangler@4 pages project create idleon-brother --production-branch main 2>/dev/null || true
echo "$UPLOAD_PASSCODE" | npx -y wrangler@4 pages secret put UPLOAD_PASSCODE --project-name idleon-brother >/dev/null
echo "$UPLOAD_GH_TOKEN" | npx -y wrangler@4 pages secret put UPLOAD_GH_TOKEN --project-name idleon-brother >/dev/null
npx -y wrangler@4 pages deploy "$OUT" --project-name idleon-brother --branch main --commit-dirty=true
