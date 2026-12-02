#!/bin/bash
# Joins out/clip_silent.mp4 + out/mix.wav (voice, music, sfx from mix_egypt.py) with the channel outro -> out/clip.mp4
# (1080x1920, 24 fps, AAC). The main mix is loudness-normalised to -14 LUFS / -1.5 dBTP for phones and socials.
# If out/mix.wav is missing, the main part gets silence instead.
set -e
cd "$(dirname "$0")"
OUTRO=../../pipeline/v2/outro.mp4
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 out/clip_silent.mp4)
if [ -f out/mix.wav ]; then A0="-i out/mix.wav"; AF="[1:a]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,atrim=0:$DUR,apad=whole_dur=$DUR[a0]"
else A0="-f lavfi -t $DUR -i anullsrc=r=48000:cl=stereo"; AF="[1:a]anull[a0]"; fi
ffmpeg -y -loglevel error -i out/clip_silent.mp4 $A0 -i "$OUTRO" \
  -filter_complex "[0:v]fps=24,format=yuv420p,setsar=1[v0];[2:v]fps=24,scale=1080:1920,format=yuv420p,setsar=1[v1];\
$AF;[2:a]aresample=48000,aformat=channel_layouts=stereo[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" \
  -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k -movflags +faststart out/clip.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 out/clip.mp4
