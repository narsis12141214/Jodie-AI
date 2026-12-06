const p=require('puppeteer-core');
(async()=>{
 const [url,w]=[process.argv[2],parseInt(process.argv[3],10)];
 const b=await p.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:'new'});
 const pg=await b.newPage(); await pg.setViewport({width:w,height:900});
 await pg.goto(url,{waitUntil:'networkidle2',timeout:60000});
 await pg.evaluate(()=>document.querySelectorAll('.tr').forEach(e=>e.classList.add('in')));
 await new Promise(r=>setTimeout(r,1500));
 const res=await pg.evaluate(()=>{
  const out=[];
  const vis=e=>{const r=e.getBoundingClientRect();const s=getComputedStyle(e);return r.width>0&&r.height>0&&s.visibility!='hidden'&&e.closest('.ss:not(.sactive)')==null};
  document.querySelectorAll('.sb').forEach(sb=>{
   if(!vis(sb))return;
   const br=sb.getBoundingClientRect();
   const ts=[...sb.querySelectorAll('.se-t')].filter(vis).filter(e=>e.textContent.trim().length>1);
   const rs=ts.map(e=>({t:e.textContent.trim().slice(0,40),r:e.getBoundingClientRect()}));
   rs.forEach(a=>{ if(a.r.bottom>br.bottom+2) out.push('BEYOND BLOCK '+sb.id+': '+a.t+' by '+Math.round(a.r.bottom-br.bottom));});
   for(let i=0;i<rs.length;i++)for(let j=i+1;j<rs.length;j++){const a=rs[i].r,c=rs[j].r;
     const ox=Math.min(a.right,c.right)-Math.max(a.left,c.left), oy=Math.min(a.bottom,c.bottom)-Math.max(a.top,c.top);
     if(ox>4&&oy>4) out.push('OVERLAP '+sb.id+': ['+rs[i].t+'] x ['+rs[j].t+'] '+Math.round(oy)+'px');}
  });
  return out;});
 console.log(res.join('\n')||'clean'); await b.close();})();
