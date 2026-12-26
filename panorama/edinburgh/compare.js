// Barker's view beside the modern one, three places at a time. Nothing of the old picture is asked for until a comparison is opened.
// Each place has its own part of the picture, found by its landmarks: Barker stood somewhere else, so the two can't be laid over each other.
{
const box=document.getElementById('compare'),C=JSON.parse(document.getElementById('barker-data').textContent),ids=C.stops.map(s=>s.id),said=document.getElementById('live');
let at=-1,from=null;
const url=id=>{const q=new URLSearchParams(location.search);id?q.set('compare',id):q.delete('compare');return'?'+q};
const wrap=b=>(b%360+360)%360;
// The modern crop, from the same ready-made pictures as the panorama
function modern(s){
  const wide=15,tall=22,l=s.bearing-s.span/2,h=s.span*.3,top=4-Math.max(2,s.top||2);let im='';
  for(let i=Math.floor(l/wide);i*wide<l+s.span;i++)im+=`<img alt="" src="../data/edinburgh-calton/96/city-${String(Math.round(wrap(i*wide)*10)).padStart(4,'0')}.webp" style="left:${(i*wide-l)/s.span*100}%;width:${wide/s.span*100}%;top:${-top/h*100}%;height:${tall/h*100}%">`;
  return`<div class="now" role="img" aria-label="${s.title} in the modern survey" style="aspect-ratio:${s.span}/${h}">${im}</div>`;
}
function old(s){
  if(!s.box)return'<p class="none">No matching historical detail identified</p>';
  const[l,t,r,b]=s.box,w=r-l,h=b-t;
  return`<div class="then-now" role="img" aria-label="${s.title} in Barker’s view" style="aspect-ratio:${w*C.width}/${h*C.height}"><img alt="" src="${C.src}" style="width:${100/w}%;left:${-l/w*100}%;top:${-t/h*100}%"></div>`;
}
function show(i,push,focus){
  at=i;const s=C.stops[i];if(push)history.pushState({compare:s.id},'',url(s.id));
  box.hidden=false;box.innerHTML=`<h3 tabindex="-1">${s.title}</h3><figure><figcaption class="caption">Edinburgh in 1792</figcaption>${old(s)}</figure><figure><figcaption class="caption">The modern survey, July 2020</figcaption>${modern(s)}</figure><p>${s.text}</p><p class="credit caption">${C.credit}</p>
<div class="steps"><button type="button" class="link" data-by="-1">Previous</button><button type="button" class="link" data-by="1">Next</button><a href="${C.src}">See Barker’s whole picture</a><button type="button" class="link" data-shut>Close the comparison</button></div>`;
  if(focus){box.scrollIntoView({block:'start'});box.querySelector('h3').focus({preventScroll:true})}
  said.textContent=`Comparing ${s.title}, ${i+1} of ${ids.length}.`;
}
function shut(push){
  if(at<0)return;at=-1;box.hidden=true;box.innerHTML='';if(push)history.pushState(null,'',url(null));
  said.textContent='The comparison is closed.';from?.focus();from=null;
}
document.querySelectorAll('[data-compare]').forEach(b=>b.addEventListener('click',()=>{from=b;show(ids.indexOf(b.dataset.compare),true,true)}));
box.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if('shut'in b.dataset)shut(true);else if(b.dataset.by){const by=b.dataset.by;show((at+ +by+ids.length)%ids.length,true);box.querySelector(`[data-by="${by}"]`).focus()}});
box.addEventListener('keydown',e=>{if(e.key==='Escape')shut(true);else if(e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();show((at+(e.key==='ArrowLeft'?-1:1)+ids.length)%ids.length,true,true)}});
const read=()=>{const i=ids.indexOf(new URLSearchParams(location.search).get('compare'));i<0?shut(false):show(i,false,false)};
addEventListener('popstate',read);read();
}
