#!/bin/sh
set -eu
test "$(command -v llama-server)" = /opt/llama/bin/llama-server
llama-server --version 2>&1 | tee /tmp/version
grep -F '9bd3b96' /tmp/version
llama-server --help > /tmp/server-help 2>&1
for opt in --load-mode --spec-draft-n-max draft-mtp --kv-unified --mmproj; do
    grep -q -- "$opt" /tmp/server-help
done
clip=$(mktemp --suffix=.mp4)
trap 'rm -f "$clip"' EXIT
ffmpeg -v error -y -f lavfi -i 'color=red:s=320x240:r=8:d=2[r];color=blue:s=320x240:r=8:d=2[b];[r][b]concat=n=2:v=1:a=0' -c:v libx264 "$clip"
test "$(ffprobe -v error -select_streams v:0 -show_entries stream=nb_frames -of csv=p=0 "$clip")" = 32
pixels=$(ffmpeg -v error -i "$clip" -vf fps=1/2,scale=1:1 -pix_fmt rgb24 -f rawvideo - | od -An -tu1)
set -- $pixels
test "$#" = 6
test "$1" -gt 240 && test "$3" -lt 15 || exit 1
test "$4" -lt 15 && test "$6" -gt 240 || exit 1
echo "H.264 decode OK"
