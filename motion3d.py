"""One link with all motion graphics + 3D-looking videos: /work/motion-3d/ . Run: python3 motion3d.py"""
src=open('build.py').read().split('# ---------- category pages ----------')[0]
exec(src)
by={w['src']:w for w in WORKS}
SP='video-samples/saas-explainers/';V='video-samples/v/';T='tosco042/';F='FarmETH.github.io/media/full/'
FEATV=SP+'cashlane.mp4'
SECS=[('Motion graphics & product films',[T+'samples/halcyon.mp4',SP+'spool.mp4',T+'samples/ledgerly.mp4',SP+'lionbox.mp4',T+'samples/streak.mp4',F+'blip.mp4',V+'dialvo-launch-film.mp4',V+'macless-walkthrough.mp4',V+'walkthisplan-launch.mp4',V+'groupfactor-launch.mp4',V+'vcxplore-launch.mp4',T+'samples/on-the-road.mp4',T+'samples/josh-vector-studio.mp4','tosco-showreel/videos/why-musk-spacex-shares.mp4',V+'akka-explainer.mp4',V+'donemail-launch.mp4',V+'privatize-launch.mp4',V+'wisenest-launch.mp4',T+'qisma/v2_s2_en_916.mp4',T+'qisma/v2_s1_ar_916.mp4',V+'orka-launch.mp4',V+'ascripto-launch.mp4',V+'norimate-launch.mp4','video-samples/neoh/slides/neoh-01-animated.mp4']),
('3D & 3D-look films',[T+'cosine-c20/film_1080p.mp4',V+'akerf-exploded-16x9.mp4','tosco-showreel/videos/maple-street.mp4',V+'exotechhk-teaser-16x9.mp4',V+'akerf-teaser-16x9.mp4',T+'lake-at-dawn/final.mp4',V+'akerf-booth-loop.mp4',V+'exotechhk-booth-loop.mp4','new-shorts/v/aqueduct.mp4','new-shorts/v/road.mp4','vexora-logo/media/Vexora_logo_rotating.mp4','pharma-vial-sample/img/turntable.mp4',T+'talking-head/hoot-talking.mp4',T+'scholarhawk/hawk/hawk-talking.mp4'])]
NEW=[w for w in WORKS if w['new'] and w['kind']=='v']  # new samples join by themselves, first in their section
SECS[1][1][:0]=[w['src'] for w in NEW if '3d' in w['tags']]
SECS[0][1][:0]=[w['src'] for w in NEW if '3d' not in w['tags'] and set(w['tags'])&{'motion','saas','animation','hardware'}]
ws=[by[FEATV]]+[by[s] for _,l in SECS for s in l]
up='../';s=stats(ws)
def c2(w):  # video only: no case link, no category chips
    x=dict(w);x['link']=None;x['tags']=['m'];return card(x,up,'m')
lede='Motion graphics, product films and 3D in one place. Tap any piece to play it.'
h=head('Motion graphics & 3D · work by Tosco',f'{len(ws)} videos. {lede}','og/motion.jpg','motion-3d/',up)+topbar('',up)
f=ws[0]
h+=(f'<main class="wrap"><section class="hero cat"><span class="kicker">Motion & 3D</span><h1>Motion graphics & 3D</h1><p class="lede">{lede}</p>{scale_strip(s)}{HONEST}</section>'
    f'<section class="feat reveal"><div class="fshot">{c2(f)}</div><div class="ftext"><span class="kicker">Start with this one</span><h2>{e(f["title"])}</h2><p>{e(f["note"])}</p></div></section>')
for t,l in SECS:h+=f'<h2 class="sec reveal">{e(t)} · {len(l)}</h2><section class="grid">'+''.join(c2(by[x]) for x in l)+'</section>'
h+=f'</main>{foot(up)}{LB}<script>{JS}</script></body></html>'
os.makedirs('motion-3d',exist_ok=True);open('motion-3d/index.html','w').write(h)
miss=[w['src'] for w in WORKS if w['kind']=='v' and set(w['tags'])&{'motion','saas','3d','hardware'} and w not in ws]
print(len(ws),'videos; left out:',miss)
for w in ws:print(url(w['src']))
