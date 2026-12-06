#!/usr/bin/env bash
# story2.mp4 = install_anim/install.mp4 scaled to 0.74 (title y>=260, footer <=1580) on the stories background, feathered edges
cd "$(dirname "$0")"; read S OFF < story2_params.txt
ffmpeg -v error -y -loop 1 -i bg.jpg -i ../install_anim/install.mp4 -filter_complex \
 "[1:v]scale=800:-2,format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='255*min(1\,min(min(X\,W-X)\,min(Y\,H-Y))/90)'[v];[0:v][v]overlay=140:$OFF:shortest=1,format=yuv420p[o]" \
 -map "[o]" -map 1:a? -c:v libx264 -crf 20 -c:a copy -movflags +faststart story2.mp4
