#!/bin/bash
# bash build.sh <folge> tts [ids..] | sound | stills t1 t2 .. | render <ziel.mp4>
set -e
export MEME_HOME="$(cd "$(dirname "$0")" && pwd)"; export EP="$MEME_HOME/episodes/$1"; CMD=$2; shift 2
R="$EP/_run.js"; cat "$MEME_HOME/lib/lib.js" "$EP/scenes.js" "$MEME_HOME/lib/tail.js" > "$R"
case $CMD in
 tts) python3 "$MEME_HOME/lib/tts.py" "$@" 2>&1 | grep -vE "resampl|sample_rate|^$|sandbox";;
 sound) python3 "$EP/sound.py";;
 stills) node "$R" s "$@"; echo "$EP/sheet.jpg";;
 render) N=$(python3 -c "import json;print(round(json.load(open('$EP/time.json'))['END']*30))"); M=$((N/2)); T=$(mktemp -d)
  node "$R" r 0 $M $T/a.mp4 & A=$!; node "$R" r $M $N $T/b.mp4; wait $A
  printf "file a.mp4\nfile b.mp4\n" > $T/l.txt
  ffmpeg -v error -y -f concat -i $T/l.txt -i "$EP/mix.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af loudnorm=I=-15:TP=-1.5 -ar 48000 -movflags +faststart "$1"
  ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv "$1";;
esac
