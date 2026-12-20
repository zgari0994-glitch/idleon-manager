#!/usr/bin/env bash
# Queue 100 (T256, A: Zack T254 "A"): results/ and snapshots/ live on the `data` branch, not main.
# This puts that branch at .data/ and links results -> .data/results, snapshots -> .data/snapshots, so every reader
# keeps its old paths. CI checks the branch out to .data first (actions/checkout path: .data); a Claude session just runs this.
# Safe to rerun: refreshes .data to the newest data branch (it gets squashed weekly, so always reset, never merge).
set -euo pipefail
cd "$(dirname "$0")/.."
if [ ! -d .data/.git ] && [ ! -f .data/.git ]; then
  git clone -q --depth 1 -b data "$(git remote get-url origin)" .data
else
  git -C .data fetch -q --depth 1 origin data && git -C .data reset -q --hard FETCH_HEAD
fi
for d in results snapshots; do
  if [ -e "$d" ] && [ ! -L "$d" ]; then echo "::error::$d is a real folder (old main layout): move it away, data lives on the data branch"; exit 1; fi
  ln -sfn ".data/$d" "$d"
done
echo "data branch mounted: save $(cat snapshots/LATEST), $(git -C .data log -1 --format='%h %cI')"
