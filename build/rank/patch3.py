import json,re
import os; S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
R=json.load(open(S+'rank/R.json')); RPHall=json.load(open(S+'rank/RPH.json'))

import unicodedata
nz=lambda t:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode().lower())
ALIAS={'PdM':'Parfums de Marly','PDM':'Parfums de Marly','YSL':'Yves Saint Laurent','Armani':'Giorgio Armani','JPG':'Jean Paul Gaultier','Jo Malone':'Jo Malone London','Tiffany':'Tiffany & Co.','Hugo Boss':'Hugo Boss','Boss':'Hugo Boss','Paco Rabanne':'Rabanne'}
DBR=sorted({x['b'] for x in R if x['k']=='d'}|set(ALIAS),key=len,reverse=True)
DIDX={}
for x in R:
    if x['k']=='d': DIDX.setdefault((x['b'],nz(x['n'])),[]).append(x)
CCW={'eaudeparfum':'EDP','edp':'EDP','eaudetoilette':'EDT','edt':'EDT','parfum':'Parfum','extrait':'Extrait'}
def orig_img(o):
    for br in DBR:
        if o.startswith(br+' '):
            b2=ALIAS.get(br,br);rest=re.sub(r'\s*\(.*?\)$','',o[len(br)+1:])
            m=re.search(r' (Eau de Parfum|EDP|Eau de Toilette|EDT)$',rest);want=CCW.get(nz(m.group(1))) if m else None
            for cand in (rest,re.sub(r' (Eau de Parfum|EDP|Eau de Toilette|EDT)$','',rest)):
                L=[x for x in DIDX.get((b2,nz(cand)),[]) if x.get('img')]
                if not L: continue
                if want and any(x.get('cc')==want for x in L): L=[x for x in L if x.get('cc')==want]
                return max(L,key=lambda x:x['c'])['img']
    return None
TSV={}
for l in open(S+'dupes.tsv',encoding='utf-8'):
    if l.startswith('#') or '\t' not in l: continue
    h,n,o,*_=l.rstrip('\n').split('\t'); TSV[(h,nz(n))]=o.strip()

WARM={'amber','vanilla','gourmand','sweet','oud','leather','tobacco','incense','smoky','coffee','boozy','warm spicy','spicy','balsamic','animalic','honey','chocolate','caramel','oriental','cinnamon','resinous'}
FRESH={'citrus','aquatic','marine','green','fresh','aromatic','fresh spicy','ozonic','fougere','fougère','herbal','lavender','mint','salty','metallic'}
def tagify(a,v):
    acc=[t.strip() for t in a.split(',') if t.strip()][:3]
    lab=' · '.join(t[:1].upper()+t[1:] for t in acc)
    w=sum(t.lower() in WARM for t in acc[:2]); fr=sum(t.lower() in FRESH for t in acc[:2])
    eS,eD=('Autumn · Winter','Evening') if w>fr else ('Spring · Summer','Day') if fr>w else ('All year','Day or evening')
    wi,sp,su,fa,dy,ni=v
    est=not any(v[:4]) or not any(v[4:])
    if any(v[:4]):
        S=[('Spring',sp),('Summer',su),('Autumn',fa),('Winter',wi)]
        top=max(x for _,x in S)
        keep=[n for n,x in S if x>=0.7*top]
        seas='All year' if len(keep)==4 else ' · '.join(keep)
    else: seas=eS
    if any(v[4:]): tod='Day' if dy>=ni+15 else 'Evening' if ni>=dy+15 else 'Day or evening'
    else: tod=eD
    return dict(a=lab,s=seas,d=tod,es=0 if any(v[:4]) else 1,ed=0 if any(v[4:]) else 1)
TAGS={}
REV={}
try:
    for l in open(S+'tags.tsv',encoding='utf-8'):
        if l.startswith('#') or l.startswith('house\t') or not l.strip(): continue
        f=l.rstrip('\n').split('\t')
        if len(f)<9 or f[2].strip() in ('','?'): continue
        v=[int(x) if x.strip().isdigit() else 0 for x in f[3:9]]
        TAGS[(f[0],nz(f[1]))]=tagify(f[2],v)
