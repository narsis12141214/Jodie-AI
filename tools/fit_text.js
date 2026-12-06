// text overflow (text taller than its box) and slack (box far taller than text) per text element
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
  document.querySelectorAll('.se-t').forEach(t=>{
    if(!vis(t)||t.textContent.trim().length<2) return;
    const box=t.parentElement; const bh=box.getBoundingClientRect().height; const th=t.scrollHeight;
    const sid=box.getAttribute('data-sid')||box.className;
    if(th>bh+6) out.push(`OVERFLOW ${sid}: text ${Math.round(th)}px in box ${Math.round(bh)}px: ${t.textContent.trim().slice(0,50)}`);
    else if(bh>120&&th<bh*0.55&&t.textContent.trim().split(/\s+/).length>3) out.push(`SLACK ${sid}: text ${Math.round(th)}px in box ${Math.round(bh)}px: ${t.textContent.trim().slice(0,50)}`);
  });
  return out;});
 console.log(res.join('\n')||'clean'); await b.close();})();
