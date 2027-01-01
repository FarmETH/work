"""Thumbnails + video size and length -> thumbs/, meta.json. Known items are kept as they are.
python3 thumbs.py            only what is new
python3 thumbs.py coprod     also redo every item whose path contains "coprod" (use it after a film was re-rendered)
python3 thumbs.py --all      probe everything again (keeps existing pictures)"""
import json, re, subprocess, os, sys, tempfile, urllib.request, urllib.error, concurrent.futures as cf
sys.path.insert(0,'.'); from items import CATS
U='https://farmeth.github.io/'
CH='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
def slug(s): return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')[:60]
def url(p): return p if p.startswith('http') else U+p.replace('FarmETH.github.io/','')
OLD=json.load(open('meta.json')) if os.path.exists('meta.json') else {}
ARGS=sys.argv[1:]; REDO=[a for a in ARGS if not a.startswith('-')]; TMP=tempfile.mkdtemp()
meta={}
def live(u):
    for _ in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u,method='HEAD'),timeout=30).status==200
        except urllib.error.HTTPError: return False
        except Exception: pass
    return False
def work(it):
    k,src,t,d,link=it; s=slug(src); out=f'thumbs/{s}.jpg'; m={'thumb':out}
    redo=any(a in src for a in REDO)
    if not redo and '--all' not in ARGS and OLD.get(s,{}).get('ok') and 'err' not in OLD[s] and os.path.exists(out): return s,OLD[s]
    if redo and os.path.exists(out): os.remove(out)
    try:
        if src.startswith('concepts/'):
            if not live(url(src)): return s,{'thumb':out,'ok':False,'err':'not live yet'}
            # picture: film.jpg for a film, pitch-samples/thumbs/<slug>.jpg (on this Mac only) for a site, else a screenshot
            pic=url(src).replace('film.mp4','film.jpg') if k=='v' else os.path.expanduser('~/Documents/Claude/pitch-samples/thumbs/'+src.split('/')[1]+'.jpg')
            if not os.path.exists(out) and (live(pic) if k=='v' else os.path.exists(pic)): subprocess.run(['ffmpeg','-v','error','-y','-i',pic,'-vf','scale=720:-2','-q:v','4',out],timeout=60)
        if k=='v':
            u=url(src); r=subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height:format=duration','-of','json',u],capture_output=True,text=True,timeout=60)
            j=json.loads(r.stdout); w=j['streams'][0]['width']; h=j['streams'][0]['height']; dur=float(j['format']['duration'])
            m.update(w=w,h=h,dur=dur)
            if not os.path.exists(out):
                subprocess.run(['ffmpeg','-v','error','-y','-ss',str(min(2.5,dur*0.25)),'-i',u,'-frames:v','1','-vf','scale=720:-2','-q:v','5',out],timeout=120)
        elif k=='y':
            m.update(w=9,h=16)
            if not os.path.exists(out):
                subprocess.run(['curl','-s','-f','-o','tmp_'+s+'.jpg',f'https://i.ytimg.com/vi/{src}/oardefault.jpg'])
                if not os.path.exists('tmp_'+s+'.jpg'): subprocess.run(['curl','-s','-o','tmp_'+s+'.jpg',f'https://i.ytimg.com/vi/{src}/hqdefault.jpg'])
                subprocess.run(['ffmpeg','-v','error','-y','-i','tmp_'+s+'.jpg','-vf','scale=720:-2','-q:v','5',out]); os.remove('tmp_'+s+'.jpg')
        else:
            m.update(w=16,h=10)
            if not os.path.exists(out):
                png=f'{TMP}/{s}.png'
                subprocess.run([CH,'--headless=new',*(['--use-angle=metal'] if src.startswith('concepts/') else ['--disable-gpu']),'--hide-scrollbars','--virtual-time-budget=9000','--window-size=1280,800','--screenshot='+png,url(src)],capture_output=True,timeout=90)
                subprocess.run(['ffmpeg','-v','error','-y','-i',png,'-vf','scale=720:-2','-q:v','5',out])
    except Exception as e: m['err']=str(e)
    m['ok']=os.path.exists(out); return s,m
its=[it for c in CATS for it in c[3]]
os.makedirs('thumbs',exist_ok=True)
with cf.ThreadPoolExecutor(6) as ex:
    for s,m in ex.map(work,its): meta[s]=m
json.dump(meta,open('meta.json','w'),indent=0)
print(len(its),'items;', [s for s,m in meta.items() if not m['ok'] or 'err' in m])
