const p=require('puppeteer-core');
(async()=>{const url=process.argv[2]; const w=parseInt(process.argv[3],10)||412;
 const b=await p.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:'new'});
 const pg=await b.newPage(); await pg.setViewport({width:w,height:900});
 await pg.goto(url,{waitUntil:'networkidle2',timeout:60000});
 const h=await pg.evaluate(()=>document.body.scrollHeight);
 for(let y=0;y<h;y+=700){await pg.evaluate(y=>window.scrollTo(0,y),y);await new Promise(r=>setTimeout(r,60));}
 await pg.evaluate(()=>{window.scrollTo(0,0);document.querySelectorAll('.tr').forEach(e=>e.classList.add('in'));}); await new Promise(r=>setTimeout(r,1200));
 const res=await pg.evaluate(()=>{
  const u=innerWidth>=768? innerWidth/1440 : innerWidth/320;
  const out=[];
  document.querySelectorAll('[class*="sib-"]').forEach(sec=>{
   const name=(sec.className.match(/sib-[\w-]+/)||[''])[0]; if(!name) return;
   const rs=sec.getBoundingClientRect(); if(rs.height<10||rs.width<10) return;
   const items=[];
   sec.querySelectorAll('[class*="sie-"]').forEach(el=>{
     if(el.closest('[class*="sib-"]')!==sec) return;
     const cls=(el.className.baseVal||el.className||'').toString(); const m=cls.match(/sie-([\w-]+?)(?:-text)?(?:\s|$)/); if(!m) return;
     const cs=getComputedStyle(el); if(cs.display==='none'||cs.visibility==='hidden') return;
     let r=el.getBoundingClientRect(); if(r.width<2||r.height<2) return;
     const t=el.querySelector('.se-t'); let kind='box';
     if(t){const rng=document.createRange(); rng.selectNodeContents(t); const rr=rng.getBoundingClientRect(); if(rr.height>0){r=rr; kind='text';}}
     else if(el.querySelector('img,picture,video')||cs.backgroundImage!=='none') kind='img';
     else if(el.classList.contains('se-t')) return;
     items.push({id:m[1],kind,top:Math.round(r.top-rs.top),bot:Math.round(r.bottom-rs.top)});
   });
   items.sort((a,b)=>a.top-b.top);
   out.push({sec:name,top:Math.round(rs.top+scrollY),height:Math.round(rs.height),hu:Math.round(rs.height/u),items});
  });
  return out;});
 console.log(JSON.stringify(res)); await b.close();})();
