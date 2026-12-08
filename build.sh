#!/usr/bin/env sh
# Package the skill folder as dist/issa-static-ads.skill (a zip with the folder at the top level).
set -eu
cd "$(dirname "$0")"
mkdir -p dist
rm -f dist/issa-static-ads.skill
zip -rq dist/issa-static-ads.skill issa-static-ads -x '*/__pycache__/*' '*.pyc' '*/.DS_Store'
echo "Wrote dist/issa-static-ads.skill"
