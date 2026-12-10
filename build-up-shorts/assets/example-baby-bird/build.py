"""Never take a baby bird home before you look up: HyperFrames build (toon Three.js world + overlays + Epidemic SFX, no music).
python build.py [RW RH]   (needs video/assets/transcript.json + voiceover.wav)
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
VID = os.path.join(HERE, "video"); COMP = os.path.join(VID, "compositions"); os.makedirs(COMP, exist_ok=True)
W, H = 1080, 1920
RW, RH = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (810, 1440)

def norm(s): return re.sub(r"[^a-z0-9]", "", s.lower().replace("’", "'"))
d = json.load(open(os.path.join(VID, "assets", "transcript.json"), encoding="utf-8"))
WORDS = [dict(text=w["text"], start=float(w["start"]), end=float(w["end"])) for w in (d["words"] if isinstance(d, dict) else d) if norm(w["text"])]
FIX = {"hopes": "hops,", "peak": "peek", "spend": "spends", "cats": "Cat", "pit": "spit"}  # ASR slips
for w in WORDS:
    k = norm(w["text"])
    if k in FIX and (k != "cats" or 93 < w["start"] < 94): w["text"] = FIX[k]
NW = [norm(w["text"]) for w in WORDS]
def find(ph, after=0.0):
    toks = [norm(x) for x in ph.split() if norm(x)]
    for i in range(len(NW)):
        if WORDS[i]["start"] < after: continue
        if all(i + k < len(NW) and NW[i + k] == toks[k] for k in range(len(toks))): return i
    raise SystemExit("not found: " + ph)
def at(ph, after=0.0): return round(WORDS[find(ph, after)]["start"], 3)
END = round(WORDS[-1]["end"] + 2.2, 3)
P = dict(find="if you find", shoebox="shoebox", but0="but it wont", eat="eat a thing", crumble="crumble", bread="some bread",
  bigm="big mistake", pouch="pouch", kill1="and kill it", milk="and milk", digest="cant digest", drip="so you drip", beak="into its beak",
  wrong2="wrong again", drown="drown", shiver="shivering", wrap="so you wrap", towel="a towel", also="also wrong", overheat="overheats",
  needs="what it needs", moveaway="move away", poke="so you poke", holes="air holes", heat="heating pad", low="on low", half="one half",
  close="close the lid", warm="warm dark", dark="dark and", quiet="and quiet", wbox="thats the warm box", every10="every 10 minutes",
  lift="you lift", everytime="every time", panics="panics", peek="every peek", shut="stays shut", nowsafe="now its warm", safe="its safe",
  until="until", walk="you walk back", tree="that tree", lookup="and look up", two="two birds", screaming="screaming", bugs="of bugs",
  parents="its parents never", rescue="rescue it", kidnap="kidnapped", lookagain="look at it again", feathers="feathers", stubby="stubby",
  hops="hops", grips="grips", fledg="thats a fledgling", purpose="on purpose", fewdays="a few days", learning="learning to fly",
  feeding="keep feeding", carry="you carry", scared="scared", smell="smell you", reject="reject", myth="thats a myth",
  songbirds="most songbirds", sight="by sight", sound="by sound", setit="you set it", lowbranch="low branch", feet="from feet",
  mowers="lawnmowers", backoff="you back", stand="while you stand", wontcome="wont come", watch="you watch", window="the window",
  twoh="two hours", momlands="then mom", shoves="shoves", cat="your cat", inside="inside for", ifcat="if a cat", catches="catches",
  scratch="scratch", rescue2="wildlife rescue", sameday="same day", spit="spit", bacteria="bacteria", bare="bare and", fuzzy="fuzzy",
  eyes="eyes still", nestling="thats a nestling", cant="cant survive", putback="put it back", itsnest="in its nest", nestfell="nest fell",
  tie="tie a", basket="berry basket", holes2="holes in the bottom", lined="lined with", grass="dry grass", sametree="same tree",
  backup="backup nest", noparents="no parents", hurt="its hurt", call="call a", rehab="rehabber", three="three days", empty="is empty",
  fence="your fence", flapping="flapping", flying="flying", spring="next spring", newbaby="new baby", thistime="this time",
  leave="leave it", there="right there")
E = {k: at(v) for k, v in P.items()}
E["end"] = END

# ---------------- captions: 1-2 words, white, ~60% height
groups, cur = [], []
for k, w in enumerate(WORDS):
    cur.append(w); gap = WORDS[k+1]["start"] - w["end"] if k + 1 < len(WORDS) else 9
    if len(cur) >= 2 or re.search(r"[.?!,]$", w["text"]) or gap > 0.18: groups.append(cur); cur = []
if cur: groups.append(cur)
cap_html, cap_js = [], []
for gi, g in enumerate(groups):
    st = max(0.02, g[0]["start"] - 0.03); en = g[-1]["end"] + 0.12
    if gi + 1 < len(groups): en = min(en, groups[gi+1][0]["start"] - 0.02)
    en = max(en, st + 0.12)
    txt = " ".join(re.sub(r"[.,!?]+$", "", w["text"]) for w in g)
    cap_html.append(f'<div id="cap{gi}" class="cap" style="opacity:0">{txt}</div>')
    cap_js.append(f'tl.fromTo("#cap{gi}",{{opacity:0,scale:.86}},{{opacity:1,scale:1,duration:.08,ease:"back.out(2)"}},{st:.3f});'
                  f'tl.set("#cap{gi}",{{opacity:0,visibility:"hidden"}},{en:.3f});')
open(os.path.join(COMP, "captions.html"), "w", encoding="utf-8").write(f'''<template>
<style>
#croot {{ position:absolute; inset:0; }}
.cap {{ position:absolute; left:0; width:{W}px; top:1130px; padding:0 80px; box-sizing:border-box; text-align:center;
  font-family:'Nunito','Fredoka',sans-serif; font-weight:900; font-size:62px; line-height:1.1; color:#fff; letter-spacing:.2px;
  -webkit-text-stroke:11px #1d1a1f; paint-order:stroke fill; text-shadow:0 6px 0 rgba(29,26,31,.9); }}
</style>
<div id="croot" data-composition-id="captions" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
{chr(10).join(cap_html)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(cap_js)}
window.__timelines["captions"] = tl;
</script>
</template>
''')

# ---------------- audio: voice + Epidemic Sound SFX only (no music)
A = os.path.join(VID, "assets")
_dur = {}
def dur(f):
    if f not in _dur:
        _dur[f] = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout.strip() or 0)
    return _dur[f]
aud = []; n = [0]; missing = set()
def tr(name, start, d, vol, ms=0, fin=0, fout=0, lane=None):
    p = os.path.join(A, name) if name.startswith("voice") else os.path.join(A, "sfx", name)
    if not os.path.exists(p) or dur(p) <= 0: missing.add(name); return
    start = max(0, start); d = min(d, END - start, dur(p) - ms)
    if d <= 0.05: return
    src = ("assets/" if name.startswith("voice") else "assets/sfx/") + name
    x = (f' data-media-start="{ms:.2f}"' if ms else "") + (f' data-fade-in="{fin}"' if fin else "") + (f' data-fade-out="{fout}"' if fout else "")
    n[0] += 1
    aud.append(f'<audio id="a{n[0]}" class="clip" src="{src}" data-start="{start:.3f}" data-duration="{d:.3f}" data-track-index="{lane or 10 + n[0] % 16}" data-volume="{vol}"{x}></audio>')
e = E
tr("voiceover.wav", 0, END, 1.0, lane=9)
# ambience (outdoors louder, through-the-window quieter)
tr("amb.mp3", 0, e["but0"] + .6, .2, ms=3, fin=.2, fout=.6)
tr("amb.mp3", e["but0"], e["nowsafe"] - e["but0"] + .8, .07, ms=10, fin=.8, fout=.8)
tr("amb.mp3", e["nowsafe"] + .3, e["watch"] - e["nowsafe"] + .2, .19, ms=50, fin=1.0, fout=.8)
tr("amb.mp3", e["watch"] + .2, e["bare"] - e["watch"], .08, ms=95, fin=.6, fout=.6)
tr("amb.mp3", e["bare"] - .4, END - e["bare"] + .4, .19, ms=108, fin=.8, fout=1.2)
# opening
tr("robin.mp3", 0, 2.6, .22, ms=1.0, fout=.6)
tr("babies.mp3", .35, 1.4, .3, ms=2.0, fout=.3)
tr("whoosh.mp3", .2, 1.5, .18)
tr("pop.mp3", e["shoebox"] - .05, .5, .5)
tr("babies.mp3", e["shoebox"] + .35, .8, .25, ms=5.0, fout=.2)
tr("lidput.mp3", 2.9, .9, .35)
tr("steps.mp3", 3.0, 1.7, .3, ms=4, fin=.1, fout=.2)
tr("lidput.mp3", 4.72, .9, .4, ms=.2)
tr("babies.mp3", e["eat"] - .2, 1.0, .22, ms=8.0, fout=.2)
tr("pop2.mp3", e["eat"], .4, .35)
# bread / milk / water
tr("pop.mp3", e["crumble"], .5, .45)
tr("crumbs.mp3", e["crumble"] + .2, 1.3, .55)
tr("wrong.mp3", e["bigm"], .5, .45)
tr("whoosh2.mp3", e["bigm"] + .5, .6, .3)
tr("pop.mp3", e["milk"] - .05, .5, .45)
tr("pour.mp3", e["milk"] + .35, .8, .35, ms=1.2, fin=.05, fout=.2)
tr("wrong.mp3", e["digest"] - .05, .5, .45)
tr("pop2.mp3", e["drip"] + .05, .4, .4)
tr("drip.mp3", 13.05, .8, .6); tr("drip.mp3", 13.55, .8, .55)
tr("wrong.mp3", e["wrong2"], .5, .45)
tr("pop2.mp3", e["drown"] - .2, .4, .35)
# shiver / towel
tr("babies.mp3", e["shiver"], 1.0, .2, ms=11.0, fout=.3)
tr("towel.mp3", e["wrap"] + .1, 1.3, .5, ms=.4, fout=.3)
tr("pop.mp3", e["wrap"] + .2, .5, .4)
tr("wrong.mp3", e["also"], .5, .45)
tr("pop2.mp3", e["overheat"], .4, .35)
tr("towel.mp3", e["needs"] + .05, .8, .35, ms=3.0, fout=.3)
tr("click.mp3", e["needs"] + .6, .3, .45); tr("click.mp3", e["moveaway"], .3, .45)
# warm box build
for k, dt in enumerate([.1, .35, .6]): tr("pierce.mp3", e["poke"] + .4 + dt * .9 - .1, .5, .45 + .05 * k)
tr("whoosh2.mp3", e["heat"] - .1, .6, .35)
tr("switch.mp3", e["low"] + .05, .6, .45)
tr("pop2.mp3", e["low"] + .1, .4, .3)
tr("babies.mp3", e["half"] + .3, .8, .15, ms=14.0, fout=.2)
tr("lid.mp3", e["close"] + .45, .6, .6)
tr("click.mp3", e["warm"], .3, .45); tr("click.mp3", e["dark"], .3, .45); tr("ding.mp3", e["quiet"] + .05, .8, .35)
tr("pop.mp3", e["wbox"] + .3, .5, .55)
# every 10 minutes
tr("whoosh.mp3", e["every10"] - .2, 1.2, .2)
tr("tick.mp3", e["every10"], e["shut"] - e["every10"], .25, ms=0.5, fin=.1, fout=.3)
for L in [e["lift"], e["everytime"], e["peek"] - .25]:
    tr("lidput.mp3", L, .7, .35)
    tr("wings.mp3", L + .1, .9, .45)
    tr("babies.mp3", L + .1, .9, .35, ms=17.0, fout=.2)
    tr("lid.mp3", L + .98, .6, .45)
tr("pop2.mp3", e["peek"], .4, .4)
tr("lid.mp3", e["shut"] - .2, .6, .6)
tr("ding.mp3", e["shut"] + .1, .8, .4)
# walk out, look up, the reveal
tr("lidput.mp3", e["nowsafe"] + .1, .8, .3)
tr("steps.mp3", 42.2, 3.9, .32, ms=12, fin=.1, fout=.3)
tr("whoosh.mp3", e["lookup"] - .25, 1.4, .25)
tr("scold.mp3", e["two"] - .1, e["parents"] - e["two"] + .9, .6, ms=1.0, fin=.05, fout=.5)
tr("wings.mp3", e["screaming"], 1.2, .4)
tr("flapleaves.mp3", e["bugs"], 1.5, .3)
tr("shock.mp3", e["kidnap"] - .05, 1.3, .55)
tr("stamp.mp3", e["kidnap"] + .05, .3, .7)
# fledgling checks
tr("lidput.mp3", e["lookagain"] - .1, .8, .3)
tr("babies.mp3", e["lookagain"] + .3, 1.0, .25, ms=20.0, fout=.2)
tr("whoosh2.mp3", e["feathers"] - .4, .6, .3)
for k in ["feathers", "stubby", "hops", "grips"]: tr("click.mp3", e[k], .3, .5)
tr("pop.mp3", e["fledg"] + .25, .5, .55)
tr("babies.mp3", e["fledg"] + .7, .9, .2, ms=23.0, fout=.2)
tr("whoosh.mp3", e["purpose"] - .2, 1.3, .18)
tr("click.mp3", e["fewdays"], .3, .4); tr("click.mp3", e["feeding"] - .1, .3, .4)
# carry back, myth
tr("steps.mp3", e["carry"], 1.2, .3, ms=20, fin=.1, fout=.2)
tr("pop2.mp3", e["smell"] - .1, .4, .3)
tr("stamp.mp3", e["myth"] + .15, .3, .75)
tr("wrong.mp3", e["myth"] + .12, .5, .35)
tr("whoosh.mp3", e["songbirds"] - .25, 1.3, .18)
tr("pop2.mp3", e["songbirds"] + .6, .4, .3)
tr("ding.mp3", e["sight"], .8, .3); tr("ding.mp3", e["sound"], .8, .35)
tr("robin.mp3", e["sound"] + .1, 1.6, .3, ms=6.0, fout=.4)
# bush
tr("rustle.mp3", e["setit"] + .5, 1.4, .45, ms=1.0, fout=.3)
tr("babies.mp3", e["bush"] if "bush" in e else e["lowbranch"] + 1.0, .8, .2, ms=25.0, fout=.2)
tr("wrong.mp3", e["feet"] + .05, .5, .35)
tr("wrong.mp3", e["mowers"] + .1, .5, .4)
tr("steps.mp3", e["backoff"], 1.8, .3, ms=26, fin=.1, fout=.2)
tr("scold.mp3", e["stand"] + .2, 1.6, .3, ms=12.0, fin=.1, fout=.4)
tr("wrong.mp3", e["wontcome"] - .1, .5, .3)
tr("steps.mp3", e["watch"] - .4, 1.7, .25, ms=30, fin=.1, fout=.2)
tr("whoosh.mp3", e["watch"] - .2, 1.5, .2)
tr("tick.mp3", e["twoh"] - .5, 2.0, .3, ms=3.0, fout=.4)
tr("pop.mp3", e["twoh"] - .5, .5, .4)
# feeding, cat
tr("flypast.mp3", e["momlands"] + .1, 1.3, .45)
tr("flapleaves.mp3", e["momlands"] + .75, 1.0, .35, ms=.3)
tr("babies.mp3", e["momlands"] + .9, 1.8, .4, ms=2.5, fout=.3)
tr("ding.mp3", e["shoves"] + .35, .8, .35)
tr("pop.mp3", e["cat"] + .15, .5, .45)
tr("meow.mp3", e["cat"] + .3, 1.2, .5, fout=.3)
tr("pop2.mp3", e["cat"] + .25, .4, .3)
tr("ding.mp3", e["inside"] + .15, .8, .3)
tr("whoosh2.mp3", e["ifcat"] - .05, .6, .35)
for k in ["catches", "scratch", "sameday", "spit"]: tr("click.mp3", e[k], .3, .45)
tr("wrong.mp3", e["sameday"] + .05, .5, .3)
# nestling, nest, basket
tr("whoosh.mp3", e["bare"] - .8, 1.5, .25)
tr("pop.mp3", e["bare"] - .1, .5, .5)
tr("babies.mp3", e["bare"] + .3, 2.0, .3, ms=6.0, fout=.4)
tr("pop.mp3", e["nestling"] + .2, .5, .55)
tr("whoosh2.mp3", e["cant"] - .1, .6, .3)
tr("whoosh.mp3", e["putback"] + .1, 1.0, .25)
tr("ding.mp3", e["itsnest"] + .25, .8, .35)
tr("babies.mp3", e["itsnest"] + .2, 1.2, .25, ms=13.0, fout=.3)
tr("slide.mp3", e["nestfell"] - .25, 1.0, .3)
tr("nestfall.mp3", e["nestfell"] + .35, 1.2, .5)
tr("snip.mp3", e["tie"] + .1, 1.0, .4)
tr("pop.mp3", e["basket"], .5, .45)
tr("pierce.mp3", e["holes2"] + .1, .5, .3)
tr("rustle.mp3", e["grass"] - .1, 1.1, .35, ms=4.0, fout=.3)
tr("whoosh.mp3", e["sametree"] - .3, 1.0, .18)
tr("pop.mp3", e["backup"] + .2, .5, .55)
tr("whoosh2.mp3", e["noparents"] - .1, .6, .3)
tr("click.mp3", e["noparents"] + .1, .3, .4); tr("click.mp3", e["hurt"], .3, .4)
tr("phone.mp3", e["call"], 1.3, .35); tr("phone.mp3", e["call"] + 1.4, 1.3, .3)
# time skip + flight
tr("rewind.mp3", e["three"] - .2, 2.0, .35)
tr("tick.mp3", e["three"], 1.6, .25, ms=5.0, fout=.4)
tr("pop.mp3", e["fence"] - .15, .5, .4)
tr("babies.mp3", e["fence"] + .1, 1.0, .25, ms=9.0, fout=.2)
tr("wings.mp3", e["flapping"], 1.3, .5)
tr("flypast.mp3", e["flying"] - .05, 2.2, .55)
tr("babies.mp3", e["flying"] + .3, 1.2, .25, ms=15.5, fout=.4)
# next spring, the loop
tr("rewind.mp3", e["spring"] - .25, 2.0, .3)
tr("robin.mp3", e["spring"], 4.0, .28, ms=10.0, fin=.4, fout=1.0)
tr("pop.mp3", e["newbaby"], .5, .5)
tr("babies.mp3", e["newbaby"] + .2, 1.3, .3, ms=18.0, fout=.3)
tr("steps.mp3", e["spring"] + .9, END - e["spring"] - .9, .28, ms=36, fin=.4, fout=.8)
tr("ding.mp3", e["leave"] + .1, .8, .45)
tr("whoosh.mp3", e["thistime"] - .3, 1.6, .22)

# ---------------- page
DATA = json.dumps(dict(E=E, end=END))
html = open(os.path.join(HERE, "scene_template.html"), encoding="utf-8").read()
html = html.replace("__END__", f"{END:.3f}").replace("__DATA__", DATA).replace("__AUDIO__", "\n".join(aud)).replace("__RW__", str(RW)).replace("__RH__", str(RH))
open(os.path.join(VID, "index.html"), "w", encoding="utf-8").write(html)
print(f"built {END:.1f}s, {len(groups)} caption groups, {len(aud)} audio clips, 3D {RW}x{RH}")
if missing: print("MISSING SFX:", sorted(missing))
