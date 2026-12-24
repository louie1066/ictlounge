const R=require('../../js/random-data-sets.js'),fs=require('fs');
const today=R.dayOf(2026,12,24),N=250;
const H=R.find('shop-sales').headers,ix=h=>H.indexOf(h);
const WHO=['First_Name','Last_Name','Country','Customer_ID'],SUM=['Unit_Price','Quantity','Total','Discount_Percent'];
let best=null;
for(let seed=1;seed<150000;seed++){
  const g=R.makeMessy('shop-sales',N,seed,today),file=[],clean=[];
  for(let i=0;i<N;i++){const x=g.next();file.push(x.values.map(String));if(x.clean)clean.push(x.clean.map(String));}
  const c={};g.answers.forEach(a=>c[a[3]]=(c[a[3]]||0)+1);
  if((c['Short form']||0)<2||(c['Spelling mistake']||0)<3||(c['Different date format']||0)<3||(c['Impossible value']||0)<3||(c['Wrong capitals']||0)<3||(c['Extra spaces']||0)<3)continue;
  const badRows=new Set(g.answers.filter(a=>a[3]!=='Repeated record').map(a=>a[1]));
  const sp=new Set(g.answers.filter(a=>a[3]==='Spelling mistake').map(a=>a[2]));
  const e=g.answers.filter(a=>a[3]==='Empty value');
  const good=e.every(a=>{ if(['Unit_Price','Total','Quantity','Category','Product'].includes(a[2]))return true;
    if(['First_Name','Last_Name','Country'].includes(a[2])){const row=clean.find(r=>r[0]===a[1]);return clean.some(r=>r[0]!==a[1]&&!badRows.has(r[0])&&r[2]===row[2]);}
    return false;});
  if(!good)continue;
  const kinds=new Set(e.map(a=>a[2])).size, usbBad=g.answers.some(a=>a[5]==='USB Cable');
  const score=kinds*3+sp.size*2+(c['Short form'])-(usbBad?5:0);
  if(!best||score>best.score){best={seed,score,c};}
}
console.log(best);
const g=R.makeMessy('shop-sales',N,best.seed,today),m=[g.headers],cl=[g.headers];
for(let i=0;i<N;i++){const x=g.next();m.push(x.values);if(x.clean)cl.push(x.clean);}
fs.writeFileSync('data.json',JSON.stringify({m,cl,ans:g.answers}));
fs.writeFileSync('shop-sales-messy.csv',m.map(R.line).join(''));
console.log(g.answers.map(a=>a.join('|')).join('\n'));
