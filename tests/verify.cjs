'use strict';
const fs=require('node:fs'),path=require('node:path'),a=require('node:assert/strict');
const page=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8');
const GP=Function(page.split('<script id="engine">')[1].split('</script>')[0]+';return GP;')();
const art=Function("GP",page.slice(page.indexOf('function lanes('),page.indexOf('function paintRace('))+';return {lanes,position};')(GP);
const counts={questions:0,powers:0,division:0,rows:0,subunit:0,internalZero:0,regroup:0,coverage:0,longLengths:{},powersOfTen:{},divisors:{},clean:0,retries:0,races:0,stops:0,passes:0,positions:0,poses:0,rainStops:0,upgrades:0};
const ratio=s=>{const [whole,dec='']=s.split('.');return [BigInt(whole+dec),10n**BigInt(dec.length)]};
function verify(q){
 counts.questions++;
 const [n,k]=ratio(q.a),[r,l]=ratio(q.answer);
 a.equal(r*BigInt(q.d)*k,n*l);
 if(q.type==='power'){
   counts.powers++;counts.powersOfTen[q.d]=(counts.powersOfTen[q.d]||0)+1;
   a.ok([10,100,1000].includes(q.d));
   const exponent=String(q.d).length-1;
   a.equal(exponent,q.exp);
   a.equal(GP.expected(q,{step:0}).count,String(exponent));
   a.equal(GP.expected(q,{step:1}).direction,'left');
   a.equal(GP.expected(q,{step:2}).place,String(q.target));
   a.equal(GP.expected(q,{step:3}).answer,q.answer);
   const index=q.a.split('.')[0].length-q.pick-1;
   a.equal(3-q.source,index);a.equal(3-q.target,index-exponent);
   a.equal(q.digit,q.a.replace('.','')[q.pick]);a.notEqual(q.digit,'0');
   a.ok(q.target<GP.places.length&&q.source>=0);
   const shown=q.answer.replace('.',''),pos=q.answer.split('.')[0].length-1-(index-exponent);
   a.equal(shown[pos],q.digit);
 }else{
   counts.division++;counts.divisors[q.d]=(counts.divisors[q.d]||0)+1;
   a.ok(q.d>=2&&q.d<=9);
   a.ok(/^\d+\.\d{1,2}$/.test(q.a)&&!q.a.endsWith('0'));
   a.equal(n%BigInt(q.d),0n);a.equal(l,k);
   const digits=q.a.replace('.',''),out=q.answer.replace('.','');
   if(+q.answer<1)counts.subunit++;
   if(out.slice(1,-1).includes('0'))counts.internalZero++;
   counts.longLengths[q.rows.length]=(counts.longLengths[q.rows.length]||0)+1;
   // Independent prefix arithmetic rather than the generator's carry recurrence.
   let previous=-1,regroup=false;
   a.equal(q.rows.length,out.length);
   for(const [j,row] of q.rows.entries()){
     counts.rows++;
     const prefix=Number(digits.slice(0,row.i+1)),prior=previous===-1?0:Number(digits.slice(0,previous+1));
     a.equal(row.i-j,digits.length-out.length);
     a.equal(row.part,prefix-Math.trunc(prior/q.d)*q.d*10);
     a.equal(row.q,Number(out[j]));a.equal(row.q,Math.trunc(prefix/q.d)%10);
     a.equal(row.product,row.q*q.d);a.equal(row.rest,prefix%q.d);
     a.equal(row.part-row.product,row.rest);a.ok(row.rest>=0&&row.rest<q.d);
     previous=row.i;if(row.rest)regroup=true;
   }
   counts.regroup+=regroup;
   a.equal(q.rows.at(-1).rest,0);a.equal(previous,digits.length-1);
 }
}
function exercise(q,bad){
 const w=GP.startWork();
 a.equal(GP.check(q,w),'empty');
 a.deepEqual(w.miss,[false,false,false,false]);
 let n=0;
 while(!w.done){
   a.ok(++n<=6);
   const k=GP.expected(q,w);
   const pts=w.points;
   if(bad){
     w.fields=Object.fromEntries(Object.entries(k).map(([f,v])=>[f,f==='direction'?'right':'99999']));
     for(let i=0;i<3;i++){
       a.equal(GP.check(q,w),'retry');a.equal(w.points,pts);
       for(const f of Object.keys(k))a.ok(GP.hint(q,{...w,focus:f}).length>4);
       a.equal(w.step,n-1);
     }
   }
   w.fields={...k};
   if('answer' in k)w.fields.answer='00'+k.answer+(k.answer.includes('.')?'00':'.00');
   const state=GP.check(q,w);
   a.ok(['next','done'].includes(state));a.ok(w.points>=pts);
 }
 a.equal(w.points,bad?0:4);
 const previous=JSON.stringify(w);a.equal(GP.check(q,w),'closed');a.equal(JSON.stringify(w),previous);
 counts[bad?'retries':'clean']++;
}
for(const [s,d,r] of [['8.64',4,'2.16'],['12.75',5,'2.55'],['2.48',4,'0.62'],['4.08',4,'1.02'],['7.28',4,'1.82'],['9.45',3,'3.15'],['84.96',4,'21.24'],['0.6',3,'0.2'],['1.08',9,'0.12']]){
 const q=GP.divide(+r.replace('.',''),r.split('.')[1].length,d);a.equal(q.a,s);a.equal(q.answer,r);
}
for(const [s,exp,r] of [['63.4',2,'0.634'],['782',1,'78.2'],['45.6',3,'0.0456'],['0.84',1,'0.084'],['305.2',2,'3.052'],['9',3,'0.009']]){
 a.equal(GP.power(+s.replace('.',''),(s.split('.')[1]||'').length,exp,0).answer,r);
}
for(let seed=0;seed<5000;seed++){
 for(const mode of ['long','power','mixed']){
   const qs=GP.questions(seed*503+31,mode);
   a.equal(qs.length,21);a.equal(new Set(qs.map(q=>q.a+'/'+q.d)).size,21);
   for(const q of qs){
     verify(q);
     if(seed<100){exercise(q,false);exercise(q,true)}
   }
   if(mode!=='mixed'){a.ok(qs.every(q=>q.type===mode));continue}
   a.equal(qs.filter(q=>q.type==='power').length,10);
   for(let j=0;j<21;j+=3){a.equal(new Set(qs.slice(j,j+3).map(q=>q.type)).size,2);counts.coverage++}
   a.equal(new Set(qs.filter(q=>q.type==='long').map(q=>q.d)).size,8);
 }
}
for(const s of ['.','','-2','0x01','2e4','1.0.0','2,300','Infinity'])a.equal(GP.normalize(s),null);
for(const s of ['.7','0.7','00.700000'])a.equal(GP.normalize(s),'0.7');
for(const k of ['part','q','product','rest','answer']){
 const w=GP.startWork(),q=GP.divide(182,2,4);
 while(!w.done){
   const exp=GP.expected(q,w);w.fields={...exp};
   if(k in exp){w.fields[k]='91';a.equal(GP.check(q,w),'retry');a.equal(Object.keys(w.ok).length,Object.keys(exp).length-1);w.fields[k]=exp[k]}
   GP.check(q,w);
 }
 a.equal(w.points,3);
}
for(const tr of GP.tracks){
 const {loc,len}=tr.path;
 for(let i=0;i<2000;i++){
   const s=i/2000,[x,y]=loc(s),[xx,yy]=loc(s+1/2000);
   a.ok(x>=70&&y>=70&&x<=1130&&y<=650);
   a.ok(Math.abs(Math.hypot(xx-x,yy-y)-len/2000)<.02);
 }
 a.deepEqual(loc(4),[520,109]);
 for(let k=0;k<4;k++)for(let v=0;v<32;v++){
    const run=n=>GP.runCar(619,tr.id,{id:0,start:3,levels:[8,8,8,8].map((x,j)=>j===k?n:x)},['attack','pit','attack'],false);
    const s=run(v),up=run(v+1);
    a.ok(up.finish<s.finish);if(k===3)a.ok(up.service<s.service);counts.upgrades++;
 }
}
function close(x,y){a.ok(Math.abs(x-y)<1e-7,[x,y].join(' vs '))}
for(let k=0;k<200;k++){
 const seed=k*619+4,history=[],pts=Array(8).fill(0);
 for(let r=0;r<7;r++){
   const ratings=GP.invest([0,0,0,0],(k%13)*(r+1),GP.tune);
   const pace=['steady','attack','save'],cmd=[pace[k%3],k%2?'pit':'stay',pace[Math.floor(k/3)%3]];
   const cars=GP.run(seed,r,ratings,cmd),tr=GP.tracks[r];
   const me=cars[0],report=GP.result(cars),events=GP.passes(cars);
   a.equal(report.start,GP.gridFor(seed,r).indexOf(0)+1);a.deepEqual(cmd,me.choices);
   a.deepEqual(GP.finishOrder(cars),GP.finishOrder(GP.run(seed,r,ratings,cmd,false)));
   a.equal(report.overtakes,events.length);counts.passes+=events.length;
   for(const e of events){
     const m=GP.at(me,e.t),o=GP.at(cars[e.id],e.t);
     close(m.s,o.s);a.ok(!m.inLane&&!o.inLane);
     a.ok(GP.at(me,e.t-.000001).s<GP.at(cars[e.id],e.t-.000001).s);
     a.ok(GP.at(me,e.t+.000001).s>GP.at(cars[e.id],e.t+.000001).s);
   }
   close(report.avg,me.finish/4);close(GP.sum(report.laps),me.finish);
   close(report.best,Math.min(...report.laps));close(report.grip,Math.max(0,100-me.knots.at(-1).w));
   close(report.points,[12,9,7,5,4,3,2,1][report.rank-1]);
   for(const car of cars){
     for(let i=1;i<car.knots.length;i++){
       const n=car.knots[i],p=car.knots[i-1];
       a.ok(n.s>=p.s&&n.t>p.t);
       if(n.s===p.s)close(n.t-p.t,car.service);
     }
     car.times.forEach((t,j)=>close(GP.at(car,t).s,j+1));
     if(car.service){
       counts.stops++;const a1=GP.at(car,car.boxIn+.00001),a2=GP.at(car,car.boxOut-.00001);
       a.ok(a1.stopped&&a2.stopped&&a1.inLane&&a2.inLane);close(a1.s,a2.s);
       close(car.boxOut-car.boxIn,car.service);close(GP.at(car,car.boxOut).w,0);
     }
   }
   const end=Math.max(...report.clock);
   a.ok(end>30&&end<45);
   a.deepEqual(GP.snapshot(cars,0).map(c=>c.id),GP.gridFor(seed,r));
   a.deepEqual(GP.snapshot(cars,end).map(c=>c.id),report.order);
   const lanes=k<10?art.lanes(cars,tr):null;
   for(let t=0;t<end;t+=lanes?.05:.47){
     const positions=GP.snapshot(cars,t);
     a.equal(new Set(positions.map(c=>c.id)).size,8);
     positions.forEach((pos,i)=>{
       counts.positions++;
       if(i>0)a.ok(pos.s<=positions[i-1].s);
       if(!lanes||pos.finished)return;
       const d=art.position(tr,lanes,pos.id,pos.s,t),[x,y]=tr.path.loc(pos.s);
       close((d.x-x)*Math.cos(d.angle)+(d.y-y)*Math.sin(d.angle),0);
       a.ok(d.x>0&&d.x<1200&&d.y>0&&d.y<720&&Math.abs(d.offset)<=104.01);
       if(!pos.inLane)a.ok(Math.abs(d.offset)<52,JSON.stringify({r,k,t,pos,d}));
       counts.poses++;
     });
   }
   if(r===4&&me.service){
     const dry=GP.runCar(seed,r,me,[cmd[0],'stay',cmd[2]],false);
     a.ok(report.laps[3]<dry.times[3]-dry.times[2]);counts.rainStops++;
   }
   report.order.forEach((id,i)=>pts[id]+=[12,9,7,5,4,3,2,1][i]);
   history.push(report);counts.races++;
 }
 const board=GP.standings(history);board.forEach((c,j)=>{a.equal(c.points,pts[c.id]);if(j)a.ok(c.points<=board[j-1].points)});
 a.equal(GP.sum(pts),301);
}
console.log(JSON.stringify(counts,null,2));
