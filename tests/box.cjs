// Check the two division layouts using the actual grading engine from the game.
'use strict';
const fs=require('node:fs'),path=require('node:path'),a=require('node:assert/strict');
const source=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8').split('<script id="engine">')[1].split('</script>')[0];
const G=Function(source+';return GP;')();
const counts={questions:0,boxes:0,carries:0,initialGroups:0,zeros:0,noCarry:0,subunit:0,
  clean:0,corrections:0,dupes:0,hintChecks:0,caseCoverage:{}};
const cases=[[1522,2,6,'91.32','15.22'],[255,2,5,'12.75','2.55'],[62,2,4,'2.48','0.62'],[102,2,4,'4.08','1.02'],[182,2,4,'7.28','1.82'],[2124,2,4,'84.96','21.24'],[6,2,4,'0.24','0.06']];
for(const [n,k,d,x,y] of cases){const q=G.divide(n,k,d);a.equal(q.a,x);a.equal(q.answer,y);verify(q)}
function independent(q) {
 const digits=q.a.replace('.',''), tens=q.a.indexOf('.')>1, rows=[];
 let r=0,str='';
 for(let i=0;i<digits.length;i++){
   const partial=10*r+Number(digits[i]);
   if(!i&&tens&&partial<q.d){r=partial;continue}
   const group=Math.trunc(partial/q.d),product=q.d*group,rest=partial%q.d;
   const common={q:String(group),product:String(product),rest:String(rest)};
   const box={...r?{carry:String(r)}:{},...common},standard={...rows.length?{part:String(partial)}:{},...common};
   if(!rows.length&&r)counts.initialGroups++;
   if(r)counts.carries++;
   else if(rows.length)counts.noCarry++;
   if(!group)counts.zeros++;
   rows.push({box,standard});counts.boxes++;
   str+=group;r=rest;
 }
 a.equal(r,0);
 const k=q.a.split('.')[1].length;
 a.equal(str.slice(0,-k)+'.'+str.slice(-k),q.answer);
 rows.push({box:{answer:q.answer},standard:{answer:q.answer}});return rows;
}
function attempt(q,rows,layout,error) {
 const w={...G.startWork(),layout};
 let lost=-1;
 rows.forEach((row,j)=>{
   const right=row[layout];a.deepEqual(G.expected(q,w),right);a.equal(w.step,j);
   a.equal(G.check(q,w),'empty');a.deepEqual(w.miss,[0,1,2,3].map(i=>lost===i));
   w.fields={...right};
   if(right.answer)w.fields.answer=(q.answer.includes('0.')&&q.answer.startsWith('0.')?q.answer.slice(1):'00'+q.answer)+'0';
   if(error&&j===error[0]){
     const field=error[1];lost={carry:2,part:2,q:0,product:1,rest:2,answer:3}[field];
     const original=right[field];w.fields[field]=original==='0'?'1':'0';
     const hints=[];
     for(let n=1;n<=3;n++){
       a.equal(G.check(q,w),'retry');a.equal(w.step,j);a.equal(w.focus,field);a.equal(w.tries[field],n);
       a.deepEqual(w.miss,[0,1,2,3].map(i=>lost===i));
       a.equal(Object.keys(w.ok).length,Object.keys(right).length-1);
       const h=G.hint(q,w);a.ok(h&& !h.includes('undefined'));hints.push(h);counts.hintChecks++;
     }
     a.equal(new Set(hints).size,3);
     w.fields[field]=original;
     counts.caseCoverage[field]=(counts.caseCoverage[field]||0)+1;
   }
   a.equal(G.check(q,w),j===rows.length-1?'done':'next');
 });
 a.ok(w.done);a.equal(w.points,error?3:4);
 const snapshot=JSON.stringify(w);a.equal(G.check(q,w),'closed');a.equal(snapshot,JSON.stringify(w));counts.dupes++;
 if(error)counts.corrections++;else counts.clean++;
}
function verify(q){
 const rows=independent(q);counts.questions++;
 if(q.answer.startsWith('0.'))counts.subunit++;
 for(const layout of ['box','standard']){
   attempt(q,rows,layout);
   const fields=rows.flatMap((r,i)=>Object.keys(r[layout]).map(k=>[i,k]));
   attempt(q,rows,layout,fields[(counts.questions*11 + Math.floor(counts.questions/4))%fields.length]);
   if(counts.questions<=cases.length)for(const f of fields)attempt(q,rows,layout,f);
 }
}
for(let seed=0;seed<1000;seed++)G.questions(seed,'long').forEach(verify);
a.ok(counts.carries>0&&counts.initialGroups>0&&counts.zeros>0&&counts.noCarry>0&&counts.subunit>0);
console.log(JSON.stringify(counts,null,2));
