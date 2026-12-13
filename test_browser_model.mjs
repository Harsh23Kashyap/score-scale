import fs from 'node:fs';
import {evaluate} from './website/domain.mjs';
let count=0;
for(let seed=90600;seed<90664;seed++){
  const data=JSON.parse(fs.readFileSync(new URL('./website/data/'+seed+'.json',import.meta.url)));
  for(const row of data.rows)for(const c of row.conversions){
    const result=evaluate(data,row.policy,c.scale,c.mode==='common');
    if(Math.abs(result.score-c.score)>1e-12||Math.abs(result.dimensionless-c.dimensionless)>1e-12)throw Error('Browser model disagrees with independently checked science.');
    count++;
  }
  for(const factor of [0,-1,NaN,Infinity,1001]){
    let rejected=false;try{evaluate(data,'efficient',factor);}catch{rejected=true;}
    if(!rejected)throw Error('Invalid reporting factor accepted.');
  }
}
console.log(count+' source-bound browser score values pass; invalid factor checks pass.');
