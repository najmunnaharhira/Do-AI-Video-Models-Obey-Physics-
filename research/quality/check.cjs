"use strict";
function need(ok,msg){if(!ok)throw Error(msg)}
function archive(md,focus){
 const rows=md.split("\n").filter(l=>l.startsWith("| [ARCH")).map(l=>l.split("|").map(v=>v.trim()));
 const ids=new Set(rows.map(r=>r[1].match(/ARCH-\d+/)[0]));
 need(ids.size===62&&rows.length===62,"archive IDs");
 const f=focus.trim().split("\n").slice(1).map(l=>l.split(","));
 need(f.length===5&&new Set(f.map(r=>r[0])).size===5&&f.every(r=>ids.has(r[0])),"focus IDs");
 const sum=i=>f.reduce((n,r)=>n+Number(r[i]),0);
 const out={};
 for(const method of ["All","Local grid","Drive frames"]){
  const x=rows.filter(r=>method==="All"||r[3]===method).map(r=>Number(r[2])).sort((a,b)=>a-b);
  need(x.every(v=>v>0)&&x.length,"duration");
  out[method]={n:x.length,seconds:+x.reduce((a,b)=>a+b,0).toFixed(2),median:(x[Math.floor((x.length-1)/2)]+x[Math.floor(x.length/2)])/2,min:x[0],max:x.at(-1)};
 }
 return {duration:out,focusSeconds:+sum(5).toFixed(2),presentations:[sum(7),sum(11),sum(12)]};
}
function interval(k,n){
 if(!n)return null;
 const z=1.959964,p=k/n,b=z*z/n,h=z*Math.sqrt((p*(1-p)+b/4)/n);
 return [Math.max(0,(p+b/2-h)/(1+b)),Math.min(1,(p+b/2+h)/(1+b))];
}
function analyse(plan,records){
 const slots=new Map(plan.requests.map(r=>[r.planned_id,r]));
 const tasks=Object.keys(plan.prompts).filter(k=>k.endsWith("-plain")).map(k=>k.split("-")[0]);
 need(slots.size===264&&tasks.length===11&&new Set(plan.requests.map(r=>[r.provider_label,r.task,r.arm,r.replicate].join("/"))).size===264,"plan");
 const seen=new Set(),requests=new Set(),versions=new Map();
 for(const r of records){
  const s=slots.get(r.id);
  need(s&&!seen.has(r.id)&&r.version?.trim()&&r.request?.trim()&&!requests.has(r.request),"identity");
  need(r.prompt===plan.prompts[s.prompt_id]&&r.cohort==="primary","prompt or cohort");
  need(["provider_failure","unassessable","unknown","pass","fail"].includes(r.status),"status");
  seen.add(r.id);requests.add(r.request);
  const key=JSON.stringify([s.provider_label,r.version]);
  if(!versions.has(key))versions.set(key,[]);
  versions.get(key).push({...s,status:r.status});
 }
 const result=[];
 for(const [key,rows] of versions){
  const cells=[],diff=[];
  for(const t of tasks){
   const [p,d]=["plain","detailed"].map(arm=>{
    const a=rows.filter(x=>x.task===t&&x.arm===arm);
    const count=s=>a.filter(x=>x.status===s).length;
    const N=a.length,U=count("unknown"),P=count("pass"),A=P+count("fail"),D=A+count("unassessable");
    const c={task:t,arm,N,U,P,A,D,delivery:U||!N?null:D/N,assessability:U||!D?null:A/D,conditional:U||!A?null:P/A,
      yieldBounds:N?[P/N,(P+U)/N]:null,wilson:U?null:interval(P,N)};
    cells.push(c);return c.yieldBounds;
   });
   if(p&&d)diff.push([t[0],d[0]-p[1],d[1]-p[0]]);
  }
  const bounds=diff.length===11?[1,2].map(i=>["M","F","O"].reduce((tot,g)=>{
   const a=diff.filter(x=>x[0]===g);return tot+a.reduce((n,x)=>n+x[i],0)/a.length/3;
  },0)):null;
  result.push({key,cells,bounds});
 }
 return {issued:seen.size,unmatchedPlanIds:[...slots.keys()].filter(k=>!seen.has(k)),result};
}
function agreement(pairs){
 const a=pairs.filter(p=>!p.includes(null));
 need(pairs.every(p=>p.length===2&&p.every(v=>v===null||Number.isInteger(v))),"ordinal pairs");
 const n=a.length;
 if(!n)return {n,total:pairs.length,exact:null,kappa:null};
 const obs=a.reduce((s,[x,y])=>s+Math.abs(x-y),0)/n;
 const exp=a.reduce((s,[x])=>s+a.reduce((u,[,y])=>u+Math.abs(x-y),0),0)/(n*n);
 return {n,total:pairs.length,exact:a.filter(([x,y])=>x===y).length/n,kappa:exp?1-obs/exp:null};
}
function test(plan){
 const mock=plan.requests.map(s=>({id:s.planned_id,request:s.planned_id,version:"fixture",cohort:"primary",prompt:plan.prompts[s.prompt_id],status:s.arm==="plain"?"fail":"pass"}));
 const run=x=>analyse(plan,x).result;
 need(run(mock).length===4&&run(mock).every(r=>r.bounds.every(x=>x===1)),"contrast");
 need(run(mock.slice(0,1))[0].bounds===null,"missing");
 need(run(mock.map(r=>({...r,status:"unknown"}))).every(r=>r.bounds.join()==="-1,1"),"unknown");
 for(const bad of [[mock[0],mock[0]],[{...mock[0],prompt:"changed"}],[{...mock[0],cohort:"pilot"}]]){
  let rejected=false;try{run(bad)}catch{rejected=true}need(rejected,"invalid input");
 }
 need(agreement([[1,1]]).kappa===null&&agreement([[0,1],[1,0],[null,1]]).kappa===-1,"agreement");
 need(Math.abs(interval(3,3)[0]-.4385)<.001,"Wilson");
}

if(typeof require==="function" && require.main===module){
 const fs=require("node:fs"),root=__dirname+"/../";
 const read=p=>fs.readFileSync(p,"utf8");
 const plan=JSON.parse(read(root+"data/proposed_order.json"));
 test(plan);
 const output={archive:archive(read(root+"R04_screening.md"),read(root+"data/archive_focus.csv")),tests:"synthetic checks passed"};
 if(process.argv[2]){
  const input=JSON.parse(read(process.argv[2]));
  output.analysis=analyse(plan,input.records);
  output.agreement=Object.fromEntries(Object.entries(input.dimensions).map(([key,x])=>[key,agreement(x)]));
 }
 console.log(JSON.stringify(output,null,2));
}
