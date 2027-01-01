import json,subprocess,wave
L=[('bramble',"Arre baap re! Mera golden apple gayab! Aaj toh orchard ka mela hai!"),('lulu',"Oh no! Bramble ji, ro mat. Kisi ne dekha kya?"),('mochi',"Main? Nahi nahi! Woh... hawa le gayi! Bahut tez hawa thi!"),('kiwi',"Tez hawa thi! Tez hawa thi!"),('bramble',"Hawa? Par aaj toh ek patta bhi nahi hil raha!"),('mochi',"Arre woh... toofan tha! Aur toofan mein ek UFO bhi tha!"),('kiwi',"UFO bhi tha! UFO bhi tha!"),('lulu',"Mochi... tumhara pet kyun chamak raha hai?"),('mochi',"Uh-oh... Sorry Bramble. Maine hi khaya. Bahut bhookh lagi thi."),('bramble',"Sach bolne ke liye thank you, Mochi! Chalo, sab milke naya apple dhoondhte hain!"),('lulu',"Ek... do... teen... hilao!"),('mochi',"Aaha! Sach bolne ka inaam... ek aur apple!"),('kiwi',"Pehle Bramble ka! Pehle Bramble ka!")]
cfg=json.load(open('/home/claude/currentcove-media/kids/config.json'))['voices']
FX={k:cfg[k]['fx'] for k in ['mochi','lulu','kiwi']}; FX['bramble']="asetrate=24000*1.2,aresample=24000,atempo=0.9"
trim="silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse"
out=[]
for i,(who,txt) in enumerate(L):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'vo/raw/l{i:02d}.wav','-af',FX[who]+',atempo=1.1,'+trim+',loudnorm=I=-16:TP=-1.5,aresample=48000','-ac','1','-ar','48000',f'vo/l{i:02d}.wav'],check=True)
    w=wave.open(f'vo/l{i:02d}.wav'); du=w.getnframes()/w.getframerate(); out.append(dict(who=who,text=txt,dur=round(du,3))); print(i,who,round(du,2))
json.dump(out,open('vo/lines.json','w'),ensure_ascii=False,indent=1)
print(sum(o['dur'] for o in out))