except FileNotFoundError: pass
NOTES={
 'ysl':"<b>Unisex scents:</b> Tuxedo and Babycat are from YSL's unisex Le Vestiaire range, so they appear on both tabs.",
 'jc':"<b>Women-focused:</b> Jimmy Choo's range leans women's, so the men's list is short.",
 'armani':"<b>Short list:</b> only Armani's 20 most popular scents could be read from Parfumo. Acqua di Giò Profumo has been replaced by Acqua di Giò Parfum, so it may be hard to find.",
 'lv':"<b>Mostly unisex:</b> Louis Vuitton markets most of its range to everyone, so the two tabs overlap a lot. Prices are high, around twice Tom Ford Private Blend.",
 'dior':"<b>Gaps:</b> Parfumo's 40 most popular Dior list didn't include Sauvage Parfum or Dior Homme (2020), so they're missing here. Search for them and use Look up.",
 'tiffany':"<b>Women-focused:</b> Tiffany has only two men's scents with enough ratings. The 1989 Tiffany for Men Cologne rates well but is an old release and may be hard to find.",
 'rl':"<b>Short list:</b> only Ralph Lauren's 20 most popular scents could be read from Parfumo, and three of them are women's.",
 'montblanc':"<b>Short list:</b> only Montblanc's 20 most popular scents could be read from Parfumo, three of them women's plus the unisex Patchouli Ink.",
 'rabanne':"<b>Weak scorers included:</b> Rabanne's lower-rated scents, such as Phantom and Lady Million, sit near the bottom of the lists.",
 'gb':"<b>All unisex:</b> the whole range is unisex, so both tabs show the same list. About 20% concentration and tested in very humid conditions.",
 'tommy':"<b>Low scores:</b> Freedom (3.9) and several others sit at the bottom. Many Tommy scents have under 50 ratings.",
 'xerjoff':"<b>Unisex house:</b> Xerjoff makes almost no gendered scents, so both tabs show nearly the same list.",
 'azzaro':"<b>Men-focused:</b> Eau Belle is the only women's Azzaro among its 20 most popular, so the women's tab is mostly unisex or short.",
 'tomford':"<b>Mostly unisex:</b> Tom Ford's Private Blend range is unisex, so the two tabs overlap a lot.",
 'versace':"<b>Short list:</b> only Versace's 20 most popular scents could be read from Parfumo.",
 'zara':"<b>Unconfirmed labels:</b> Zara sells some scents in both its men's and women's sections, so several are marked 'gender not confirmed' and appear on the men's tab.",
 'creed':"<b>Women's tab:</b> Creed's women's scents rate well below its men's and unisex ones, so unisex Creeds lead that tab.",
 'jomalone':"<b>Layering house:</b> Jo Malone is officially unisex. The women's labels for its florals come from Fragrantica. Expect 3 to 5 hours from the Colognes.",
 'lelabo':"<b>All unisex:</b> every Le Labo scent is unisex, so both tabs show the same list. Santal 33 is the famous one but rates only 7.3.",
 'burberry':"<b>Women-focused:</b> most of Burberry's popular range is women's. The men's tab has the Hero, London and Mr. Burberry lines; the weakest are Brit Rhythm for Him (6.3) and Weekend for Men (6.5).",'prada':None,
 'rayhaan':"<b>Women's tab:</b> Rayhaan makes almost no women's-labelled scents. Divine is the only one with enough ratings, so the rest of that tab is unisex.",
 'lattafa':"<b>Partial list:</b> only Lattafa's 40 most popular scents could be read from Parfumo. Few are labelled women's, so unisex scents make up most of the women's tab.",
 'hawas':"<b>Heads up:</b> Hawas is a Rasasi line, not a separate brand. Hawas for Her's 8.4 comes from just 34 ratings.",
 'armaf':"<b>Women's line:</b> only three women's Armaf scents have enough ratings, so the rest of the women's tab is unisex.",
 'arabiyat':"<b>Few rated scents:</b> most Arabiyat Prestige scents have under 50 ratings on Parfumo, so only these are ranked.",
 'fw':"<b>Same family:</b> French Avenue is a Fragrance World label and has its own row. Few Fragrance World scents are labelled women's or unisex, so the women's tab is short.",
}
CSS='''
.filters{margin:14px 0 18px;padding:14px;border:1px solid var(--line);border-radius:14px;background:var(--surface)}
.fhead{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:8px}
.ftitle{font-weight:700;font-size:15px}
.fgroup{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin:8px 0}
.flabel{font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);min-width:58px}
.fchip{font:inherit;font-size:13px;padding:6px 12px;border-radius:999px;border:1px solid var(--line);background:transparent;color:var(--ink);cursor:pointer;min-height:34px}
.fchip:hover{border-color:var(--accent)}
.fchip[aria-pressed="true"]{background:var(--accent);border-color:var(--accent);color:var(--bg)}
.fchip:focus-visible,.fclear:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.fclear{font:inherit;font-size:13px;font-weight:600;padding:6px 12px;border-radius:999px;border:1px solid var(--accent);background:transparent;color:var(--accent);cursor:pointer}
.fcount{margin:8px 0 2px;font-weight:600;font-size:14px}
.fnote{margin:6px 0 0;font-size:12px;color:var(--muted)}
.tags{display:flex;flex-wrap:wrap;gap:6px;margin:4px 0 6px}
.tags span{font-size:12px;line-height:1.2;padding:3px 8px;border-radius:999px;border:1px solid var(--line);color:var(--ink);background:var(--surface)}
.tags .tg-a{font-weight:600}
.tags .tg-s::before{content:'◐ ';opacity:.6}
.tags .tg-d::before{content:'◷ ';opacity:.6}
.tags span.est{border-style:dashed;color:var(--muted)}
.tags span.est::after{content:' (est.)';opacity:.8}
.dupes{font-size:13.5px;color:var(--muted);margin:4px 0 6px}
.dupes .dl{font-weight:600;color:var(--ink)}
.dupes ul{list-style:none;margin:4px 0 0;padding:0;display:grid;gap:4px}
.dupes li{display:flex;align-items:center;gap:8px}
.dupes img{width:32px;height:32px;object-fit:contain;background:#fff;border-radius:6px;padding:2px;flex:none}
.dupes b{color:var(--ink)}
.dupes a{font-size:12.5px;font-weight:600;color:var(--accent);text-decoration:none;white-space:nowrap}
.dupes a:hover{text-decoration:underline}
.dupe{display:flex;align-items:center;gap:8px;font-size:13.5px;color:var(--muted)}
.dupe img{width:36px;height:36px;object-fit:contain;background:#fff;border-radius:6px;padding:2px;flex:none}
.dupe b{color:var(--ink)}
.dupe a{font-size:12.5px;font-weight:600;color:var(--accent);text-decoration:none;white-space:nowrap}
.dupe a:hover{text-decoration:underline}
.totop{align-self:flex-end;font:inherit;font-size:13px;font-weight:600;color:var(--accent);background:transparent;border:1px solid var(--line);border-radius:999px;padding:6px 14px;cursor:pointer}
.totop:hover{border-color:var(--accent)}
.totop.fab{position:fixed;right:16px;bottom:16px;right:max(16px,env(safe-area-inset-right));bottom:max(16px,env(safe-area-inset-bottom));z-index:9999;background:var(--accent);color:var(--bg,#fff);border-color:var(--accent);box-shadow:0 4px 14px rgba(0,0,0,.18);padding:10px 16px;font-size:14px;opacity:0;transform:translateY(12px);pointer-events:none;transition:opacity .2s,transform .2s}
body{padding-bottom:64px}
.totop.fab.show{opacity:1;transform:none;pointer-events:auto}
@media (prefers-reduced-motion: reduce){.totop.fab{transition:none}}
.rlist{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:10px}
.ritem{display:grid;grid-template-columns:72px 1fr;gap:12px;background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:12px}
.rpic{display:flex;flex-direction:column;align-items:center;gap:6px}
.rnum{font-family:var(--mono);font-size:12px;color:var(--muted)}
.rimg{width:72px;height:72px;object-fit:contain;background:#fff;border-radius:10px;padding:3px;display:block}
.rpic svg{width:44px}
.rbody{min-width:0;display:flex;flex-direction:column;gap:6px}
.rname{font-family:var(--display);font-size:19px;font-weight:700;line-height:1.2;margin:0}
.rmeta{font-family:var(--mono);font-size:11.5px;color:var(--muted)}
.rrow{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.updated{font-family:var(--mono);font-size:11.5px;color:var(--muted);margin:0}
.updated b{color:var(--ink);font-weight:600}
.lookup{display:flex;flex-direction:column;gap:10px}
.lookup[hidden]{display:none}
.lkrow{display:flex;flex-wrap:wrap;align-items:center;gap:8px;font-size:13.5px;color:var(--muted)}
.lkbtn{font:inherit;font-size:13.5px;font-weight:600;color:var(--bg);background:var(--accent);border:0;border-radius:999px;padding:7px 16px;cursor:pointer}
.lkbtn:disabled{opacity:.6;cursor:default}
.lkout{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:16px;display:flex;flex-direction:column;gap:8px}
.lkout[hidden]{display:none}
.lkout h3{font-family:var(--display);font-size:22px;margin:0;line-height:1.2}
.lkout .lklabel{font-family:var(--mono);font-size:11px;text-transform:uppercase;letter-spacing:.07em;color:var(--muted)}
.lkout p{margin:0;font-size:14px}
.lkout .warn{font-size:12.5px;color:var(--muted);font-style:italic}
.lklinks{display:flex;flex-wrap:wrap;gap:6px}
.lklinks a{font-size:12.5px;font-weight:600;text-decoration:none;color:var(--ink);border:1px solid var(--line);border-radius:999px;padding:4px 12px}
.lklinks a:hover{border-color:var(--accent);color:var(--accent)}
'''
RENDER=r'''function render(){
  const q=query.trim().toLowerCase();let shown=0;const filt=FT.size+FS.size+FD.size>0;let nmatch=0;
  el.innerHTML=B.map(b=>{
    const all=houseRows(b);
    const rows=all.map((x,i)=>({x,i})).filter(({x})=>!q||(b.name+" "+x.n+" "+(x.du||"")+" "+(x.dp?x.dp.map(d=>d.n+" "+d.b).join(" "):"")+" "+(x.t?x.t.a+" "+x.t.s+" "+x.t.d:"")+" "+(x.f?x.f.notes.join(" ")+" "+(x.f.insp||"")+" "+x.f.s:"")).toLowerCase().includes(q)).filter(({x})=>passF(x));nmatch+=rows.length;
    if(!rows.length&&(q||filt||!b.note))return"";shown++;
    const open=!!q||filt||openSet.has(b.id);const tab=G==="men"?"men's":"women's";
    return `<section class="brand${open?" open":""}" id="${b.id}">
    <button class="brand-head" aria-expanded="${open}" aria-controls="p-${b.id}" data-id="${b.id}">
      <span class="bname">${esc(b.name)}<span class="tag">${esc(b.tag)}</span></span>
      <span class="bmeta">${all.length?`No. 1 ${tab}: <b>${esc(all[0].n)}</b> · ${all.length} ranked${q||filt?` · ${rows.length} match`:""}`:`No ${tab} scents with reliable data`}</span>
      <span class="chev" aria-hidden="true"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="m6 9 6 6 6-6"/></svg></span>
    </button>
    <div class="panel" id="p-${b.id}" ${open?"":"hidden"}>
      ${b.note?`<p class="note">${b.note}</p>`:""}
      ${rows.length?`<ol class="rlist">${rows.map(({x,i})=>rowHTML(b,x,i)).join("")}</ol>`:""}
      <div class="sources">Sources: ${b.src.map(s=>`<a href="${s[1]}" target="_blank" rel="noopener">${esc(s[0])}</a>`).join("")}</div>
      <button class="totop" type="button">↑ Back to top</button>
    </div></section>`}).join("");
  document.getElementById("empty").hidden=shown>0;
  const fc=document.getElementById("fcount");if(fc){fc.hidden=!filt;fc.textContent=filt?`${nmatch} scent${nmatch===1?"":"s"} in ${shown} house${shown===1?"":"s"} match`:"";}
  const fx=document.getElementById("fclear");if(fx)fx.hidden=!filt;
  updateLookup(q,shown);
}'''
JS=r'''
const FAM={"Citrus":["citrus"],"Fresh":["fresh","green","ozonic","aldehydic","soapy","metallic"],"Aquatic":["aquatic","marine","salty"],"Aromatic":["aromatic","lavender","herbal","anise","fougere","fougère"],"Fruity":["fruity","tropical","cherry","coconut"],"Floral":["floral","white floral","rose","iris","tuberose","yellow floral","violet"],"Spicy":["spicy","fresh spicy","warm spicy","soft spicy","cinnamon"],"Sweet & gourmand":["sweet","vanilla","gourmand","caramel","almond","honey","cacao","coffee","nutty","lactonic","creamy","chocolate"],"Woody":["woody","patchouli","earthy","mossy","chypre"],"Amber":["amber","oriental","balsamic","resinous"],"Oud":["oud"],"Leather & smoky":["leather","leathery","smoky","tobacco","animalic","whiskey","rum","incense"],"Musky & powdery":["musky","musk","powdery"]};
const A2F={};for(const k in FAM)for(const a of FAM[k])A2F[a]=k;
const FT=new Set(),FS=new Set(),FD=new Set();
function passF(x){
  if(!(FT.size||FS.size||FD.size))return true;
  if(!x.t)return false;
  if(FT.size){const fam=new Set(x.t.a.split(" · ").map(a=>A2F[a.toLowerCase()]).filter(Boolean));if(![...FT].some(f=>fam.has(f)))return false}
  if(FS.size){if(x.t.s!=="All year"&&![...FS].some(v=>x.t.s.includes(v)))return false}
  if(FD.size){if(x.t.d!=="Day or evening"&&!FD.has(x.t.d))return false}
  return true;
}
(function(){const box=document.getElementById("filters");if(!box||box.dataset.ready)return;box.dataset.ready="1";
  const grp=(label,key,vals)=>`<div class="fgroup" role="group" aria-label="${label}"><span class="flabel">${label}</span>${vals.map(v=>`<button type="button" class="fchip" data-k="${key}" data-v="${esc(v)}" aria-pressed="false">${esc(v)}</button>`).join("")}</div>`;
  box.innerHTML=`<div class="fhead"><span class="ftitle">Filter by scent</span><button type="button" id="fclear" class="fclear" hidden>Clear filters</button></div>`+
    grp("Type","t",Object.keys(FAM))+grp("Season","s",["Spring","Summer","Autumn","Winter"])+grp("Time","d",["Day","Evening"])+
    `<p class="fcount" id="fcount" role="status" aria-live="polite" hidden></p><p class="fnote">Pick any mix. Scents must match at least one choice in each row you use. "All year" scents count for every season and "Day or evening" for both times. Scents with no type data are hidden while a filter is on.</p>`;
  const S={t:FT,s:FS,d:FD};
  box.addEventListener("click",e=>{const c=e.target.closest(".fchip");
    if(c){const set=S[c.dataset.k],v=c.dataset.v;set.has(v)?set.delete(v):set.add(v);c.setAttribute("aria-pressed",set.has(v));render();return}
    if(e.target.closest("#fclear")){FT.clear();FS.clear();FD.clear();box.querySelectorAll(".fchip").forEach(b=>b.setAttribute("aria-pressed","false"));render()}});
})();
const RPHOTO=k=>!k?null:((typeof DS!=="undefined"?(DS.designer.PH[k]||DS.arabian.PH[k]):PH[k])||RPH[k]||null);
const GL={m:"men",f:"women",u:"unisex","?":"gender not confirmed"};
const nrm=s=>s.toLowerCase().replace(/[^a-z0-9]/g,"");
const adj=(r,c)=>(c*r+780)/(c+100);
const HR={};
function houseRows(b){
  const key=(typeof C!=="undefined"?C:"")+b.id+G;if(HR[key])return HR[key];
  const picks=[...(b.men||[]),...(b.women||[])];
  const byImg={},byName={};picks.forEach(f=>{if(f.img)byImg[f.img]=byImg[f.img]||f;byName[nrm(f.n)]=byName[nrm(f.n)]||f});
  const used=new Set();
  const fk=f=>(f.img||"")+"|"+nrm(f.n);
  let L=R.filter(x=>x.b===b.name).map(x=>{const f=(x.img&&byImg[x.img])||byName[nrm(x.n)]||null;if(f)used.add(fk(f));return {...x,f}});
  for(const f of (b[G]||[])){ if(used.has(fk(f))||(f.img&&used.has(f.img+"|"))||L.some(x=>x.f&&(x.f.img&&x.f.img===f.img||nrm(x.f.n)===nrm(f.n))))continue;
    const m=/([\d.]+) \(([\d,]+)\)/.exec(f.d||"");if(!m)continue;
    const r=+m[1],c=+m[2].replace(/,/g,"");
    const g=/women/.test(f.c)?"f":/unisex/.test(f.c)?"u":(G==="men"?"m":"f");
    const y=(/\b(19|20)\d\d\b/.exec(f.c)||[""])[0];
    L.push({n:f.n,b:b.name,g,r,c,y,cc:"",s:adj(r,c),img:f.img,f});used.add(fk(f))}
  L=G==="men"?L.filter(x=>x.g!=="f"):L.filter(x=>x.g==="f"||x.g==="u");
  L.sort((a,b)=>b.s-a.s||b.c-a.c);
  return HR[key]=L;
}
function rowHTML(b,x,i){
  const f=x.f;const ph=(f&&f.img&&RPHOTO(f.img))||RPHOTO(x.img);
  const meta=[x.cc,x.y,GL[x.g]].filter(Boolean).join(" · ");
  return `<li class="ritem"><div class="rpic">${ph?`<img class="rimg" src="${ph}" alt="${esc(x.n)} bottle" width="72" height="72" loading="lazy">`:sketch(f&&f.fam)}<span class="rnum">No. ${i+1}</span></div>
  <div class="rbody"><h3 class="rname">${esc(x.n)}</h3>${meta?`<div class="rmeta">${esc(meta)}</div>`:""}
  ${x.t?`<div class="tags"><span class="tg-a">${esc(x.t.a)}</span><span class="tg-s${x.t.es?" est":""}"${x.t.es?' title="Estimated from the scent type: no community season votes found"':""}>${esc(x.t.s)}</span><span class="tg-d${x.t.ed?" est":""}"${x.t.ed?' title="Estimated from the scent type: no community day/night votes found"':""}>${esc(x.t.d)}</span></div>`:""}
  <div class="rrow"><span class="data">Parfumo ${x.r} (${x.c.toLocaleString()})</span><a class="buy" href="${buyUrl(b,{n:x.n,c:x.cc})}" target="_blank" rel="noopener" aria-label="Buy ${esc(x.n)} on Google Shopping (opens in a new tab)">Buy on Google <span aria-hidden="true">↗</span></a></div>
  ${x.du?`<div class="dupe">${x.dui&&RPHOTO(x.dui)?`<img src="${RPHOTO(x.dui)}" alt="${esc(x.du)} bottle" width="36" height="36" loading="lazy">`:""}<span>${x.du[0]==="≈"?"Often compared to":"Dupe of"}: <b>${esc(x.du.replace(/^≈ /,""))}</b> <a href="${gq(x.du.replace(/^≈ /,"").split(" / ")[0]+" perfume")}" target="_blank" rel="noopener" aria-label="Search ${esc(x.du)} on Google (opens in a new tab)">See original ↗</a></span></div>`:(f&&f.insp?`<div class="insp">Inspired by: <b>${esc(f.insp)}</b></div>`:"")}
  ${x.dp?`<div class="dupes"><span class="dl">Top dupes:</span><ul>${x.dp.map(d=>`<li>${d.img&&RPHOTO(d.img)?`<img src="${RPHOTO(d.img)}" alt="${esc(d.n)} bottle" width="32" height="32" loading="lazy">`:""}<span><b>${esc(d.n)}</b> · ${esc(d.b)} · ${d.r.toFixed(1)} (${d.c.toLocaleString("en-AU")}) <a href="${gq(d.b.replace(/ \(.*\)$/,"")+" "+d.n+" perfume")}" target="_blank" rel="noopener" aria-label="Search ${esc(d.n)} by ${esc(d.b)} on Google (opens in a new tab)">See dupe ↗</a></span></li>`).join("")}</ul></div>`:""}
  ${f&&f.notes.length?`<div class="notes">${f.notes.map(n=>`<span>${esc(n)}</span>`).join("")}</div>`:""}
  ${f&&f.s?`<p class="says">${esc(f.s)}</p>`:""}
  ${f&&f.w&&f.w.length?`<div class="when">${f.w.map(w=>`<span>${OCC[w]}</span>`).join("")}</div>`:""}
  </div></li>`;
}
if(!document.getElementById("fabtop")){const fb=document.createElement("button");fb.id="fabtop";fb.className="totop fab";fb.type="button";fb.setAttribute("aria-label","Back to top");fb.innerHTML='<span aria-hidden="true">↑</span> Top';document.body.appendChild(fb);
const fbu=()=>{const y=window.pageYOffset||document.documentElement.scrollTop||document.body.scrollTop||0;if(y>300)fb.classList.add("show");else fb.classList.remove("show")};addEventListener("touchmove",fbu,{passive:true});addEventListener("scroll",fbu,{passive:true});fbu();}
document.addEventListener("click",e=>{if(!e.target.closest(".totop"))return;window.scrollTo({top:0,behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth"})});
/* ---- look up a fragrance that isn't listed ---- */
const lk=document.getElementById("lookup"),lkBtn=document.getElementById("lkbtn"),lkMsg=document.getElementById("lkmsg"),lkOut=document.getElementById("lkout");
let sampleFn=null,lkCtl=null,lkQ="";
(async()=>{try{if(window.claude&&claude.use)sampleFn=await claude.use("sample")}catch(e){}})();
const gq=s=>"https://www.google.com/search?q="+encodeURIComponent(s);
function lkLinks(name){return `<div class="lklinks"><a href="${gq(name+" site:fragrantica.com")}" target="_blank" rel="noopener">Fragrantica ↗</a><a href="${gq(name+" site:parfumo.com")}" target="_blank" rel="noopener">Parfumo ↗</a><a href="${gq(name+" perfume notes review")}" target="_blank" rel="noopener">Reviews ↗</a><a href="https://www.google.com/search?tbm=shop&q=${encodeURIComponent(name+" perfume")}" target="_blank" rel="noopener">Buy on Google ↗</a></div>`}
function updateLookup(q,shown){
  if(q.length<3){lk.hidden=true;return}
  lk.hidden=false;
  lkMsg.textContent=shown?"Not the one you're after?":"It isn't in these lists.";
  lkBtn.textContent=`Look up “${query.trim()}”`;
  if(lkQ&&lkQ!==q){lkOut.hidden=true;lkOut.innerHTML="";lkCtl&&lkCtl.abort();lkBtn.disabled=false}
}
const PROMPT=name=>`A shopper searched a fragrance list for "${name}" and it wasn't there. Identify the perfume they most likely mean and describe it from what you know.
Rules: only describe a perfume you are confident exists. If you are not sure which one they mean, or don't know it, set "found" to false and suggest up to 3 close real names in "didYouMean". Never invent notes, years or ratings: use null or [] when unsure. Ratings change, so do not give one.
Reply with JSON only, no prose:
{"found":true,"name":"","brand":"","year":null,"concentration":null,"gender":"men|women|unisex|null","family":"","top":[],"heart":[],"base":[],"description":"2-3 plain sentences: how it smells and wears","bestFor":["day","night","summer","winter","office","date"],"similar":[],"confidence":"high|medium|low","didYouMean":[]}`;
lkBtn.addEventListener("click",async()=>{
  const name=query.trim();if(!name)return;lkQ=name.toLowerCase();
  lkOut.hidden=false;
  if(!sampleFn){lkOut.innerHTML=`<span class="lklabel">Search the web</span><p>Open these searches for <b>${esc(name)}</b>:</p>${lkLinks(name)}<p class="warn">Live look-ups work when this page is opened on Claude. Here, these links search the web instead.</p>`;return}
  lkCtl&&lkCtl.abort();lkCtl=new AbortController();lkBtn.disabled=true;
  lkOut.innerHTML=`<span class="lklabel">Looking up</span><p>Thinking about “${esc(name)}”…</p>${lkLinks(name)}`;
  try{
    const d=await sampleFn.json(PROMPT(name),{signal:lkCtl.signal,modelTier:"default"});
    if(lkQ!==name.toLowerCase())return;
    if(!d||!d.found){lkOut.innerHTML=`<span class="lklabel">Not recognised</span><p>Claude couldn't confidently identify “${esc(name)}”.${d&&d.didYouMean&&d.didYouMean.length?` Did you mean: <b>${d.didYouMean.map(esc).join("</b>, <b>")}</b>?`:""}</p>${lkLinks(name)}`;return}
    const full=[d.brand,d.name].filter(Boolean).join(" ");
    const L=(t,a)=>a&&a.length?`<div><span class="lklabel">${t}</span><div class="notes">${a.map(n=>`<span>${esc(n)}</span>`).join("")}</div></div>`:"";
    const meta=[d.concentration,d.year,d.gender&&d.gender!=="null"?d.gender:null,d.family].filter(Boolean).map(String).join(" · ");
    lkOut.innerHTML=`<span class="lklabel">Look-up result</span><h3>${esc(d.name||name)}</h3><div class="rmeta">${esc(d.brand||"")}${meta?" · "+esc(meta):""}</div>
      ${d.description?`<p>${esc(d.description)}</p>`:""}${L("Top notes",d.top)}${L("Heart notes",d.heart)}${L("Base notes",d.base)}
      ${d.bestFor&&d.bestFor.length?`<div class="when">${d.bestFor.map(w=>`<span>${esc(w)}</span>`).join("")}</div>`:""}
      ${d.similar&&d.similar.length?`<div class="insp">Similar: <b>${d.similar.map(esc).join(", ")}</b></div>`:""}
      ${lkLinks(full||name)}
      <p class="warn">Written by Claude from what it knows, not read from a live web page${d.confidence&&d.confidence!=="high"?`, and its confidence is ${esc(d.confidence)}`:""}. Check notes and ratings on Fragrantica or Parfumo before buying.</p>`;
  }catch(e){
    if(e&&e.code==="cancelled")return;
    lkOut.innerHTML=`<span class="lklabel">Search the web</span><p>${e&&e.code==="not_granted"?"Look-ups need your permission to use Claude.":e&&e.code==="rate_limited"?"Too many look-ups just now. Try again in a minute.":"The look-up didn't work this time."} These searches still work:</p>${lkLinks(name)}`;
  }finally{lkBtn.disabled=false}
});
'''
LOOKUP_HTML='''
  <div class="lookup" id="lookup" hidden>
    <div class="lkrow"><span id="lkmsg"></span><button class="lkbtn" id="lkbtn" type="button">Look up</button></div>
    <div class="lkout" id="lkout" aria-live="polite" hidden></div>
  </div>'''
