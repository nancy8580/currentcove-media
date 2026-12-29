import json,re,subprocess,wave,sys
D='/root/.claude/projects/-home-claude-currentcove-media/fbbc8cfa-7da2-5955-a69f-468722594843/tool-results'
ids='clvljxrienwx vbiaierfqbzb qkqzkpznfukj zvffgndjtgdc jddcmgdvoenp phywozzuxqgu nisswgdguaar wacffymotaia zhtnpiiwtelz nwmlejnfglxz wdchoiajvixb dxgbaolujclz'.split()
L=[('lulu',"Pip! Band karo! Main toh snow-cone ban gayi!"),('pip',"Oops! Magic button dab gaya... par dekho, snow zinda ho gaya!"),('flurry',"Hello! Main... zinda hoon? Wow! Mera naam Flurry hai!"),('kiwi',"Zinda hoon! Zinda hoon! Hehehe!"),('flurry',"Mera ek sapna hai... main bhi Kiwi jaisa udna chahta hoon!"),('pip',"Easy! Mera Rocket Sled 3000! Three... two... one!"),('flurry',"Aaaah! Main gir raha hoon! Bachaooo!"),('lulu',"Darr mat, Flurry! Main hoon na!"),('flurry',"Wow! Main ud raha hoon! Main sach mein ud raha hoon!"),('kiwi',"Main bhi! Main bhi! Main bhi!"),('pip',"Haha! Kiwi ab snow-parrot ban gaya!"),('kiwi',"Snow-parrot! Snow-parrot! Brrrr!")]
FX={'pip':"asetrate=24000*1.18,aresample=24000,atempo=0.95",'kiwi':"asetrate=24000*1.45,aresample=24000,atempo=0.85,aecho=0.8:0.6:45:0.25",'lulu':"asetrate=24000*1.18,aresample=24000,atempo=0.92",'flurry':"asetrate=24000*1.22,aresample=24000,atempo=0.9"}
out=[]
for i,(who,txt) in enumerate(L):
    d=json.load(open(f'{D}/mcp-Speko-audio_synthesize-{ids[i]}.txt'))
    src=re.search(r'saved to (\S+?\.wav)',d[0]['text']).group(1)
    meta=json.loads(d[1]['text']); 
    trim="silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse"
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',src,'-af',FX[who]+',atempo=1.1,'+trim+',loudnorm=I=-16:TP=-1.5,aresample=48000','-ac','1','-ar','48000',f'vo/l{i:02d}.wav'],check=True)
    w=wave.open(f'vo/l{i:02d}.wav'); du=w.getnframes()/w.getframerate(); out.append(dict(who=who,text=txt,dur=round(du,3))); print(i,who,round(du,2),meta.get('provider'),meta.get('model'),meta.get('voice'))
json.dump(out,open('vo/lines.json','w'),ensure_ascii=False,indent=1)
print(sum(o['dur'] for o in out))
