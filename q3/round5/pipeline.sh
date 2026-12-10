#!/bin/bash
# Round 5 (2026-12-09): author with 2 workers and screen with 2 (4 concurrent, CLAUDE.md cap) in the background of this loop; every 15 min
# check new items, rebuild the bank of passing items and screen the unscreened ones
# (screen_cli caches per item/try). Ends after the pass that follows authoring completion.
cd "$(dirname "$0")/../.."
PY=.venv/Scripts/python.exe
export PYTHONIOENCODING=utf-8
timeout 14400 $PY q3/round2/author.py --round round5 author 2 > q3/round5/author.log 2>&1 &
APID=$!
for i in $(seq 1 40); do
  done_flag=0; kill -0 $APID 2>/dev/null || done_flag=1
  timeout 3000 $PY q3/round2/author.py --round round5 check > q3/round5/check.log 2>&1
  timeout 300 $PY q3/round2/author.py --round round5 bank >> q3/round5/check.log 2>&1
  timeout 5400 $PY q3/round2/screen_cli.py --round round5 screen 2 >> q3/round5/screen.log 2>&1
  echo "pass $i $(date +%H:%M) $(tail -1 q3/round5/check.log)" >> q3/round5/pipeline.log
  if [ $done_flag = 1 ]; then break; fi
  timeout 900 tail -f /dev/null
done
$PY q3/round2/screen_cli.py --round round5 report > q3/round5/screen_report.log 2>&1
echo "pipeline finished $(date +%H:%M)" >> q3/round5/pipeline.log
