#!/usr/bin/env bash
# usage: qa_strip5.sh clip.mp4 out.jpg -> 5 frames at 0,25,50,75,~100% hstacked (height 300)
set -e
in=$1; out=$2
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$in")
tmp=$(mktemp -d); i=0; args=()
for f in 0 0.25 0.5 0.75 0.97; do t=$(python3 -c "print($d*$f)"); ffmpeg -v error -y -ss $t -i "$in" -frames:v 1 -vf scale=-1:300 "$tmp/$i.png"; args+=(-i "$tmp/$i.png"); i=$((i+1)); done
ffmpeg -v error -y "${args[@]}" -filter_complex hstack=5 "$out"; rm -rf "$tmp"
