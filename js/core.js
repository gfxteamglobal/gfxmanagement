/* ===== CORE: shared by every page (helpers, logo, menu, reveal + count-up animations) ===== */
/* compatibility for older browsers (Safari < 14 etc.) */
if(!Promise.any)Promise.any=ps=>new Promise((res,rej)=>{let n=ps.length;if(!n)return rej(new Error("none"));ps.forEach(p=>Promise.resolve(p).then(res,()=>{if(--n===0)rej(new Error("all rejected"));}));});
/* ---------- helpers ---------- */
const DAY=864e5,$=(q,r=document)=>r.querySelector(q);
const reduce=matchMedia("(prefers-reduced-motion:reduce)").matches;
const today=new Date();today.setHours(0,0,0,0);
const D=s=>new Date(s+"T00:00:00");
const sum=(a,k)=>a.reduce((t,x)=>t+x[k],0);
const usd=v=>(v<0?"−":"")+"$"+Math.abs(v).toLocaleString("en-US",{maximumFractionDigits:0});
const pct=v=>v===null?"—":(v>0?"+":v<0?"−":"")+Math.abs(v).toLocaleString("en-US",{maximumFractionDigits:0})+"%";
const acc2=n=>"Account "+String(n).padStart(2,"0");
const dstr=s=>s?D(s).toLocaleDateString("en-GB",{day:"numeric",month:"short",year:"numeric"}):"—";

/* ---------- logo ---------- */
document.querySelectorAll(".logo").forEach(a=>{
  a.innerHTML=`<span class="gfx" style="--m:url(${LOGO.all})">`+["g","f","xa","xb","xs"].map(k=>`<img class="${k}" src="${LOGO[k]}" alt="" draggable="false">`).join("")+`</span>`;
});
/* footer logo replays its entrance when scrolled into view */
(function(){const f=$("footer .gfx");f.style.visibility="hidden";
  new IntersectionObserver((es,o)=>{if(es[0].isIntersecting){f.style.visibility="";o.disconnect();}},{threshold:.5}).observe(f);})();

/* ---------- accounts ---------- */
function makeAccounts(raw){
  const list=[];
  ["flip","normal"].forEach(type=>(raw[type]||[]).forEach((r,i)=>list.push({type,i,start:r[0],end:r[1],closed:r[2]==="C",deposit:r[3],balance:r[4]})));
  list.sort((a,b)=>a.start<b.start?-1:a.start>b.start?1:(a.type===b.type?a.i-b.i:a.type==="flip"?-1:1));
  const arr=list.map((a,k)=>{
    const known=a.balance!==null&&a.balance!==undefined,profit=known?a.balance-a.deposit:null;
    const end=a.closed&&a.end?D(a.end):today,state=a.closed?"closed":"progress";
    let label="In progress",cls="live";
    if(a.closed&&known){
      cls="";
      if(a.balance<=0){label="Blown";cls="neg"}
      else if(a.balance>a.deposit)label=a.type==="flip"?"Flipped":"Completed";
      else if(a.balance===a.deposit)label="Break-even";
      else{label="Loss";cls="neg"}
    }else if(a.closed){label="Closed";cls=""}
    const cn=CLIENT_OF[k+1]||null;
    return {...a,n:k+1,id:"Account "+String(k+1).padStart(2,"0"),client:cn,clientId:cn?"Client "+String(cn).padStart(2,"0"):"",state,label,cls,profit,
      roi:known?profit/a.deposit*100:null,mult:known?a.balance/a.deposit:null,
      days:Math.max(1,Math.round((end-D(a.start))/DAY)+1),restartOf:RESTART_OF[k+1]||null,restartedAs:null};
  });
  arr.forEach(a=>{if(a.restartOf&&arr[a.restartOf-1])arr[a.restartOf-1].restartedAs=a.n;});
  return arr;
}
function calc(set){
  const m=set.filter(a=>a.profit!==null),dep=sum(set,"deposit"),bal=set.reduce((t,a)=>t+(a.balance??0),0);
  const done=m.filter(a=>a.state==="closed"),wins=done.filter(a=>a.profit>0);
  const gp=sum(wins,"profit"),gl=-sum(done.filter(a=>a.profit<0),"profit");
  return {count:set.length,done:done.length,prog:set.filter(a=>a.state==="progress").length,
    unreported:set.length-m.length,dep,bal,profit:bal-dep,roi:dep?(bal-dep)/dep*100:0,mult:dep?bal/dep:0,
    win:wins.length,rate:done.length?wins.length/done.length*100:null,pf:gl?gp/gl:null,
    avgDays:done.length?sum(done,"days")/done.length:null,best:[...m].sort((a,b)=>b.roi-a.roi)[0]};
}

