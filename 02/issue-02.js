(()=>{
const {cases,seed}=window.board02, ui=window.labels02
const $=id=>document.getElementById(id)
let lang=document.documentElement.lang.slice(0,2),k=7,trial=false,solo=-1
function xy(p){return [42+6*p[0],31+6*p[1]]}
function point(p,kind,active=false){
 const [x,y]=xy(p)
 if(kind=='cut')return '<path d="M-4-4L4 4M-4 4L4-4" stroke="#82c8ff" stroke-linecap="round" stroke-width="2.6" transform="translate('+x+' '+y+')"/>'
 if(kind=='open')return '<path d="M0-5L5 0 0 5 -5 0Z" stroke="#ffae5e" fill="'+(active?'#ffae5e':'#061531')+'" stroke-width="2" transform="translate('+x+' '+y+')"/>'
 return '<circle cx="'+x+'" cy="'+y+'" r="2.55" fill="#f6faff"/>'
}
function points(a){return a.map(p=>'('+p.join(', ')+')').join(' · ')||ui[lang].none}
function draw(){
 const u=ui[lang],r=cases[k],occup=new Set(r.remove.map(String)),f=trial?r.conflicts.length:0
 let g=''
 for(let i=0;i<=74;i++){
    const x=42+6*i,y=31+6*i
    g+='<path d="M'+x+' 31V475M42 '+y+'H486" stroke="#accbf3" opacity="'+([0,20,40,60,74].includes(i)?'.43':'.2')+'" stroke-width=".6"/>'
    if([0,20,40,60,74].includes(i))g+='<text x="'+x+'" y="20">'+i+'</text><text x="21" y="'+(y+5)+'">'+i+'</text>'
 }
 if(trial)for(const a of r.conflicts){
   const b=a.slice().sort((p,q)=>p[0]-q[0]||p[1]-q[1])
   g+='<path d="M'+xy(b[0]).join(' ')+' L'+xy(b[2]).join(' ')+'" stroke="#ffae5e" stroke-width="2.6" fill="none"/>'
 }
 for(const p of seed)if(!occup.has(String(p)))g+=point(p)
 for(const p of r.remove)g+=point(p,'cut')
 r.open.forEach((p,i)=>g+=point(p,'open',trial||solo===i))
 const picks=$('solo')
 picks.hidden=k!==3
 for(const btn of picks.children)btn.setAttribute('aria-pressed',String(+btn.dataset.single===solo))
 $('board').innerHTML=g
 for(const el of document.querySelectorAll('[data-k]'))el.setAttribute('aria-pressed',String(+el.dataset.k===k))
 $('survive').textContent=144-k
 $('possible').textContent=r.open.length
 $('target').textContent=k+1
 $('tryall').textContent=trial?u.hide:u.reveal
 $('tryall').disabled=!r.open.length
 $('tryall').setAttribute('aria-pressed',String(trial))
 $('score').textContent=trial?u.conf+' · '+f:u.claim+' · 144 − '+k+' + '+r.open.length+' = '+(144-k+r.open.length)
 if(solo>=0)$('score').textContent=u.conf+' · 0 / '+points([r.open[solo]])
 $('score').classList.toggle('warn',!!f)
 $('board').setAttribute('aria-label',u.remove+' '+k+'. '+u.open+' '+r.open.length+'. '+u.need+' '+(k+1)+'. '+$('score').textContent)
 $('where').textContent=u.remove+'  '+points(r.remove)
 $('which').textContent=u.available+'  '+points(r.open)
 $('bad').textContent=trial?r.conflicts.map(points).join('\n'):''
}
for(const el of document.querySelectorAll('[data-k]'))el.onclick=()=>{k=+el.dataset.k;trial=false;solo=-1;draw()}
$('reset').onclick=()=>{k=0;trial=false;solo=-1;draw()}
$('tryall').onclick=()=>{trial=!trial;solo=-1;draw()}
for(const btn of $('solo').children)btn.onclick=()=>{trial=false;solo=+btn.dataset.single;draw()}
for(const el of document.querySelectorAll('[data-lang]'))el.onclick=()=>{
 lang=el.dataset.lang
 document.documentElement.lang=lang==='zh'?'zh-Hans':lang
 document.title=ui[lang].title
 for(const e of document.querySelectorAll('[data-i]'))e.textContent=ui[lang][e.dataset.i]
 for(const e of document.querySelectorAll('[data-lang]'))e.setAttribute('aria-pressed',String(e===el))
 draw()
}
draw()
})()
