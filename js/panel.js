/* ===== ACCOUNT RECORD PANEL + MT5 screenshots (home + accounts pages) ===== */
/* ---------- screenshots: Results/AC<n>/IMG.<ext> ---------- */
const shotCache={};
const probe=u=>new Promise(r=>{const i=new Image();i.onload=()=>r(true);i.onerror=()=>r(false);i.src=u;});
const shotPath=n=>`${IMG_DIR}/${IMG_FOLDER}${n}/${IMG_NAME}.${IMG_EXTS[0]}`;
let shotExt=IMG_EXTS[0];
/* resolves with the first address that loads, without waiting for the failures */
const firstOk=urls=>Promise.any(urls.map(u=>probe(u).then(ok=>ok?u:Promise.reject()))).catch(()=>null);
async function findShot(n){
  const dir=`${IMG_DIR}/${IMG_FOLDER}${n}/`,usual=`${dir}${IMG_NAME}.${shotExt}`;
  if(await probe(usual))return [usual];
  let hit=await firstOk(IMG_EXTS.filter(x=>x!==shotExt).map(x=>`${dir}${IMG_NAME}.${x}`));
  if(hit){shotExt=hit.split(".").pop();return [hit];}
  const folders=[`${IMG_FOLDER}${n}`,`${IMG_FOLDER.toLowerCase()}${n}`,`${IMG_FOLDER}${String(n).padStart(2,"0")}`,`${IMG_FOLDER} ${n}`],urls=[];
  folders.forEach(f=>[IMG_NAME,IMG_NAME.toLowerCase()].forEach(m=>IMG_EXTS.forEach(x=>urls.push(`${IMG_DIR}/${encodeURI(f)}/${m}.${x}`))));
  hit=await firstOk(urls);
  return hit?[hit]:[];
}
function loadShots(n){
  if(SHOTS[n])return Promise.resolve(SHOTS[n]);
  if(!shotCache[n])shotCache[n]=findShot(n).then(l=>{if(!l.length)delete shotCache[n];return l;});
  return shotCache[n];
}

/* ---------- detail panel ---------- */
const panel=$("#panel"),veil=$("#veil");let cur=0,opener=null;
function openPanel(i,from){
  cur=i;if(from)opener=from;const a=view[i];if(!a)return;
  const d=(k,v,c="")=>`<div><dt>${k}</dt><dd class="${c}">${v}</dd></div>`,known=a.profit!==null;
  let rsn="";
  if(a.restartOf){const p=A[a.restartOf-1],wd=p&&p.balance!=null?p.balance-a.deposit:null;
    rsn=`Round 2 of the same account: ${acc2(a.restartOf)} closed${p&&p.balance!=null?" at "+usd(p.balance):""}, ${wd>0?"profits of "+usd(wd)+" were withdrawn, and ":""}the account restarted with ${usd(a.deposit)}.`;}
  else if(a.restartedAs){const nx=A[a.restartedAs-1],wd=a.balance!=null&&nx?a.balance-nx.deposit:null;
    rsn=`${wd>0?"Profits of "+usd(wd)+" were withdrawn after this round, and the account":"The account"} restarted as ${acc2(a.restartedAs)}.`;}
  panel.innerHTML=`
   <div class="ph"><button id="pc">Close</button><span class="pn"><button id="pp" ${i===0?"disabled":""}>Previous</button><button id="px" ${i===view.length-1?"disabled":""}>Next</button></span></div>
   <h3>${a.id}</h3>
   <p class="sub">${a.clientId?"<b>"+a.clientId+"</b> · ":""}${a.type==="flip"?"Flip account":"Normal management"} · ${a.label}</p>
   <dl class="pd">
     ${d("Start date",dstr(a.start))}${d("End date",a.state==="closed"&&a.end?dstr(a.end):"In progress")}
     ${d("Duration",a.days+(a.days===1?" day":" days")+(a.state==="closed"?"":" so far"))}${d(a.restartOf?"Restarted with":"Initial deposit",usd(a.deposit))}
     ${d(a.state==="closed"?"Final balance":"Current balance",known?usd(a.balance):"Not yet reported")}
     ${d(known&&a.profit<0?"Net loss":"Net profit",known?usd(a.profit):"—",known&&a.profit<0?"neg":known&&a.profit>0?"pos":"")}
     ${d("ROI",pct(a.roi),a.roi<0?"neg":a.roi>0?"pos":"")}${d("Growth multiple",known?a.mult.toFixed(2)+"×":"—")}
   </dl>
   ${rsn?`<p class="rsn">${rsn}</p>`:""}
   <div class="ev"><h4>MT5 evidence</h4><div id="evBox"><div class="empty">Looking for screenshot…</div></div></div>`;
  panel.classList.add("on");veil.classList.add("on");panel.setAttribute("aria-hidden","false");
  document.body.style.overflow="hidden";if(from){panel.scrollTop=0;$("#pc").focus();}
  loadShots(a.n).then(list=>{
    const box=$("#evBox");if(!box||!view[cur]||view[cur].n!==a.n)return;
    box.innerHTML=list.length?`<div class="g">${list.map((s,k)=>`<figure><button data-src="${s}" aria-label="Enlarge screenshot ${k+1}"><img src="${s}" alt="MT5 screenshot ${k+1} for ${a.id}"></button><figcaption>${a.id} · Evidence ${k+1} of ${list.length}</figcaption></figure>`).join("")}</div>`
      :`<div class="empty">No screenshot found. Expected file: ${shotPath(a.n)}</div>`;
  });
}
function closePanel(){panel.classList.remove("on");veil.classList.remove("on");panel.setAttribute("aria-hidden","true");document.body.style.overflow="";opener&&opener.focus({preventScroll:true});}
panel.onclick=e=>{
  if(e.target.id==="pc")closePanel();
  else if(e.target.id==="pp"&&cur>0)openPanel(cur-1);
  else if(e.target.id==="px"&&cur<view.length-1)openPanel(cur+1);
  const s=e.target.closest("[data-src]");if(s){$("#lb img").src=s.dataset.src;$("#lb").classList.add("on");}
};
veil.onclick=closePanel;$("#lb").onclick=()=>$("#lb").classList.remove("on");
addEventListener("keydown",e=>{
  if(e.key==="Escape"){if($("#lb").classList.contains("on"))$("#lb").classList.remove("on");else if(panel.classList.contains("on"))closePanel();}
  if(panel.classList.contains("on")){if(e.key==="ArrowRight"&&cur<view.length-1)openPanel(cur+1);if(e.key==="ArrowLeft"&&cur>0)openPanel(cur-1);}
});

