set -e
# YT: voice + sfx + ambience + score (ducked); IG: no music
ffmpeg -y -v error -i out/video.mp4 -i vo/voice.wav -i out/sfx.wav -i out/amb.wav -i music.wav -filter_complex "\
[1:a]aresample=48000,highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=90,asplit=2[vs][v1];\
[4:a]aresample=48000,volume=0.24[m];[m][vs]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[md];\
[2:a]aresample=48000,volume=0.45[s];[3:a]aresample=48000,volume=0.25[r];\
[md][v1][s][r]amix=inputs=4:normalize=0,loudnorm=I=-14:TP=-1.5[a]" -map 0:v -map "[a]" \
 -vf "hqdn3d=1.2:1.2:3:3" -c:v libx264 -preset veryfast -b:v 4500k -maxrate 6000k -bufsize 9000k -pix_fmt yuv420p -c:a aac -b:a 160k -ar 48000 -movflags +faststart -shortest out/final.mp4
ls -la out/final.mp4
