"""Builds the page on which the owner picks. Films, sounds, pictures and small web pages.
  python -I tools/pick_page.py spec.json -o page [--seed 7] [--keep-order]
Writes page/index.html with neutral file names, and page.order.json BESIDE the folder: the key to the numbers. Never put the key online.
spec.json, paths relative to it:
{"title": "...", "lead": "...", "note": "what is a stand-in, what nobody checked",
 "groups": [{"name": "Slam", "text": "what happens",
   "options": [{"file": "a/slam.mp4", "id": "designer A", "poster": "a/slam.jpg", "idea": "...", "weak": "..."}, ...]}]}
Two or more options: he chooses a winner and a second. One option: yes or no; add "today": "old/slam.mp4" for a switch to what the game has now.
Several pictures or films in one option: "file": ["a.png", "b.png"]. Needs only Python."""
import argparse
import html
import json
import pathlib
import random
import shutil
import sys

KIND = {".mp4": "video", ".webm": "video", ".wav": "audio", ".mp3": "audio", ".ogg": "audio", ".m4a": "audio",
        ".png": "img", ".jpg": "img", ".jpeg": "img", ".webp": "img", ".gif": "img", ".svg": "img", ".html": "frame"}

PAGE = r"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>@TITLE@</title><style>
:root{--page:#e9e7f1;--ink:#1d1a35;--soft:#54506f;--line:#aaa4c4;--on:#1d1a35;--onink:#fff;--hot:#b3260e}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--page:#15132a;--ink:#f0eefb;--soft:#b3aecd;--line:#5a5480;--on:#f0eefb;--onink:#15132a;--hot:#ff8a5c;color-scheme:dark}}
:root[data-theme=dark]{--page:#15132a;--ink:#f0eefb;--soft:#b3aecd;--line:#5a5480;--on:#f0eefb;--onink:#15132a;--hot:#ff8a5c;color-scheme:dark}
*{box-sizing:border-box}[hidden]{display:none!important}body{margin:0;background:var(--page);color:var(--ink);font:400 16.5px/1.5 system-ui,sans-serif}main{max-width:1180px;margin:0 auto;padding:28px 24px 60px}
h1,h2,h3{line-height:1.1;margin:0;letter-spacing:-.01em}h1{font-size:clamp(30px,4.4vw,46px)}h2{font-size:28px}h3{font-size:19px}p{margin:0;max-width:66ch}.soft{color:var(--soft)}h1+p,p+p{margin-top:10px}section{margin-top:44px}section>p{margin-top:6px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,430px),1fr));gap:26px 22px;margin-top:16px}.one{grid-template-columns:minmax(0,900px)}.card{display:grid;gap:8px;align-content:start;min-width:0}
video,img,iframe{width:100%;display:block;background:#14112a;border:0}video,iframe{aspect-ratio:16/9}img{height:auto}audio{width:100%}
button,textarea,input{font:inherit;color:inherit}button{cursor:pointer;background:none;border:2px solid var(--line);padding:8px 14px;min-height:44px;flex:1 1 auto}button[aria-pressed=true]{background:var(--on);color:var(--onink);border-color:var(--on)}button:hover{border-color:var(--ink)}:focus-visible{outline:3px solid var(--hot);outline-offset:2px}
.row{display:flex;flex-wrap:wrap;gap:8px}.none{margin-top:16px}.none button{flex:0 1 auto}textarea,input{width:100%;background:transparent;border:2px solid var(--line);padding:10px 12px;margin-top:8px}textarea{min-height:80px}#copy{background:var(--on);color:var(--onink);border-color:var(--on);font-weight:700;margin-top:12px}#out{overflow-wrap:anywhere;margin-top:12px}
@media(max-width:700px){main{padding:20px 14px 50px}}@media (prefers-reduced-motion:no-preference){button{transition:background .12s}}
</style></head><body><main><h1>@TITLE@</h1><p>@LEAD@</p><p class="soft">@NOTE@</p><div id="all"></div>
<section><h2>Your answer</h2><label for="more">Anything to add? For example: "Slam 3, but with the landing from 1"</label><textarea id="more"></textarea><p id="out" class="soft" aria-live="polite"></p><button id="copy">Copy my answer</button></section></main>
<script>const TITLE=@JTITLE@,KEY=@JKEY@,D=@DATA@;
const $=q=>document.querySelector(q),el=(t,p={},...k)=>{const e=Object.assign(document.createElement(t),p);e.append(...k.filter(Boolean));return e};
let S={};try{S=JSON.parse(localStorage.getItem(KEY))||{}}catch{}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(S))}catch{}tell()};
const media=[],show=f=>{if(f.kind==='img')return el('img',{src:f.src,alt:'',loading:'lazy'});if(f.kind==='frame')return el('iframe',{src:f.src,loading:'lazy',title:'A version to try'});const m=el(f.kind,{controls:true,preload:'metadata',src:f.src,playsInline:true});if(f.poster)m.poster=f.poster;m.onplay=()=>media.forEach(o=>o!==m&&o.pause());media.push(m);return m};
const press=(b,v)=>b.setAttribute('aria-pressed',v),half=ms=>{const v=ms.filter(m=>m.tagName==='VIDEO');if(!v.length)return null;const b=el('button',{textContent:'Half speed'});press(b,false);b.onclick=()=>{const h=v[0].playbackRate===1;v.forEach(m=>{m.playbackRate=m.defaultPlaybackRate=h?.5:1});press(b,h);v[0].currentTime=0;v[0].play()};return b};
D.forEach(g=>{const s=S[g.id]=S[g.id]||{},yes=g.options.length===1,grid=el('div',{className:'grid'+(yes?' one':'')}),paint=[];
 const why=el('input',{placeholder:yes?'What is wrong with it?':'What did you like or miss? (you can leave this empty)',value:s.why||''});why.setAttribute('aria-label',g.name+': a note');why.oninput=()=>{s.why=why.value;save()};
 g.options.forEach((o,i)=>{const ms=o.files.map(show),n=i+1,row=el('div',{className:'row'});let sw=null;
  if(yes){const y=el('button',{textContent:'Yes'}),no=el('button',{textContent:'No'});[[y,'yes'],[no,'no']].forEach(([b,v])=>b.onclick=()=>{s.pick=s.pick===v?null:v;all();save()});paint.push(()=>{press(y,s.pick==='yes');press(no,s.pick==='no');why.hidden=s.pick!=='no'});row.append(y,no);
   if(o.today){const a=el('button',{textContent:'New'}),b=el('button',{textContent:'In the game today'}),m=ms[0],set=t=>{const r=m.playbackRate;m.src=t?o.today.src:o.files[0].src;if(m.play){m.playbackRate=m.defaultPlaybackRate=r||1;m.play()}press(a,!t);press(b,t)};press(a,true);press(b,false);a.onclick=()=>set(false);b.onclick=()=>set(true);sw=el('div',{className:'row'},a,b)}}
  else{const w=el('button',{textContent:'Winner'}),t=el('button',{textContent:'Second'});w.onclick=()=>{s.pick=s.pick===n?null:n;if(s.second===n)s.second=null;all();save()};t.onclick=()=>{s.second=s.second===n?null:n;if(s.pick===n)s.pick=null;if(s.pick==='none')s.pick=null;all();save()};paint.push(()=>{press(w,s.pick===n);press(t,s.second===n)});row.append(w,t)}
  const h=half(ms);if(h)row.append(h);let more=null;const text=[o.idea,o.weak&&'Weakest point: '+o.weak].filter(Boolean);
  if(text.length){const box=el('div',{hidden:true},...text.map(t=>el('p',{textContent:t}))),b=el('button',{textContent:'The idea'});press(b,false);b.onclick=()=>{box.hidden=!box.hidden;press(b,!box.hidden)};row.append(b);more=box}
  grid.append(el('div',{className:'card'},yes?null:el('h3',{textContent:'Number '+n}),...ms,sw,row,more))});
 const sec=el('section',{},el('h2',{textContent:g.name}),g.text&&el('p',{textContent:g.text}),grid);
 if(!yes){const b=el('button',{textContent:'None of these'});b.onclick=()=>{s.pick=s.pick==='none'?null:'none';if(s.pick)s.second=null;all();save()};paint.push(()=>press(b,s.pick==='none'));sec.append(el('div',{className:'none'},b))}
 sec.append(why);const all=()=>paint.forEach(f=>f());all();$('#all').append(sec)});
