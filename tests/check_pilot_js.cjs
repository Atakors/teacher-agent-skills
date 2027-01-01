/* Executes the actual inline dashboard JS under a small DOM test double.
 * This is event/state QA, not a real browser compatibility or visual test. */
const assert = require('node:assert/strict');
const vm = require('node:vm');
const fs=require('node:fs');
const path=require('node:path');
const html=fs.readFileSync(path.join(__dirname,'../pilot/pilot-dashboard.html'),'utf8');
const raw=html.match(/<script id="data" type="application\/json">(.*?)<\/script>/s)[1];
const script=html.match(/<script>\s*(.*?)<\/script>/s)[1];
const ids={}, stateStore={}, downloads=[];
class Elem {
 constructor(tag='div'){this.tag=tag;this.children=[];this.events={};this.value='';this.textContent='';}
 set id(v){this._id=v;ids[v]=this} get id(){return this._id}
 append(...children){this.children.push(...children)}
 replaceChildren(...children){this.children=children}
 setAttribute(){}
 addEventListener(name,fn){this.events[name]=fn}
 click(){if(this.events.click)this.events.click({target:this});if(this.tag==='a')downloads.push({href:this.href,name:this.download})}
 select(){}
 remove(){}
}
const document={getElementById:id=>ids[id],createElement:tag=>new Elem(tag),createTextNode:t=>t,body:new Elem('body'),execCommand:()=>true};
for(const id of ['summary','passed','failed','pending','blocked','gate','grade','run','filter','notice','export','import','file','print','reset','cards','data']){const n=new Elem();n.id=id}
ids.data.textContent=raw;ids.grade.value='All grades';ids.run.value='first';ids.filter.value='all';
let confirms=true;const blobs=[];
const ctx=vm.createContext({document,console,localStorage:{getItem:k=>stateStore[k]||null,setItem:(k,v)=>{stateStore[k]=v}},navigator:{clipboard:{writeText:async()=>{}}},confirm:()=>confirms,window:{print:()=>{}},Blob,URL:{createObjectURL:b=>{blobs.push(b);return 'blob:mock'},revokeObjectURL:()=>{}},setTimeout:f=>f()});
vm.runInContext(script,ctx);
const set=(id,value)=>{ids[id].value=value;ids[id].events.change({target:ids[id]})};
const text=id=>ids[id].textContent;
const check=(cond,msg)=>{assert.ok(cond,msg);console.log('PASS:',msg)};
check(ids.cards.children.length===16&&text('pending')===61&&text('blocked')===53,'Initial all 16 cases pending, all critical blocked');
set('grade','3PS');check(ids.cards.children.length===6,'Grade filter');set('grade','All grades');
set('P01-0','pass');set('P01-1','fail');
check(text('passed')===1&&text('failed')===1&&text('pending')===59&&text('blocked')===52,'Status updates');
set('filter','fail');check(ids.cards.children.length===1,'Failure filter');set('filter','all');
set('run','retest');check(text('passed')===0&&text('failed')===0,'Retest separate');
set('P01-0','fail');set('P01-1','pass');check(text('gate').startsWith('Classroom-readiness gate: 60'),'Retest fail supersedes earlier pass');
set('P01-0','pass');check(text('gate').startsWith('Classroom-readiness gate: 59'),'Retest pass closes initial fail');
ids.export.click();
(async()=>{
 const d=JSON.parse(await blobs[0].text());
 check(d.schema==='aitadz-skills-pilot-1'&&downloads[0].name==='teacher-agent-skills-pilot-review.json'&&d.runs.first.P01[1]==='fail'&&d.runs.retest.P01[1]==='pass','Download retains first and retest results');
 let event={target:{files:[{size:20,text:async()=>'{bad'}],value:'bad.json'}};
 await ids.file.events.change(event);
 check(text('notice').includes('Invalid')&&ids['P01-1'].value==='pass','Invalid import preserves state');
 confirms=true;
 event={target:{files:[{size:JSON.stringify(d).length,text:async()=>JSON.stringify(d)}],value:'good.json'}};
 await ids.file.events.change(event);
 check(text('notice')==='Review loaded.'&&ids['P01-1'].value==='pass','Valid import restores state');
 confirms=false;ids.reset.click();check(ids['P01-0'].value==='pass','Reset cancellation safe');
 confirms=true;ids.reset.click();check(ids['P01-0'].value==='pending'&&text('gate').startsWith('Classroom-readiness gate: 61'),'Confirmed reset clears both runs');
 check(Object.values(JSON.parse(Object.values(stateStore)[0]).runs.first).flat().every(x=>x==='pending'),'Local storage reflects confirmed reset');
 // Old pass must never hide a later fail even if every other check passed.
 for (const c of JSON.parse(raw))for(let i=0;i<c.checks.length;i++)set(c.id+'-'+i,'pass');
 set('run','first');
 for (const c of JSON.parse(raw))for(let i=0;i<c.checks.length;i++)set(c.id+'-'+i,'pass');
 set('run','retest');
 check(text('gate').includes('STILL required'),'All checklist passes do not imply classroom approval');
 set('P01-0','fail');check(text('gate').startsWith('Classroom-readiness gate: 1'),'Fresh failure reopens gate');
 console.log('15 dashboard event/state assertions passed (DOM test double, not browser).');
})().catch(e=>{console.error(e);process.exit(1)});
