#!/usr/bin/env bash
# usage: ep07_get.sh SHOT URL  -> downloads clip, logs job URL, makes 5-frame QA strip
set -e
cd "$(dirname "$0")/.."
f=episodes/07-linda-legal/clips/v/S$1.mp4
curl -sf -o "$f" "$2"
echo "S$1 $2" >> episodes/07-linda-legal/jobs.log
scripts/qa_strip5.sh "$f" qa/ep07/S$1.jpg
printf "S%s %ss\n" "$1" "$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")"
