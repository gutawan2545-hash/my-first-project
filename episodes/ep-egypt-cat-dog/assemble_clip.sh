#!/bin/bash
# Joins out/clip_silent.mp4 with the channel outro -> out/clip.mp4 (1080x1920, 24 fps, AAC).
# The main part has no voice yet, so it gets a silent audio track to match the outro's.
set -e
cd "$(dirname "$0")"
OUTRO=../../pipeline/v2/outro.mp4
ffmpeg -y -loglevel error -i out/clip_silent.mp4 -i "$OUTRO" -f lavfi -t 1 -i anullsrc=r=48000:cl=stereo \
  -filter_complex "[0:v]fps=24,format=yuv420p,setsar=1[v0];[1:v]fps=24,scale=1080:1920,format=yuv420p,setsar=1[v1];\
[2:a]apad[sil];[sil]atrim=0:$(ffprobe -v error -show_entries format=duration -of csv=p=0 out/clip_silent.mp4)[a0];\
[1:a]aresample=48000,aformat=channel_layouts=stereo[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" \
  -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 160k -movflags +faststart out/clip.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 out/clip.mp4
