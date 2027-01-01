"""New samples from the FarmETH/concepts repo, live at https://farmeth.github.io/concepts/<slug>/ .
ONE LINE PER SAMPLE: (slug, "film" or "site", title, one true sentence, "category category category")
Strongest first: this order is the order on every page. The first category is the main one. Use 1 to 3 categories.
Categories: shorts youtube talking-head ads trailers ai-video | motion animation lessons maps saas apps | 3d hardware | web ecommerce brand
Then run ./rebuild.sh (see README.md). A sample that is not live yet is skipped with a warning."""
SAMPLES = [
 ("coprod","film","coprod: one bus, one robot","Loose cables pull into one line, four modules click on, and a robot gets up. Concept film.","hardware 3d motion"),
 ("circuit-ninja","film","CircuitNinja: from ZIP to board","A ZIP goes in, the layers are checked, the copper draws itself and the board ships. Concept film.","hardware 3d motion"),
 ("sunfi","film","SunFi: every payment lifts the shop","A deposit lands on the noisy generator, the panels go up and six monthly blocks stack under a small shop. Vertical 3D explainer, made in Blender. Concept.","3d animation ads motion"),
 ("zyke-band","film","Zyke Band: the loud screen goes dark","A watch full of alerts switches off and becomes a plain band. Vertical concept.","shorts ads hardware"),
 ("oceanphos","film","Who was he? The 1971 hijacking","A report page, a timeline, a map and the buried money tell the D. B. Cooper case, each on the narrator's word. Self-made documentary sample.","youtube maps motion"),
 ("sallea","film","sallea: print, wrap, wash","A salt core is printed, wrapped in carbon fibre and dissolved, and a hollow part is left. Concept film.","3d hardware motion"),
 ("polden-trailer","film","Before the Tide: game trailer","Gameplay trailer for my own small prototype: ring five bells before the wave comes back. In Russian, and the game is playable on its page.","trailers 3d animation"),
 ("parga-japon","film","Spain to Japan, stop by stop","A paper map, a flight to Tokyo and a train to Kyoto, Osaka and Hiroshima. Self-made sample, in Spanish.","maps motion animation"),
 ("kosmo","film","The building that washes itself","Words fill the windows and a wave takes them away, then the same move in three vertical formats. Self-made sample, in French.","shorts ads motion"),
 ("tasvr","film","Tasvr: one brief, three towns","The same scooter rides through Mumbai, Mysuru and Kochi, and the town, the clothes and the script change around it. Vertical concept.","ads shorts animation"),
 ("pawpulse","film","PawPulse: same number, different dog","Two dogs, both at 104 bpm, and two different meanings. Vertical concept.","shorts ads hardware"),
 ("dlabs","film","Cut to the drum","A stage-screen loop where every cut lands on a drum hit, then the drop opens the stage. Self-made sample, contains flashes.","motion"),
 ("infinity","film","Infinity: one payment, two routes","A dollar coin loses a piece at every bank, then takes a shorter route and keeps nearly all of it. Concept film.","saas motion"),
 ("chorus-review","film","Chorus Review: one change, one place","Three columns of code fold into one change request, and it goes from needs review to approved. Concept film.","saas motion"),
 ("mynd","film","How a cycloidal gear works","A fast motor that cannot lift a weight, and the gear that fixes it, drawn from the real formula. Self-made mini lesson.","lessons animation motion"),
 ("doorbotics","film","Theodoor: hands full? Press.","Full hands, a closed door, one button, and it opens. Vertical concept.","shorts ads hardware"),
 ("gripskin","film","GripSkin: zip it on, zip it off","A sleeve slides over a golf grip, zips shut and comes off again on the same club. Vertical concept.","shorts ads 3d"),
 ("caddi-signature","film","Caddi Signature: the colour is the wood","Pieces of wood close into a divot tool, a trophy stacks up, and both end on the green. Vertical concept.","shorts ads 3d"),
 ("mymobivault","film","myMobiVault: who approved it?","An AI agent asks for a payment, a person presses the button on the phone case, and the proof is tied to that one request. Concept film.","hardware saas motion"),
 ("pair-with-me","film","Pair With Me: two editors, one file","Two people write in one file from two different code editors. Concept film.","saas motion"),
 ("mktk","film","One post, three ways to be found","A 15-second opening for a B2B YouTube video: a post goes out, comes back in search and lands in an AI answer. Concept for MKTK.","motion youtube"),
 ("duo-fold","film","Duo Fold: it unfolds","A folding keyboard snaps onto a phone, opens and types, then shows the pre-order goal. Vertical concept.","shorts ads hardware"),
 ("heartelligence","film","Heartelligence: a walk, a nap, a wait","A small heart monitor goes into a dog's garment, and the phone shows a reading for each moment. Vertical concept.","shorts ads hardware"),
 ("doughspy","film","DoughSPY: one night of rising","The dough doubles overnight while you sleep, and the phone says when it is ready. Vertical concept.","shorts ads hardware"),
 ("motionvox","film","MotionVox: one line, five languages","One mouth says one line in five languages, and the letters of each move in their own way. Concept film.","motion saas"),
 ("vilu","film","Vilu: the Tokyo biscuit packet","A Japanese label, one photo, the words in English and a clear answer. Vertical concept.","apps shorts ads"),
 ("lines-of-battle","film","Lines of Battle: both plans run at once","Two armies get their orders, move at the same time and collide. Drawn storyboard, not game footage.","trailers animation"),
 ("casegrid","film","CaseGrid: the answer and the process","Every card swap has a cost, until the process score lands. Vertical concept.","apps shorts saas"),
 ("free-spirit","film","31 drinks, counted in 10 seconds","Cans drop in one by one while the day counter runs to 31. Vertical concept for Free Spirit Drink Co.","ads shorts motion"),
 ("plugkit","film","PlugKit: one sentence, first post","One typed sentence, the ticks land one by one, and the post is scheduled. Vertical concept.","saas shorts ads"),
 ("beekon","film","BEEKON: the safe word","The phone is out of reach, so one normal sentence carries the safe word. Vertical concept.","shorts ads hardware"),
 ("couples-therapy","film","Couples Therapy: one round","A card turns over, both partners write, the answers match and a point is scored. Vertical concept.","ads shorts animation"),
 ("eleven-after-nine","film","A $9,000 Cayenne to the Arctic","Vertical trailer idea for a YouTube episode, drawn from its own title and chapters. Unofficial concept.","trailers shorts youtube"),
 ("nopc","film","NoPC: any screen is your screen","A hotel TV, one stick, and the whole desktop appears. Concept film.","hardware ads motion"),
 ("videodeck","film","Videodeck: presenter to finished cut","Pick a person, build the set, move the graphics and ship a vertical cut. Concept film.","saas motion"),
 ("ai-lesson-3d","film","AI lesson with a 3D interface","The camera moves to each button as it is pressed, so a viewer can repeat every step. Self-made sample, in Russian.","lessons motion saas"),
 ("sfs","site","Sydney Film School: direct your first shot","Pick a lens, light the scene and call action, all in the page. Homepage concept.","web 3d"),
 ("fairmont","site","Fairmont: a home that builds itself","Drag the house to turn it, move the slider to go back a step, change the brick. Homepage concept.","web 3d"),
 ("enchanted","site","Enchanted Adventure: park map","Tap the map and a little explorer walks there, then try the hedge maze. Concept.","web maps"),
 ("cruise","site","Cruise Whitsundays: pick your day","Choose a day out and watch the boat sail the route. Concept.","web maps"),
 ("spyre","site","SPYRE: raise the building","Scroll and the residence goes up floor by floor until last light. Concept.","web 3d"),
 ("capital","site","Capital Alliance: one window each","Scroll to switch on the windows, each one a home or a hotel room. Homepage concept.","web"),
 ("payce","site","PAYCE: 351 front doors","Every new apartment gets its own door, sorted by type with one tap. Homepage concept.","web"),
 ("hamton","site","Hamton: 20 years, one street","Two decades of projects drawn as one street you walk along. Homepage concept.","web"),
 ("billbergia","site","Billbergia homepage","Four projects open like panels, each with its own photo. Homepage concept.","web"),
 ("rose","site","Rose Group homepage","Four communities and a question that helps you choose one. Homepage concept.","web"),
 ("landream","site","Landream homepage","One harbour-side project, told with large photos and very few words. Homepage concept.","web"),
]
def as_items():
    c='concepts/'
    return [("v" if k=="film" else "p", c+s+("/film.mp4" if k=="film" else "/"), t, d, c+s+"/") for s,k,t,d,_ in SAMPLES]
def as_tags():
    return {it[1]:s[4] for it,s in zip(as_items(),SAMPLES)}
