set -e
ffmpeg -y -v error -i out/video.mp4 -i vo/voice.wav -i out/sfx.wav -i out/amb.wav -i music.wav -filter_complex "\
[1:a]aresample=48000,highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=90,asplit=2[vs][v1];\
[4:a]aresample=48000,volume=0.26[m];[m][vs]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[md];\
[2:a]aresample=48000,volume=0.55[s];[3:a]aresample=48000,volume=0.32[r];\
[md][v1][s][r]amix=inputs=4:normalize=0,loudnorm=I=-14:TP=-1.5[a]" -map 0:v -map "[a]" \
 -vf unsharp=5:5:0.4 -c:v libx264 -preset slow -crf ${CRF:-17} -maxrate 16M -bufsize 32M -pix_fmt yuv420p -profile:v high -level 4.2 \
 -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest out/final.mp4
ls -la out/final.mp4