def rep(s,a,b):
    assert a in s,a[:70]; return s.replace(a,b,1)
def patch(f,coll):
    s=open(S+'rank/'+f+'.bak').read()
    rr=[dict(x) for x in R if x['k']==coll]
    i=s.find('const PH=');j=s.find('};\n',i)+1;PH=json.loads(s[i+9:j])
    used={x['img'] for x in rr if x['img']}
    rph={k:RPHall[k] for k in used if k not in PH and k in RPHall}
    for x in rr: x.pop('p',None); x.pop('k',None); x['s']=round(x['s'],3)
    i=s.find('const B=');j=s.find(';\n',i);B=json.loads(s[i+8:j])
    for b in B:
        if b['id'] in NOTES:
            if NOTES[b['id']] is None: b.pop('note',None)
            else: b['note']=NOTES[b['id']]
    import sys;sys.path.insert(0,S+'rank')
    if coll=='d':
        from houses_extra import fix_d;B=fix_d(B);NH=len(B)
    if coll=='a':
        import sys;sys.path.insert(0,S+'rank');from houses_extra import fix;B=fix(B);NH=len(B)
    B.sort(key=lambda b:b['name'].lower())
    INS={}
    for b in B:
        for g in ('men','women'):
            for pk in b.get(g) or []:
                if pk.get('insp'): INS[(b['name'],nz(pk['n']))]=re.sub(r'^(Similar to|Inspired by)\s+','',pk['insp']).strip()
    nd=0;seen=set()
    for x in rr:
        if coll=='d' and x['b']!='Zara': continue
        o=TSV.get((x['b'],nz(x['n'])))
        if o: seen.add((x['b'],nz(x['n'])))
        o=o or INS.get((x['b'],nz(x['n'])))
        if not o or o=='-': continue
        x['du']=o; k=orig_img(o.lstrip('≈ ').split(' / ')[0]); nd+=1
        if k:
            x['dui']=k
            if k not in PH and k in RPHall: rph[k]=RPHall[k]
    for x in rr:
        if x.get('dui'):
            REV.setdefault(x['dui'],[]).append(dict(n=x['n'],b=x['b'],r=x['r'],c=x['c'],s=x['s'],img=x.get('img'),cc=x.get('cc','')))
    if coll=='d':
        for x in rr:
            L=[d for d in REV.get(x.get('img'),[]) if not (d['b']==x['b'] and d['n']==x['n'])]
            seen2=set();L2=[]
            for d in sorted(L,key=lambda d:(-d['s'],-d['c'])):
                k2=(d['b'],nz(d['n']))
                if k2 in seen2: continue
                seen2.add(k2);L2.append(d)
            if L2:
                x['dp']=[dict(n=d['n'],b=d['b'],r=d['r'],c=d['c'],img=d['img']) for d in L2[:3]]
                for d in x['dp']:
                    if d['img'] and d['img'] not in PH and d['img'] in RPHall: rph[d['img']]=RPHall[d['img']]
        print('originals with dupes',sum('dp' in x for x in rr))
    nt=0
    for x in rr:
        t=TAGS.get((x['b'],nz(x['n'])))
        if t: x['t']=t; nt+=1
    print(coll,'tagged',nt,'of',len(rr))
    miss=[k for k in TSV if k not in seen and (coll=='a' or k[0]=='Zara') and any(x['b']==k[0] for x in rr)]
    print(coll,'dupes',nd,'with photo',sum('dui' in x for x in rr),'unmatched tsv',miss)
    s=s[:i+8]+json.dumps(B,ensure_ascii=False)+s[j:]
    s=rep(s,'@media (max-width:480px)',CSS.strip()+'\n@media (max-width:480px)')
    s=re.sub(r'placeholder="Search a fragrance, note or inspiration[^"]*"','placeholder="Search any fragrance, brand or note"',s)
    s=rep(s,'</label>\n  <nav class="index"','</label>'+LOOKUP_HTML+'\n  <nav class="index"')
    s=rep(s,'<nav class="index" id="index" aria-label="Jump to a house"></nav>','<nav class="index" id="index" aria-label="Jump to a house"></nav>\n  <section class="filters" id="filters" aria-label="Filter by scent type, season and time of day"></section>')
    i=s.find('function render(){');j=s.find('\n}\n',i)+2
    s=s[:i]+RENDER+s[j:]
    s=re.sub(r'<div class="eyebrow">Top 10 per tab · ',r'<div class="eyebrow">Every rated scent, ranked · ',s);s=re.sub(r'· \d+ houses ·',f'· {NH} houses ·',s,count=1)
    lede=("Switch between men's and women's, then tap a house to see every scent from it that has a Parfumo rating, ranked from best to worst. "
          "Ratings are Parfumo community scores out of 10, with the number of ratings in brackets. Scores from only a few ratings are pulled towards the average, so a 9.0 from 10 people doesn't outrank an 8.5 from 400. "
          "Men's tabs show men's and unisex scents, and women's tabs show women's and unisex, so the two overlap. "
          "Lists cover each house's 20 to 40 most popular scents on Parfumo. If a fragrance isn't here, type it in the search box and press Look up. "
          "For Arabian houses and Zara, 'Dupe of' names the scent reviewers and sellers say it copies, with a photo when that original is on these pages. 'Often compared to' means a looser likeness. These are community comparisons, not official claims. Designer scents that are copied list their top 3 dupes, ranked by the same adjusted score.")
    s=re.sub(r'<p class="lede">.*?</p>','<p class="lede">'+lede+'</p>',s,count=1,flags=re.S)
    upd=open(S+'UPDATED').read().strip()
    s=s.replace('<p class="lede">'+lede+'</p>','<p class="lede">'+lede+'</p>\n    <p class="updated">Ratings last updated: <b>'+upd+'</b> · source: Parfumo</p>',1)
    data='const R='+json.dumps(rr,ensure_ascii=False)+';\nconst RPH='+json.dumps(rph)+';\n'
    k=s.find('function buyUrl'); s=s[:k]+data+s[k:]
    k=s.find('render();\n</script>'); assert k>0
    s=s[:k]+JS.strip()+'\n'+s[k:]
    s=s.replace('Nothing matches that search. Try one note, such as "vanilla", or clear the box.','Nothing in these lists matches that search. Use Look up above, or clear the box.')
    open(S+f,'w').write(s); print(f,len(rr),len(rph),len(s)//1024,'KB')
patch('arabian-houses.html','a'); patch('fragrance-shortlist.html','d')
