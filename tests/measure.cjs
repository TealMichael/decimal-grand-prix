// Run with Node. Extract the same engine used by the standalone page.
const fs=require("node:fs"),path=require("node:path");
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8');
const GP=Function(html.split('<script id="engine">')[1].split('</script>')[0]+';return GP')();
const N=Number(process.argv[2]||1000),modes={balanced:GP.tune,engine:[2.55,1,1,1],tires:[1,2.55,1,1],aero:[1,1,2.55,1],crew:[1,1,1,2.55]};
const report={seeds:N,results:[],margins:[]};
const round=n=>Number(n.toFixed(4));
const rivals=new Map();
function field(seed,r){
 const key=seed*10+r;
 if(rivals.has(key))return rivals.get(key);
 const grid=GP.roster(seed,r,[0,0,0,0]);
 const f={others:grid.slice(1).map(c=>GP.runCar(seed,r,c,[],false)),player:grid[0]};
 rivals.set(key,f);return f
}
function test(accuracy,style,policy){
 let titles=0,places=0,podium=0,first=0,slow=0,fast=1e9,maxed=0,pits=0,byTrack=Array(7).fill(0);
 for(let i=1;i<=N;i++){
   const seed=i*1973+111,history=[],rand=GP.random(seed^1234);
   const budget=GP.shuffle(Array.from({length:84},(_,ix)=>Number(ix<84*accuracy/100)),rand);
   let levels=[0,0,0,0];
   for(let r=0;r<7;r++){
     levels=GP.invest(levels,GP.sum(budget.slice(r*12,r*12+12)),modes[style]);
     if(levels.every(v=>v===GP.cap))maxed++;
     const {others,player}=field(seed,r);
     const choice=()=>['attack','steady','save'][Math.floor(rand()*3)];
     const options=policy==='guide'?[]:policy==='varied'?[choice(),rand()<.5?'stay':'pit',choice()]:policy==='pit'?['attack','pit','attack']:['save','stay','steady'];
     const me=GP.runCar(seed,r,{...player,levels},options,false),cars=[me,...others];
     const order=GP.finishOrder(cars),place=order.indexOf(0)+1,clock=cars.map(c=>c.finish);
     slow=Math.max(slow,...clock);fast=Math.min(fast,Math.max(...clock));
     places+=place;byTrack[r]+=place;podium+=place<=3;first+=place===1;pits+=!!me.service;
     history.push({order,clock});
   }
   titles+=GP.standings(history)[0].id===0;
 }
 const pct=n=>round(100*n/(7*N));
 const row={accuracy,style,policy,titlePct:round(100*titles/N),mean:round(places/(7*N)),podiumPct:pct(podium),firstPct:pct(first),pitPct:pct(pits),tracks:byTrack.map(x=>round(x/N)),maxed,shortest:round(fast),longest:round(slow)};
 console.error(accuracy,style,policy,row.titlePct,row.mean,row.podiumPct,row.firstPct,row.pitPct);
 report.results.push(row);
}
for(let accuracy of [0,25,50,75,100])for(let policy of ['guide','varied'])test(accuracy,'balanced',policy);
for(let a of [50,75,100])for(let s of Object.keys(modes).slice(1))test(a,s,'guide');
for(let a of [0,25,50,75,100])for(let p of ['pit','stay'])test(a,'balanced',p);
for(let j=0;j<4;j++){
  let gain=0,count=0,byTrack=Array(7).fill(0),stop=0;
  for(let seed=1;seed<=Math.min(N,500);seed++)for(let r=0;r<7;r++){
    const trial=x=>GP.runCar(seed,r,{id:0,start:4,levels:[8,8,8,8].map((v,k)=>j===k?v+x:v)},['attack','pit','attack'],false);
    const a=trial(0),b=trial(1);gain+=a.finish-b.finish;stop+=a.service-b.service;byTrack[r]+=a.finish-b.finish;count++;
  }
  report.margins.push({part:GP.parts[j],seconds:round(gain/count),service:round(stop/count),byTrack:byTrack.map(x=>round(x*7/count))})
}
console.log(JSON.stringify(report,null,2));
