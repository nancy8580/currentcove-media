import json,re,subprocess,wave,sys
D=sys.argv[1]
ids=['aoistqrtsywr','ldpmqsxtiqxu','fieopunavegh','rmvsguftoliy','cdvjjgsxroth','ugvvzzeyyemi','bgqhiextfeyi','zorrbpzmjlnq','cnvgwmdqvlxk','mjcdqxtokfmj','ulbrqbspztwz','khiqfqskpgtm']
L=[('lulu',"Aaah! Mere sir pe kya gira?!"),('glimmer',"Oops, sorry! Main Glimmer hoon... aasmaan se gir gaya!"),('lulu',"Arre, tum toh ek chhota sa star ho! Ro mat, hum help karenge."),('mochi',"Ooh, golden candy! Yeh toh mera snack hai!"),('glimmer',"Main candy nahi hoon! Main star hoon!"),('lulu',"Mochi, chhodo usse! Sorry Glimmer, sorry sorry!"),('pip',"Tension mat lo! Mera Sky Rocket 3000 tumhe ghar bhejega! 3... 2... 1..."),('pip',"Hmm... thoda zyada power ho gaya."),('glimmer',"Raat ho rahi hai... aur meri roshni kam ho rahi hai!"),('lulu',"Aah... aah... AAH-CHHOO!"),('glimmer',"Wheee! Main ghar pahunch gaya! Thank you, Lulu!"),('mochi',"Waah, kitna pyaara... par mera candy?")]
FX={'lulu':"asetrate=24000*1.18,aresample=24000,atempo=0.92",'mochi':"asetrate=24000*1.28,aresample=24000,atempo=0.86",'pip':"asetrate=24000*1.18,aresample=24000,atempo=0.95",'glimmer':"asetrate=24000*1.38,aresample=24000,atempo=0.88,aecho=0.8:0.5:28:0.18"}
out=[]
for i,(who,txt) in enumerate(L):
    t='\n'.join(x['text'] for x in json.load(open(f'{D}/mcp-Speko-audio_synthesize-{ids[i]}.txt')))
    src=re.search(r'saved to (\S+?\.wav)',t).group(1)
    trim="silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse"
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',src,'-af',FX[who]+',atempo=1.1,'+trim+',loudnorm=I=-16:TP=-1.5,aresample=48000','-ac','1','-ar','48000',f'vo/l{i:02d}.wav'],check=True)
    w=wave.open(f'vo/l{i:02d}.wav'); d=w.getnframes()/w.getframerate(); out.append(dict(who=who,text=txt,dur=round(d,3))); print(i,who,round(d,2))
json.dump(out,open('vo/lines.json','w'),ensure_ascii=False,indent=1)
print(sum(o['dur'] for o in out))
