"""Share pictures: og/<category>.html (written by build.py) -> og/<category>.jpg"""
import glob, os, subprocess, tempfile, concurrent.futures as cf
CH='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
T=tempfile.mkdtemp()
def shot(f):
    n=os.path.basename(f)[:-5]; png=f'{T}/{n}.png'
    subprocess.run([CH,'--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files',f'--user-data-dir={T}/p-{n}','--virtual-time-budget=6000','--window-size=1200,630','--screenshot='+png,'file://'+os.path.abspath(f)],capture_output=True,timeout=90)
    subprocess.run(['ffmpeg','-v','error','-y','-i',png,'-q:v','4',f'og/{n}.jpg']); os.remove(png); return n
with cf.ThreadPoolExecutor(3) as ex: print('share pictures:',*ex.map(shot,sorted(glob.glob('og/*.html'))))
subprocess.run(['rm','-rf',T])
