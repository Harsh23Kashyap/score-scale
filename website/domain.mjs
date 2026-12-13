export function evaluate(environment,policy,factor=1,common=false){
  if(!Number.isFinite(factor)||factor<.001||factor>1000)throw Error('Use a reporting factor from 0.001 to 1,000.');
  const row=environment.rows.find(r=>r.policy===policy);if(!row)throw Error('Unknown allocation.');
  const e=environment.endpoints.efficient,q=environment.endpoints.equal,p=row.point;
  const unit=[factor,common?factor:1],d=e.map((v,i)=>(v-q[i])*unit[i]),off=p.map((v,i)=>(v-q[i])*unit[i]);
  const norm=d.reduce((s,v)=>s+v*v,0);if(!norm)throw Error('Reference endpoints coincide.');
  const raw=d.reduce((s,v,i)=>s+v*off[i],0)/norm,clip=x=>Math.max(0,Math.min(1,x));
  const normalized=e.some((v,i)=>v===q[i])?null:clip(p.reduce((s,v,i)=>s+(v-q[i])/(e[i]-q[i]),0)/2);
  return {raw,score:clip(raw),dimensionless:normalized,clipped:raw<0||raw>1};
}
