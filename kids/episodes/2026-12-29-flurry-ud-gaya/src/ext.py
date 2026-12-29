import json,sys,base64,re
d=json.load(open(sys.argv[1])); t=''.join(x.get('text','') for x in d)
try: j=json.loads(t)
except Exception: j=None
def find(o,k):
    if isinstance(o,dict):
        for a,b in o.items():
            if a==k: return b
            r=find(b,k)
            if r is not None: return r
    if isinstance(o,list):
        for b in o:
            r=find(b,k)
            if r is not None: return r
b64=find(j,'audio') or find(j,'audioBase64') or find(j,'base64')
if isinstance(b64,dict): b64=b64.get('data') or b64.get('base64')
print({k:find(j,k) for k in ['content_type','contentType','sample_rate','sampleRate','cost_usd']})
open(sys.argv[2],'wb').write(base64.b64decode(b64))
