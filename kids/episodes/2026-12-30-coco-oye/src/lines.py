import json,re,subprocess,wave
D='/root/.claude/projects/-home-claude-currentcove-media/86d09828-44b7-5823-9755-062e1429dfdb/tool-results'
ids='psyvvwkmulpd dyioblnjetlc uqscuswbbpxr dmaowjpduewf asyvzffudrlv rmmqcjknbtiv imifeiejjpcb rlntuvstbcol jkrsqicfyals fdswrsgdelqi qrgyjlnovmmh elxfxrcuisvu'.split()
L=[('coco',"Oye oye oye! Mujhe mat piyo! Main drink nahi hoon!"),('mochi',"Aaah! Coconut... baat kar raha hai?!"),('kiwi',"Drink nahi hoon! Drink nahi hoon! Hehehe!"),('coco',"Main Coco hoon! Aaj raat New Year hai... par mujhe fireworks dekhne hain."),('pip',"Fireworks? Easy! Mera Sparkle Rocket 3000! Three... two... one!"),('mochi',"Pip! Yeh rocket mere peeche kyun aa raha hai?! Bachaooo!"),('kiwi',"Bachaooo! Bachaooo!"),('coco',"Wow! Dekho dekho! Pura ped chamak raha hai!"),('pip',"Haan haan... yeh sab... planned tha!"),('kiwi',"Planned nahi tha! Planned nahi tha!"),('mochi',"Chalo... ab toh ek coconut pee hi leta hoon..."),('coco',"OYE! Phir se?!")]
cfg=json.load(open('/home/claude/currentcove-media/kids/config.json'))['voices']
FX={k:cfg[k]['fx'] for k in ['mochi','kiwi','pip']}; FX['coco']="asetrate=24000*1.30,aresample=24000,atempo=0.9"
out=[]
for i,(who,txt) in enumerate(L):
    d=json.load(open(f'{D}/mcp-Speko-audio_synthesize-{ids[i]}.txt'))
    src=re.search(r'saved to (\S+?\.wav)',d[0]['text']).group(1)
    trim="silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse"
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',src,'-af',FX[who]+',atempo=1.1,'+trim+',loudnorm=I=-16:TP=-1.5,aresample=48000','-ac','1','-ar','48000',f'vo/l{i:02d}.wav'],check=True)
    w=wave.open(f'vo/l{i:02d}.wav'); du=w.getnframes()/w.getframerate(); out.append(dict(who=who,text=txt,dur=round(du,3))); print(i,who,round(du,2),src[-12:])
json.dump(out,open('vo/lines.json','w'),ensure_ascii=False,indent=1)
print(sum(o['dur'] for o in out))
