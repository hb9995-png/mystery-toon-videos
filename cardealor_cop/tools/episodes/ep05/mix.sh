#!/bin/bash
# 작업 폴더에서 실행: video.mp4 + voice.wav + bgm → reel.mp4 (배경음악은 내레이션 아래로 덕킹)
D=$(cat dur.txt); python3 "$(dirname "$0")/../../bgm.py" bgm.wav $D 505
F=$(python3 -c "print($D-0.4)")
ffmpeg -v error -y -i video.mp4 -i voice.wav -i bgm.wav -filter_complex "[1:a]aformat=channel_layouts=stereo,loudnorm=I=-15:TP=-1.5,aresample=48000,asplit[v][k];[2:a]aformat=channel_layouts=stereo,aresample=48000,volume=0.16[b];[b][k]sidechaincompress=threshold=0.05:ratio=4:release=350[bd];[v][bd]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.9,afade=t=out:st=$F:d=0.4[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 160k -ar 48000 -shortest -movflags +faststart reel.mp4
