set -e
D=$(python3 -c "import json;print(json.load(open('vo/timing.json'))['TOTAL'])")
ffmpeg -v error -y -i video.mp4 -i vo/voice.wav -i music.wav -i sfx.wav -filter_complex "[1:a]aresample=48000,highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=90,asplit=2[vs][v1];[2:a]aresample=48000,volume=0.2[m];[m][vs]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[md];[3:a]aresample=48000,volume=0.45[sx];[md][v1][sx]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5,atrim=0:$D[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 128k mix.mp4
ffmpeg -v error -y -i mix.mp4 -c:v libx264 -preset veryfast -b:v 1900k -pass 1 -passlogfile pl -an -f null /dev/null
ffmpeg -v error -y -i mix.mp4 -c:v libx264 -preset veryfast -b:v 1900k -pass 2 -passlogfile pl -c:a aac -b:a 128k -pix_fmt yuv420p -movflags +faststart final.mp4
echo ENCDONE
