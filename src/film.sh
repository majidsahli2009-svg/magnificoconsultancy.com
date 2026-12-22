#!/bin/bash
# Joins rendered frames into the hero film. Usage: src/film.sh FRAMES_DIR   (folders: offshore fabrication bridge twin)
# Order: platform, fabrication, bridge, digital twin, then back into the platform from the same camera, so the loop has no cut.
set -e; F=$1; O=$(cd "$(dirname "$0")/.." && pwd)/assets/video; D=0.75; mkdir -p "$O"
IN=""; for s in offshore fabrication bridge twin offshore; do IN="$IN -framerate 24 -i $F/$s/%04d.png"; done
G="scale=1920:1080:flags=lanczos,split[a][b];[b]curves=all='0/0 0.72/0 1/1',gblur=sigma=26[g];[a][g]blend=all_mode=screen:all_opacity=0.55,eq=contrast=1.05:saturation=1.05,noise=alls=3:allf=t,format=yuv420p"
# offshore starts at frame 18, because frames 0-17 are used in the closing dissolve
L="[0:v]trim=start_frame=18,setpts=PTS-STARTPTS,fps=24[a];[1:v]fps=24[b];[2:v]fps=24[c];[3:v]fps=24[d];[4:v]trim=end_frame=18,setpts=PTS-STARTPTS,fps=24[e];"
L="$L[a][b]xfade=duration=$D:offset=2.5[x];[x][c]xfade=duration=$D:offset=5.25[y];[y][d]xfade=duration=$D:offset=8[z];[z][e]xfade=duration=$D:offset=11.25,$G"
ffmpeg -y -v error $IN -filter_complex "$L" -an -c:v libx264 -preset slow -crf 24 -movflags +faststart "$O/hero-engineering.mp4"
ffmpeg -y -v error -i "$O/hero-engineering.mp4" -an -c:v libvpx-vp9 -crf 36 -b:v 0 -row-mt 1 -cpu-used 3 "$O/hero-engineering.webm"
ls -la "$O"/hero*; ffprobe -v error -show_entries stream=width,height,nb_frames:format=duration -of csv=p=0 "$O/hero-engineering.mp4"
