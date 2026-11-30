#!/bin/bash
# фон + слои текста -> MP4 1080x1920. usage: compose.sh id type src dur [ss] [speed]
B=$(dirname "$0"); M=$B/../..; id=$1; type=$2; src=$3; dur=$4; ss=${5:-0}; sp=${6:-1}
COL="hue=s=0.12,eq=brightness=-0.05:contrast=1.06"
L=$B/layers/$id.png; Q=$B/layers/${id}_q.png
case $type in
 photo) IN=(-loop 1 -t $dur -i "$M/$src"); BG="[0:v]scale=1188:2112:force_original_aspect_ratio=increase,crop=1188:2112,crop=1080:1920:x='(iw-ow)/2+40*sin(t/$dur*3.14)':y='(ih-oh)/2*(1-t/$dur)',fps=30,$COL,setsar=1[bg]";;
 video) IN=(-ss $ss -t $(python3 -c "print($dur/$sp)") -i "$M/$src"); BG="[0:v]setpts=PTS/$sp,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,$COL,setsar=1${EXTRA}[bg]";;
 flat) IN=(-f lavfi -t $dur -i color=c=0x1C1C1C:s=1080x1920:r=30); BG="[0:v]null[bg]";;
esac
if [ -f "$Q" ]; then
 ffmpeg -v error -y "${IN[@]}" -loop 1 -t $dur -i "$Q" -loop 1 -t $dur -i "$L" -filter_complex "$BG;[bg][1:v]overlay=0:0:enable='lt(t,2)'[a];[a][2:v]overlay=0:0:enable='gte(t,2)',format=yuv420p[v]" -map "[v]" -t $dur -c:v libx264 -crf 20 -preset medium -movflags +faststart -an $B/../2026-12-tyzhden-3-storis/$id.mp4
else
 ffmpeg -v error -y "${IN[@]}" -loop 1 -t $dur -i "$L" -filter_complex "$BG;[bg][1:v]overlay=0:0,format=yuv420p[v]" -map "[v]" -t $dur -c:v libx264 -crf 20 -preset medium -movflags +faststart -an $B/../2026-12-tyzhden-3-storis/$id.mp4
fi
echo "$id done"
