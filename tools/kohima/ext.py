import json,sys,base64,re,glob
D='/root/.claude/projects/-home-claude-currentcove-media/df2b6a16-cf8e-5620-ba61-04ff9de4a31c/tool-results/'
for i,f in enumerate(['1796628087761','1796628090413','1796628092669','1796628094890','1796628097425','1796628099454','1796628102390']):
    p=glob.glob(D+'*'+f+'*')[0]
    t=json.load(open(p))[0]['text']
    m=re.search(r'"(?:audio|audioBase64|base64|data)"\s*:\s*"([A-Za-z0-9+/=]{1000,})"',t)
    open(f'vo/b{i}.wav','wb').write(base64.b64decode(m.group(1)));print(i,len(m.group(1)))
