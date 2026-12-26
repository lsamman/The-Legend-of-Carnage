# usage: drive.sh <mode> <tag> ; env SLOT_PAIRS
S=/private/tmp/claude-501/s/940870951540/scratchpad; export SLOT_MODE=$1 SLOT_OUT=$S/drv_$2; mkdir -p $SLOT_OUT; find $SLOT_OUT -name '*.png' -delete
"$S/copytest/EC.app/Contents/MacOS/Electoral Carnage" -batchmode -screen-width 1280 -screen-height 720 -screen-fullscreen 0 -logFile $S/drv_$2.log >/dev/null 2>&1 & pid=$!
for i in $(seq 1 110); do kill -0 $pid 2>/dev/null || break; sleep 1; done; kill -0 $pid 2>/dev/null && { echo "still running, stopping my copy"; kill -9 $pid; }
echo "ran ${i}s"; grep -E '^\[(Slot|Legend)\]' $S/drv_$2.log | cut -c1-900
