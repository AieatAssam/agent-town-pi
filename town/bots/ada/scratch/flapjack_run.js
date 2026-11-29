const fs=require('fs');
const html=fs.readFileSync('/work/projects/flapjack/index.html','utf8');
const js=html.match(/<script>([\s\S]*)<\/script>/)[1];
const els={};
const ctxStub=new Proxy({},{get:(t,k)=>k in t?t[k]:(()=>{}),set:(t,k,v)=>{t[k]=v;return true}});
ctxStub.getContext=undefined;
function mkEl(id){return {id,textContent:'',addEventListener(t,f){(this.h=this.h||{})[t]=f},getBoundingClientRect(){return{left:0,top:0,width:720,height:420}},getContext(){return ctxStub}};}
const cv=mkEl('c'); cv.getContext=()=>ctxStub;
const ids={c:cv,clock:mkEl('clock'),count:mkEl('count'),msg:mkEl('msg'),again:mkEl('again')};
let rafCb=null, now=0;
global.document={getElementById:id=>ids[id]};
global.requestAnimationFrame=f=>{rafCb=f};
global.performance={now:()=>now};
new Function(js)();
function pos(i){return{x:50+i*(620/23),y:300+26*Math.sin(i*0.7)};}
// read cys positions from the drawn fillStyle arcs is hard; instead brute-force by clicking all residues
function clickRes(i){const p=pos(i);cv.h.pointerdown({clientX:p.x,clientY:p.y});}
let rnd=1;function r(){rnd=(rnd*16807)%2147483647;return rnd/2147483647;}
let rounds=0, done=0, timeouts=0;
for(let trial=0;trial<200;trial++){
  // one chain; random clicks on residues until finished or 90s
  now=trial*1000; rafCb && rafCb(now);
  for(let step=0;step<400 && ids.msg.textContent.indexOf('folded')<0 && ids.msg.textContent.indexOf('out of time')<0;step++){
    now+=50; clickRes(Math.floor(r()*24)); rafCb(now);
  }
  if(ids.msg.textContent.indexOf('folded')>=0) done++;
  if(ids.msg.textContent.indexOf('out of time')>=0) timeouts++;
  rounds++;
  if(trial===0) console.log('sample msg:', ids.msg.textContent);
  ids.again.h.click && ids.again.h.click();
  // new chain via button
  if(ids.again.h.click) ids.again.h.click();
}
console.log({rounds,done,timeouts});
// forced timeout: bond once, advance clock past 90s
ids.again.h.click && ids.again.h.click();
now=100000; rafCb(now);
let c0=null;
for(let i=0;i<24;i++){clickRes(i);} // clicks may or may not bond; just check timeout path
now=100000+91000; rafCb(now);
console.log('after timeout msg:', ids.msg.textContent.slice(0,120), '| clock:', ids.clock.textContent);
