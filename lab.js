'use strict';
const $=s=>document.querySelector(s), lang=document.documentElement.lang.slice(0,2),L=(a,b,c)=>({en:a,ru:b,zh:c})[lang], 
fmt=n=>n.toLocaleString(lang==='zh'?'en':lang), same=(a,b)=>a[0]===b[0]&&a[1]===b[1];
document.querySelectorAll('.langs a').forEach(a=>a.onclick=()=>a.href=a.getAttribute('href')+location.hash);
document.querySelectorAll('details a').forEach(a=>a.addEventListener('click',()=>{a.closest('details').open=false}));
const labels=L(['points','triples'],['точек','троек'],['个点','组共线']);
const trio=(p)=>{const t=[];if(!p)return t;const [x,y]=p;
sets.base.forEach(([u,v],i)=>{for(let j=0;j<i;j++){let [a,b]=sets.base[j];if((u-x)*(b-y)===(a-x)*(v-y))t.push([p,[u,v],[a,b]])}});return t};
const area=1390, start=73, sorted=(a,b)=>a[0]-b[0]||a[1]-b[1];
function panel(box){
 const key=box.dataset.kind,can=box.querySelector('canvas'),c=can.getContext('2d'),out=box.querySelector('output'), note=box.querySelector('small'),buttons=[...box.querySelectorAll('[data-n]')],form=box.querySelector('form'), crop=key==='crop',rem=key==='remove',hero=key==='hero',size=crop?80:75;
 let mode=crop?0:1,removed=new Set(),p=[74,74],error='',focus=null;
 const at=x=>start+x*area/(size-1);
 function stroke(a,b,w,color){c.lineWidth=w;c.strokeStyle=color;c.beginPath();c.moveTo(...a.map(at));c.lineTo(...b.map(at));c.stroke()}
 function dot(a,r,color,outline=false){c.beginPath();c.arc(...a.map(at),r,0,Math.PI*2);c.fillStyle=c.strokeStyle=color;c.lineWidth=5;if(outline)c.stroke();else c.fill()}
 function draw(){
 let pts=sets.base,t=[],count=148,highlight=null;
 if(crop){pts=sets.green.filter(([x,y])=>(mode===0||y<75)&&(mode!==2||x<75));count=pts.length}
 else if(rem){pts=sets.raw.filter(a=>!removed.has(String(a)));count=pts.length;t=sets.triples.filter(v=>v.every(a=>!removed.has(String(a))))}
 else{t=trio(p);count+=Number(!!p);highlight=p}
 c.clearRect(0,0,1536,1536);
 c.font='43px monospace';c.textAlign='center';c.fillStyle='#c2d5ff';
 for(let j=0;j<size;j++){let col=j%10===0?'#7998ea69':'#96baff2c';stroke([0,j],[size-1,j],1.65,col);stroke([j,0],[j,size-1],1.65,col);
 if(j%20===0||j===size-1){c.fillText(j,at(j),46);c.fillText(j,30,at(j)+13)}}
 if(crop&&mode){c.fillStyle='#f68c5340';c.fillRect(at(0),at(74.5),area,at(79)-at(74.5));if(mode===2)c.fillRect(at(74.5),at(0),at(79)-at(74.5),at(74.5)-start);sets.green.filter(a=>!pts.includes(a)).forEach(a=>dot(a,8,'#feae81',true))}
 if(!rem&&!crop){stroke([0,74],[74,74],17,'#a0daff44');stroke([74,0],[74,74],17,'#a0daff44')}
 for(let a of t){let v=[...a].sort(sorted);stroke(v[0],v[2],12,'#fc673525');stroke(v[0],v[2],5.8,'#ff985c')}
 pts.forEach(a=>dot(a,hero?9.6:9,'#f3fafc'));
 for(let a of t.flat())dot(a,11,'#ffb47b');
 if(highlight){dot(p,40,'#ff96572e');dot(p,24,'#ff9e66',true);dot(p,13,'#fff3dc')}
 if(rem)sets.answer.forEach((a,i)=>{let gone=removed.has(String(a));dot(a,19,gone?'#74f6c9':'#ffd1a1',true);let x=at(a[0])+(a[0]>65?-41:41),y=at(a[1])+(a[1]>65?-45:45);c.fillStyle=gone?'#91ecca':'#ffbd85';c.beginPath();c.arc(x,y,34,0,2*Math.PI);c.fill();c.font='bold 44px Arial';c.fillStyle='#0d2149';c.fillText('ABCD'[i],x,y+15)});
 if(focus)dot(focus,18,'#adddcc',true);
 buttons.forEach((b,j)=>{if(rem&&j===4)return;b.setAttribute('aria-pressed',rem?removed.has(String(sets.answer[j])):mode===j)});
 out.textContent=hero?L(t.length+' triples','Троек: '+t.length,t.length+' 组共线'):L(count+' points', 'Точек: '+count,count+' 个点')+(crop?'':L(' · '+t.length+' triples',' · троек: '+t.length,' · '+t.length+' 组共线'));
 if(form){
 let list=box.querySelector('.triplets');if(!list){list=document.createElement('details');list.className='triplets';box.append(list)}
 list.hidden=!t.length;
 let title=document.createElement('summary');title.textContent=L('Coordinates of the triples','Координаты троек','共线三点坐标')+' · '+t.length;
 list.replaceChildren(title,...t.map(tr=>{let b=document.createElement('div');b.textContent=tr.map(v=>'('+v.join(', ')+')').join(' · ');return b}))
 }
 if(hero&&error)out.textContent=L('Occupied','Занято','已占用');
 if(note)note.textContent=error||(crop?['80 × 80','80 × 75','75 × 75'][mode]:rem?(t.length?L('Remove a highlighted point','Уберите отмеченную точку','删除标出的点'):L('144 points · no triples','144 точки без нарушений','144 个点，无三点共线')):p?'('+p.join(', ')+')  '+(t.length===2?L('Minimum','Минимум','最少'):L('New point','Новая точка','新增点')):L('Select a site','Выберите место','选择空位'));
 }
 function insert(x,y){error='';focus=null;mode=-1;p=[x,y];if(form){form.elements.x.value=x;form.elements.y.value=y}
 if(sets.base.some(a=>same(a,p))){focus=p;p=null;error=L('Occupied. Try another site.','Место занято. Выберите другое.','此处已有点，请另选空位。')}
 else if(x===74&&y===74)mode=1;else if((x===40&&y===74)||(x===74&&y===33))mode=2;
 draw()}
 function select(j){
 error='';focus=null;
 if(rem){if(j===4)removed.clear();else {let id=String(sets.answer[j]);if(removed.has(id))removed.delete(id);else removed.add(id)}}
 else if(crop)mode=j;
 else if(j===0){p=null;mode=0}
 else if(j===1)return insert(74,74);
 else return p&&p[0]===40?insert(74,33):insert(40,74);
 draw()}
 buttons.forEach((b,j)=>b.onclick=()=>select(j));
 if(form)form.onsubmit=e=>{e.preventDefault();insert(+form.elements.x.value,+form.elements.y.value)};
 if(hero||rem||form)can.addEventListener('click',e=>{let rect=can.getBoundingClientRect();let [x,y]=[e.clientX-rect.left,e.clientY-rect.top].map(v=>Math.min(74,Math.max(0,Math.round((v/rect.width*1536-start)*74/area))));
 if(!rem)return insert(x,y);
 let j=sets.answer.findIndex(a=>Math.hypot(a[0]-x,a[1]-y)<5.5);
 if(j>=0)select(j);else{error=L('Choose A, B, C or D.','Выберите A, B, C или D.','请选择 A、B、C 或 D。');draw()}});
 draw();
}
document.querySelectorAll('.panel').forEach(panel);
if($('#slide')){
let squares=Array.from({length:298},(_,i)=>(Math.floor(i/2)-74)**2).sort((a,b)=>a-b);
let sum=n=>squares.slice(0,n).reduce((a,b)=>a+b,0);
function calc(){
 let n=+$('#slide').value,forced=$('#forced').checked,cost=sum(300-n-Number(forced))+sum(n)+(forced?74**2:0);
 $('#pairs').textContent=n;$('#cost').textContent=fmt(cost)+(cost>281200?' > ':' ≤ ')+fmt(281200);
 $('#verdict').textContent=cost>281200?L('Impossible. The lower bound exceeds the fixed sum by ','Невозможно. Нижняя граница превышает заданную сумму на ','不可能。下界超过固定总和 ')+fmt(cost-281200)+'.':L('This test does not rule it out. It does not prove a solution exists.','Эта проверка не исключает такой вариант. Существование решения ещё нужно доказать.','这一检验不能排除该情况，也不能证明解存在。');
}
$('#slide').oninput=$('#forced').onchange=calc;calc();
function track(){let sections=[...document.querySelectorAll('article section')],s=sections.filter(a=>a.getBoundingClientRect().top<160).pop()||sections[0];document.querySelectorAll('aside a').forEach(a=>a.classList.toggle('active',a.hash==='#'+s.id));$('#progress').style.width=(100*scrollY/Math.max(1,document.documentElement.scrollHeight-innerHeight))+'%'}
addEventListener('scroll',track,{passive:true});track()
}
