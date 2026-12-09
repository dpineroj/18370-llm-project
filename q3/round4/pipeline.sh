#!/bin/bash
# Round 4 rolling pipeline: while authoring runs, every 20 min check new items, rebuild the
# bank of passing items and screen the unscreened ones (screen_cli caches per item/try).
cd "$(dirname "$0")/../.."
PY=.venv/Scripts/python.exe
export PYTHONIOENCODING=utf-8
for i in $(seq 1 60); do
  done_flag=0; grep -q "^r095 " q3/round4/author.log && done_flag=1
  timeout 3000 $PY q3/round2/author.py --round round4 check > q3/round4/check.log 2>&1
  timeout 300 $PY q3/round2/author.py --round round4 bank >> q3/round4/check.log 2>&1
  timeout 5400 $PY q3/round2/screen_cli.py --round round4 screen 2 >> q3/round4/screen.log 2>&1
  echo "pass $i $(date +%H:%M) $(tail -1 q3/round4/check.log)" >> q3/round4/pipeline.log
  if [ $done_flag = 1 ]; then break; fi
  # wait 20 min between passes (background job, not polling a task)
  timeout 1200 tail -f /dev/null
done
$PY q3/round2/screen_cli.py --round round4 report > q3/round4/screen_report.log 2>&1
echo "pipeline finished $(date +%H:%M)" >> q3/round4/pipeline.log
