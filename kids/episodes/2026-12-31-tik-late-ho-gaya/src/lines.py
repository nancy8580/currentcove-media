import json,subprocess,wave
L=[('tik',"Uh-oh! Main phir se late hoon! Mera New Year chhoot jayega!"),('lulu',"Arre arre, ro mat! Tum kaun ho, chhotu?"),('tik',"Main Tik hoon... meri chaabi bahut dheemi hai. Har saal sab mujhse pehle New Year mana lete hain."),('pip',"Dheemi chaabi? Main fix karta hoon! Mera Turbo Key 3000!"),('mochi',"Pip... tumhari har machine phat jaati hai!"),('pip',"Is baar nahi! Three... two... one!"),('mochi',"Lo... bijli bhi chali gayi. Ab toh pakka late ho gaye!"),('lulu',"Koi baat nahi! Hum sab Tik ke time pe hi New Year manayenge!"),('tik',"Sach mein? Tum sab... mere liye rukoge?"),('mochi',"Haan haan! Par tab tak... main cake kha sakta hoon na?"),('tik',"Ting ting ting! Bara baj gaye! Happy New Year, doston!"),('lulu',"Happy New Year, Tik! Arre... Mochi, cake kahan gaya?"),('mochi',"Hehe... cake toh time pe aa gaya tha!")]
cfg=json.load(open('/home/claude/currentcove-media/kids/config.json'))['voices']
FX={k:cfg[k]['fx'] for k in ['mochi','lulu','pip']}; FX['tik']="asetrate=24000*1.35,aresample=24000,atempo=0.88"
trim="silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse"
out=[]
for i,(who,txt) in enumerate(L):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'vo/raw/l{i:02d}.wav','-af',FX[who]+',atempo=1.12,'+trim+',loudnorm=I=-16:TP=-1.5,aresample=48000','-ac','1','-ar','48000',f'vo/l{i:02d}.wav'],check=True)
    w=wave.open(f'vo/l{i:02d}.wav'); du=w.getnframes()/w.getframerate(); out.append(dict(who=who,text=txt,dur=round(du,3))); print(i,who,round(du,2))
json.dump(out,open('vo/lines.json','w'),ensure_ascii=False,indent=1)
print(sum(o['dur'] for o in out))