const answer=()=>{const L=D.map(g=>{const s=S[g.id]||{},w=(s.why||'').trim();let a=s.pick==null?'not answered':s.pick==='none'?'none of these':''+s.pick;if(typeof s.pick==='number')a='winner '+a;if(s.second)a+=(s.pick==null?', but':',')+' second '+s.second;return g.name+': '+a+(w&&!(g.options.length===1&&s.pick!=='no')?' ('+w+')':'')});return TITLE+'. '+L.join('. ')+'.'+(S.more?' '+S.more.trim():'')};
const tell=()=>{$('#out').textContent=answer()};const m=$('#more');m.value=S.more||'';m.oninput=()=>{S.more=m.value;save()};tell();
$('#copy').onclick=async()=>{const t=answer();let ok=false;try{await navigator.clipboard.writeText(t);ok=true}catch{const r=document.createRange();r.selectNodeContents($('#out'));const q=getSelection();q.removeAllRanges();q.addRange(r);try{ok=document.execCommand('copy')}catch{}}$('#copy').textContent=ok?'Copied':'Select the text above and copy it';setTimeout(()=>$('#copy').textContent='Copy my answer',2500)};
</script></body></html>"""


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("spec")
    p.add_argument("-o", "--out", required=True)
    p.add_argument("--seed", type=int, help="the same shuffle again")
    p.add_argument("--keep-order", action="store_true", help="only for old against new, never for a tournament")
    a = p.parse_args()
    spec_path, out = pathlib.Path(a.spec).resolve(), pathlib.Path(a.out).resolve()
    spec, dice = json.loads(spec_path.read_text(encoding="utf-8")), random.Random(a.seed)
    if out.exists() and any(out.iterdir()):
        sys.exit(f"{out} is not empty. Take a new folder, so that no old file stays on the page.")
    if not spec.get("title") or not spec.get("groups"):
        sys.exit("the spec needs a title and groups")
    names = [g.get("name") for g in spec["groups"]]
    if None in names or len(set(names)) != len(names):
        sys.exit("every group needs a name of its own")
    todo, data, key, size = [], [], {}, 0

    def take(f, new):
        src = (spec_path.parent / f).resolve()
        if not src.is_file():
            sys.exit(f"missing file: {src}")
        kind = KIND.get(src.suffix.lower())
        if not kind:
            sys.exit(f"{src.name}: this kind of file cannot be shown")
        todo.append((src, new + src.suffix.lower()))
        return dict(kind=kind, src=new + src.suffix.lower())

    for gi, g in enumerate(spec["groups"], 1):
        opts = list(g.get("options") or [])
        if not opts:
            sys.exit(f"{g['name']}: no options")
        if not a.keep_order:
            dice.shuffle(opts)
        shown = []
        for oi, o in enumerate(opts, 1):
            files = o["file"] if isinstance(o["file"], list) else [o["file"]]
            item = dict(files=[take(f, f"g{gi}_{oi}" + (f"_{k}" if k > 1 else "")) for k, f in enumerate(files, 1)], idea=o.get("idea", ""), weak=o.get("weak", ""))
            if o.get("poster"):
                item["files"][0]["poster"] = take(o["poster"], f"g{gi}_{oi}_p")["src"]
            if o.get("today"):
                if len(opts) > 1:
                    sys.exit(f"{g['name']}: 'today' is only for a yes or no with one option")
                item["today"] = take(o["today"], f"g{gi}_{oi}_t")
            shown.append(item)
        data.append(dict(id=f"g{gi}", name=g["name"], text=g.get("text", ""), options=shown))
        key[g["name"]] = {str(i): dict(id=o.get("id", ""), file=o["file"]) for i, o in enumerate(opts, 1)}
    out.mkdir(parents=True, exist_ok=True)
    for src, new in todo:
        shutil.copyfile(src, out / new)
        size += src.stat().st_size
    safe = lambda v: json.dumps(v, ensure_ascii=False).replace("<", "\\u003c")
    page = PAGE
    parts = {"@TITLE@": html.escape(spec["title"]), "@LEAD@": html.escape(spec.get("lead", "")), "@NOTE@": html.escape(spec.get("note", "")),
             "@JTITLE@": safe(spec["title"]), "@JKEY@": safe("pick-" + spec["title"] + "-" + str(dice.randrange(10**9))), "@DATA@": safe(data)}
    for k, v in parts.items():
        page = v.join(page.split(k)) if k != "@DATA@" else page
    page = page.replace("@DATA@", parts["@DATA@"], 1)
    (out / "index.html").write_text(page, encoding="utf-8")
    order = out.parent / (out.name + ".order.json")
    order.write_text(json.dumps(key, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"{out / 'index.html'}: {len(data)} groups, {len(todo)} files, {size / 1e6:.1f} MB")
    print(f"the key to the numbers: {order}. Keep it off the page.")
    if spec.get("note", "") == "":
        print("NOTE: no 'note'. Say what is a stand-in and what nobody has checked.")
    if a.keep_order and any(len(g["options"]) > 1 for g in data):
        print("NOTE: not shuffled. The first one wins far too often.")
    big = [new for src, new in todo if src.stat().st_size > 30e6]
    if big:
        print("NOTE: over 30 MB, may be too large to put online:", ", ".join(big))


if __name__ == "__main__":
    main()
