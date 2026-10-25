#!/usr/bin/env bash
# Split the final render into Part 1 / Part 2 for TikTok (run from syukur/ after the final render).
# Part 1: 0 → end of "…azab-Ku amatlah pedih" (audio 64.95 s); the picture freezes at 64.60 s,
#         just before the next scene's entrance; the music carries on under a 1.5 s fade to black.
# Part 2: starts at 59.45 s ("dan sekiranya kau kufur…") so it visibly continues Part 1, runs to the
#         end, holds the last frame and fades to black. No intro on either part.
set -euo pipefail
SRC=renders/SYUKUR-final-1080x1920.mp4; BGM=assets/audio/bgm.mp3
ENC=(-r 30 -c:v libx264 -preset slow -crf 14 -profile:v high -c:a aac -b:a 192k -ar 48000 -movflags +faststart)
ffmpeg -v error -y -i "$SRC" -ss 64.95 -t 2.6 -i "$BGM" -filter_complex "\
[0:v]trim=0:64.60,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=2.85,fade=t=out:st=65.75:d=1.5,format=yuv420p[v];\
[0:a]atrim=0:64.95,asetpts=PTS-STARTPTS,afade=t=out:st=64.87:d=0.08[a0];\
[1:a]volume=0.14,afade=t=in:d=0.08,afade=t=out:st=0.2:d=2.3,aresample=48000[m];\
[a0][m]concat=n=2:v=0:a=1,apad=whole_dur=67.45[a]" -map "[v]" -map "[a]" -t 67.45 "${ENC[@]}" renders/SYUKUR-Part1.mp4
ffmpeg -v error -y -ss 59.45 -i "$SRC" -filter_complex "\
[0:v]setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=1.6,fade=t=out:st=71.95:d=1.5,format=yuv420p[v];\
[0:a]asetpts=PTS-STARTPTS,afade=t=in:d=0.15,apad=whole_dur=73.6[a]" -map "[v]" -map "[a]" -t 73.6 "${ENC[@]}" renders/SYUKUR-Part2.mp4
