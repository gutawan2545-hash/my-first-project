#!/bin/bash
# frames + mix -> preview mp4 (1080x1920, 30 fps), then the channel outro
set -e
ffmpeg -y -v error -framerate 30 -i frames/%05d.jpg -i audio/mix.wav -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest out/main.mp4
OUT=../../ep-4am-transfer/v2/outro.mp4
ffmpeg -y -v error -i $OUT -vf "fps=30,scale=1080:1920,format=yuv420p" -af "aresample=44100" -ac 2 -map 0:v -map 0:a -c:v libx264 -crf 19 -c:a aac -b:a 192k -shortest out/outro30.mp4
printf "file 'main.mp4'\nfile 'outro30.mp4'\n" > out/list.txt
ffmpeg -y -v error -f concat -safe 0 -i out/list.txt -c copy out/cold_palace_preview.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 out/cold_palace_preview.mp4