/* ---------- state + render ---------- */
let A=[],F=[],view=[],fSort="n",srcNote="";
const statHTML=c=>`<div class="stat rv"><div class="v ${c[2]||""}">${c[0]}</div><div class="l">${c[1]}</div></div>`;
/* ---------- nav ---------- */
const links=$("#links"),burger=$("#burger");
function menu(o){links.classList.toggle("open",o);burger.setAttribute("aria-expanded",o);burger.textContent=o?"Close":"Menu";}
burger.onclick=()=>menu(!links.classList.contains("open"));
links.onclick=e=>{if(e.target.tagName==="A")menu(false);};
addEventListener("click",e=>{if(!e.target.closest("nav"))menu(false);});
addEventListener("keydown",e=>{if(e.key==="Escape")menu(false);});
/* highlight the current page in the menu (data-page on <body> matches data-p on the link) */
const here=document.body.dataset.page;
links.querySelectorAll("a").forEach(a=>{if(a.dataset.p===here)a.classList.add("on");});
if(here==="home"&&$("#overview")){
  const hm=links.querySelector('[data-p="home"]'),ov=links.querySelector('[data-p="overview"]');
  new IntersectionObserver(es=>es.forEach(x=>{ov.classList.toggle("on",x.isIntersecting);hm.classList.toggle("on",!x.isIntersecting);}),{rootMargin:"-45% 0px -54% 0px"}).observe($("#overview"));
}
/* ---------- reveal + count-up ---------- */
function animateNum(el){
  const fin=el.dataset.final;if(fin==null)return;cancelAnimationFrame(el._r);
  if(reduce){el.textContent=fin;return;}
  const re=/(#?)(\d[\d,]*\.?\d*)/g,toks=[];let m;
  while((m=re.exec(fin)))toks.push({i:m.index,len:m[0].length,skip:m[1]==="#",n:parseFloat(m[2].replace(/,/g,"")),dec:(m[2].split(".")[1]||"").length,comma:m[2].includes(",")});
  const hold=document.createElement("span"),ghost=document.createElement("span"),run=document.createElement("span");
  hold.className="cnt";ghost.textContent=fin;ghost.className="ghost";run.setAttribute("aria-hidden","true");
  hold.appendChild(ghost);hold.appendChild(run);el.textContent="";el.appendChild(hold);
  const t0=performance.now();
  (function f(t){
    const p=Math.max(0,Math.min(1,(t-t0)/1700)),e=1-Math.pow(1-p,4);let out="",last=0;
    toks.forEach(k=>{const s=fin.slice(k.i,k.i+k.len),hash=s[0]==="#"?"#":"",body=s.replace("#","");
      out+=fin.slice(last,k.i)+hash+(k.skip?body:(k.n*e).toLocaleString("en-US",{minimumFractionDigits:k.dec,maximumFractionDigits:k.dec,useGrouping:k.comma}));last=k.i+k.len;});
    if(p<1){run.textContent=out+fin.slice(last);el._r=requestAnimationFrame(f);}else el.textContent=fin;
  })(t0);
}
const ioN=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){animateNum(x.target);ioN.unobserve(x.target);}}),{threshold:.6});
const io=new IntersectionObserver(es=>es.forEach(x=>{if(!x.isIntersecting)return;x.target.classList.add("in");io.unobserve(x.target);}),{threshold:.12});
function observe(){document.querySelectorAll(".rv:not(.in),.rc:not(.in)").forEach(el=>io.observe(el));}

/* ---------- live Google Sheet ---------- */
function fetchTab(tab){
  return new Promise((ok,fail)=>{
    const cb="gfx_"+Math.random().toString(36).slice(2),s=document.createElement("script");
    const clean=()=>{delete window[cb];s.remove();clearTimeout(t);};
    const t=setTimeout(()=>{clean();fail(new Error("timeout"));},12000);
    window[cb]=r=>{clean();r&&r.status==="ok"?ok(r.table.rows):fail(new Error("sheet error"));};
    s.onerror=()=>{clean();fail(new Error("network"));};
    s.src=`https://docs.google.com/spreadsheets/d/${SHEET_ID}/gviz/tq?tqx=${encodeURIComponent("out:json;responseHandler:"+cb)}&sheet=${encodeURIComponent(tab)}&tq=${encodeURIComponent("select B,C,D,E,F")}&headers=0`;
    document.head.appendChild(s);
  });
}
function iso(v){
  if(v==null)return null;
  if(typeof v==="string"){const m=v.match(/Date\((\d+),(\d+),(\d+)/);if(m)return `${m[1]}-${String(+m[2]+1).padStart(2,"0")}-${String(+m[3]).padStart(2,"0")}`;return /^\d{4}-\d{2}-\d{2}/.test(v)?v.slice(0,10):null;}
  if(v instanceof Date)return `${v.getFullYear()}-${String(v.getMonth()+1).padStart(2,"0")}-${String(v.getDate()).padStart(2,"0")}`;
  return null;
}
function parseRows(rows){
  const out=[];
  rows.forEach(r=>{
    const c=r.c||[],start=iso(c[0]&&c[0].v),dep=c[3]&&c[3].v;if(!start||typeof dep!=="number")return;
    const closed=String(c[2]&&c[2].v||"").trim().toLowerCase()==="closed",bal=c[4]&&typeof c[4].v==="number"?c[4].v:null;
    out.push([start,closed?iso(c[1]&&c[1].v):null,closed?"C":"O",dep,bal]);
  });
  return out;
}
async function refresh(){
  try{const [f,nn]=await Promise.all([fetchTab(TABS.flip),TABS.normal?fetchTab(TABS.normal).catch(()=>[]):[]]);srcNote="Live data from the tracker sheet · refreshed "+new Date().toLocaleTimeString("en-GB",{hour:"2-digit",minute:"2-digit"});build({flip:parseRows(f),normal:parseRows(nn)});}
  catch(e){srcNote="Could not reach the tracker sheet; showing the last available data.";$("#src").textContent=srcNote;}
}


/* runs at the end of every page */
function commonInit(){const y=$("#yr");if(y)y.textContent=today.getFullYear();observe();}
