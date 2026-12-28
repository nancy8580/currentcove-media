import json,re,subprocess,wave,sys
D=sys.argv[1]
ids='qvxagnlqbbwz xfxicwnstgur caowqhgvacpu rgyievjglkdw qghhfqfebxyk lmvjgbmcuwcy szdzvqjefetm tludwfzkdytk klirotakypbu wsamketlyeyg rxyitcthjvew nedrkvrfacfr'.split()
L=[('sprout',"Bas karo! Bas! Main doob jaunga!"),('mochi',"Arre jaldi bado na! Mujhe abhi mango chahiye, bhookh lagi hai!"),('lulu',"Mochi, plants ko time lagta hai. Thoda wait karo na."),('kiwi',"Bhookh lagi hai! Bhookh lagi hai! Bhookh lagi hai!"),('mochi',"Wait? Nahi! Main isse khinch ke bada kar dunga!"),('sprout',"Ouch! Main rubber band nahi hoon... aur mango bhi nahi! Main strawberry hoon!"),('kiwi',"Mango nahi! Mango nahi! Hehehe!"),('mochi',"Hmph... theek hai. Main chup-chaap wait karunga."),('sprout',"Ta-daa! Yeh lo, tumhari strawberry!"),('lulu',"Dekha Mochi? Sabr ka phal meetha hota hai!"),('mochi',"Aur bada bhi! Chalo, teeno share karte hain!"),('kiwi',"Mera wala bada! Mera wala bada!")]
FX={'mochi':"asetrate=24000*1.28,aresample=24000,atempo=0.86",'kiwi':"asetrate=24000*1.45,aresample=24000,atempo=0.85,aecho=0.8:0.6:45:0.25",'lulu':"asetrate=24000*1.18,aresample=24000,atempo=0.92",'sprout':"asetrate=24000*1.32,aresample=24000,atempo=0.9"}
out=[]
for i,(who,txt) in enumerate(L):
    t='\n'.join(x['text'] for x in json.load(open(f'{D}/mcp-Speko-audio_synthesize-{ids[i]}.txt')))
    src=re.search(r'saved to (\S+?\.wav)',t).group(1)
    trim="silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse"
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',src,'-af',FX[who]+',atempo=1.1,'+trim+',loudnorm=I=-16:TP=-1.5,aresample=48000','-ac','1','-ar','48000',f'vo/l{i:02d}.wav'],check=True)
    w=wave.open(f'vo/l{i:02d}.wav'); d=w.getnframes()/w.getframerate(); out.append(dict(who=who,text=txt,dur=round(d,3))); print(i,who,round(d,2))
json.dump(out,open('vo/lines.json','w'),ensure_ascii=False,indent=1)
print(sum(o['dur'] for o in out))
