import json,re,glob,shutil
D='/root/.claude/projects/-home-claude-currentcove-media/04827084-3799-5023-984e-bc926cff8912/tool-results/'
for i,f in enumerate(['1796642265144','1796642310206','1796642312357','1796642314262','1796642275023','1796642277027','1796642316159']):
    t=json.load(open(glob.glob(D+'*audio_synthesize*'+f+'*')[0]))[0]['text']
    shutil.copy(re.search(r'saved to (\S+\.wav)',t).group(1),f'vo/b{i}.wav')
