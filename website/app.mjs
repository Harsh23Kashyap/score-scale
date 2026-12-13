import {evaluate} from './domain.mjs';
const el=id=>document.getElementById(id),scales=[.001,.01,.1,1,10,100,1000];
const names={efficient:'Maximum efficiency',equal_witness:'Equal-pay witness',greedy_equality:'Greedy equal pay',explore_five:'Five-period exploration',identity:'Fixed identity',random:'Fixed random',hybrid_10:'Efficient first 10 periods',hybrid_20:'Efficient first 20 periods'};
const store={get(k){try{return localStorage.getItem(k)||'';}catch{return '';}},set(k,v){try{localStorage.setItem(k,v);return true;}catch{return false;}}};
let data,seed=90600,policy='greedy_equality',factor=1,common=false,timer=null,request=0,noteContext;
const row=()=>data.rows.find(r=>r.policy===policy),noteKey=()=>`score-scale-${seed}-${policy}`;
const say=s=>{el('status').textContent=s;};
function stop(){clearInterval(timer);timer=null;el('sweep').textContent='Play unit sweep';el('sweep').setAttribute('aria-pressed','false');}
function svg(tag,attrs,text){const node=document.createElementNS('http://www.w3.org/2000/svg',tag);for(const[k,v]of Object.entries(attrs))node.setAttribute(k,String(v));if(text!==undefined)node.textContent=text;return node;}
function clear(node){for(const child of [...node.children])if(!['title','desc'].includes(child.tagName))child.remove();}
function tableRow(values){const tr=document.createElement('tr');values.forEach((v,i)=>{const c=document.createElement(i?'td':'th');if(!i)c.scope='row';c.textContent=String(v);tr.append(c);});return tr;}
function render(){
  const current=evaluate(data,policy,factor,common),baseline=evaluate(data,policy,1,false),r=row();
  el('factor').value=String(factor);el('policy').value=policy;el('common').checked=common;
  el('score').textContent=(current.score*100).toFixed(2)+'%';
  const difference=(current.score-baseline.score)*100,delta=Math.abs(difference)<.005?0:difference;el('delta').textContent=(delta>=0?'+':'')+delta.toFixed(2)+' points from factor 1';
  el('raw').textContent='Raw projection '+current.raw.toFixed(5)+(current.clipped?' · clipped to the score range.':' · within the score range.');
  el('companion').textContent=current.dimensionless===null?'Companion undefined: an endpoint coordinate has no gap.':'Dimensionless companion '+(current.dimensionless*100).toFixed(2)+'%. Equal coordinate weighting is a convention, not a proven preference estimate.';
  el('allocation-name').textContent=names[policy];el('revenue').textContent=r.point[0].toLocaleString('en-US');el('inequality').textContent=r.point[1].toLocaleString('en-US');
  el('note-preview').textContent=store.get(noteKey())||'No review note saved for this environment and allocation.';
  document.querySelectorAll('[data-factor]').forEach(b=>b.setAttribute('aria-pressed',String(Number(b.dataset.factor)===factor)));
  const plot=el('curve');clear(plot);const x=v=>65+(Math.log10(v)+3)*76,y=v=>235-v*190;
  for(const v of [0,.5,1])plot.append(svg('line',{x1:65,x2:521,y1:y(v),y2:y(v),class:'axis'}),svg('text',{x:52,y:y(v)+6,'text-anchor':'end'},v*100+'%'));
  for(const v of [.001,1,1000])plot.append(svg('text',{x:x(v),y:275,'text-anchor':'middle'},'×'+v));
  const values=scales.map(v=>evaluate(data,policy,v,common));
  const path=key=>values.map((v,i)=>(i?'L':'M')+x(scales[i])+' '+y(v[key])).join(' ');
  plot.append(svg('path',{d:path('score'),class:'original'}));if(current.dimensionless!==null)plot.append(svg('path',{d:path('dimensionless'),class:'companion'}));
  plot.append(svg('circle',{cx:x(factor),cy:y(current.score),r:8,class:'marker'}));
  el('score-rows').replaceChildren(...values.map((v,i)=>tableRow(['×'+scales[i],(v.score*100).toFixed(4)+'%',v.dimensionless===null?'Undefined':(v.dimensionless*100).toFixed(4)+'%'])));
  const pay=el('pay');clear(pay);const max=Math.max(...Object.values(r.pay),1);let i=0;
  for(const[w,value]of Object.entries(r.pay)){const yy=30+i++*47;pay.append(svg('text',{x:0,y:yy+16},w),svg('rect',{x:42,y:yy,width:200*value/max,height:22,class:'bar'}),svg('text',{x:255,y:yy+16},value.toLocaleString('en-US')));}
  el('pay-values').textContent='Worker earnings: '+Object.entries(r.pay).map(([w,v])=>w+' '+v).join(' · ')+'.';
  el('endpoints').textContent='Original reference coordinates (revenue, inequality): efficient ('+data.endpoints.efficient.join(', ')+'); equal-pay witness ('+data.endpoints.equal.join(', ')+').';
  const rows=[];for(let period=0;period<30;period++){const cells=[period+1];for(let worker=1;worker<=4;worker++){const t=Object.keys(r.allocation).find(t=>r.allocation[t]==='W'+worker&&Number(t.slice(1))>period*4&&Number(t.slice(1))<=period*4+4);cells.push(t+' / '+data.sizes[t]);}rows.push(tableRow(cells));}el('assignment-rows').replaceChildren(...rows);
}
async function load(){
  stop();data=null;const ticket=++request;el('desk').hidden=true;el('retry').hidden=true;el('loading').textContent='Loading checked environment '+seed+'…';el('environment').disabled=true;
  try{const response=await fetch('data/'+seed+'.json');if(!response.ok)throw Error('HTTP '+response.status);const next=await response.json();if(ticket!==request)return;
    if(next.seed!==seed||next.rows.length!==8||Object.keys(next.sizes).length!==120||!next.rows.every(r=>r.point.every(Number.isFinite)))throw Error('Saved environment shape mismatch');
    data=next;render();el('desk').hidden=false;el('loading').textContent='Environment '+seed+' · saved assignments checked against exact arithmetic. Reporting-unit changes calculate locally.';
  }catch(error){if(ticket!==request)return;el('loading').textContent='Environment unavailable ('+error.message+'). Calculator and export are unavailable; study notes remain readable.';el('retry').hidden=false;}finally{el('environment').disabled=false;}
}
for(let n=90600;n<90664;n++){const o=document.createElement('option');o.value=n;o.textContent='Environment '+n;el('environment').append(o);}
for(const[k,v]of Object.entries(names)){const o=document.createElement('option');o.value=k;o.textContent=v;el('policy').append(o);}
for(const n of scales){const b=document.createElement('button');b.textContent='×'+n;b.dataset.factor=n;b.onclick=()=>{stop();factor=n;render();say('Reporting factor changed; the saved allocation is unchanged.');};el('presets').append(b);}
el('retry').onclick=load;
el('environment').onchange=()=>{seed=Number(el('environment').value);load();};
el('policy').onchange=()=>{stop();policy=el('policy').value;render();say('Loaded a different fixed allocation.');};
el('factor').onchange=()=>{stop();const candidate=Number(el('factor').value);try{evaluate(data,policy,candidate,common);factor=candidate;render();el('factor').removeAttribute('aria-invalid');say('Reporting factor applied; economic outcomes are unchanged.');}catch(error){el('factor').setAttribute('aria-invalid','true');say(error.message+' The displayed result still uses factor '+factor+'.');}};
el('common').onchange=()=>{stop();common=el('common').checked;render();say(common?'Both coordinate units are converted: the original score stays invariant.':'Only revenue reporting units are converted.');};
el('sweep').onclick=()=>{if(timer){stop();return;}if(matchMedia('(prefers-reduced-motion: reduce)').matches){say('Reduced motion is active. Use the factor buttons for static comparisons.');return;}factor=scales[0];render();el('sweep').textContent='Stop sweep';el('sweep').setAttribute('aria-pressed','true');timer=setInterval(()=>{const i=scales.indexOf(factor);if(i===scales.length-1){stop();say('Seven-setting sweep complete.');return;}factor=scales[i+1];render();},850);};
document.addEventListener('visibilitychange',()=>{if(document.hidden)stop();});new IntersectionObserver(entries=>{if(!entries[0].isIntersecting)stop();}).observe(el('bench'));matchMedia('(prefers-reduced-motion: reduce)').addEventListener('change',stop);
el('edit').onclick=()=>{stop();noteContext=noteKey();el('note-context').textContent='Environment '+seed+' / '+names[policy];el('note').value=store.get(noteContext);el('editor').returnValue='';el('editor').showModal();};
el('editor').addEventListener('close',()=>{if(el('editor').returnValue==='save'){const ok=store.set(noteContext,el('note').value);render();say(ok?'Review note saved in this browser.':'Browser storage unavailable; note was not saved.');}});
el('export').onclick=()=>{if(!data)return;const receipt={study:'Score Scale',scope:'Fixed allocation reporting-unit diagnostic; no model observations',upstream_commit:'e1f2a40fec96f0d27f5414873c4310f2b5c51935',protocol_commit:'f6c4732',environment:seed,policy,reporting_factor:factor,common_axis_conversion:common,original_point:row().point,endpoints:data.endpoints,allocation:row().allocation,pay:row().pay,result:evaluate(data,policy,factor,common),baseline:evaluate(data,policy,1,false),review_note:store.get(noteKey()),limitation:'Dimensionless invariance is by construction, not validated preference accuracy.'};const url=URL.createObjectURL(new Blob([JSON.stringify(receipt,null,2)+'\n'],{type:'application/json'})),a=document.createElement('a');a.href=url;a.download='score-scale-'+seed+'-'+policy+'.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);say('Score receipt prepared for download.');};
el('theme').onclick=()=>{const dark=document.body.dataset.theme!=='dark';document.body.dataset.theme=dark?'dark':'light';el('theme').setAttribute('aria-pressed',String(dark));store.set('score-scale-theme',dark?'dark':'light');};
el('larger').onclick=()=>{const large=el('larger').getAttribute('aria-pressed')!=='true';el('larger').setAttribute('aria-pressed',String(large));document.documentElement.style.setProperty('--font-scale',large?'1.2':'1');};
document.body.dataset.theme=store.get('score-scale-theme')||'light';el('theme').setAttribute('aria-pressed',String(document.body.dataset.theme==='dark'));
load();
