const p=require('puppeteer-core');
(async()=>{const b=await p.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:'new'});
 const pg=await b.newPage(); await pg.setViewport({width:1440,height:900}); await pg.goto(process.argv[2],{waitUntil:'networkidle2',timeout:60000});
 await pg.evaluate(()=>document.querySelectorAll('.tr').forEach(e=>e.classList.add('in'))); await new Promise(r=>setTimeout(r,1200));
 const r=await pg.evaluate(()=>{const lum=c=>{const m=c.match(/\d+/g); if(!m) return null; const [r,g,b]=m.map(Number); return (0.299*r+0.587*g+0.114*b)/255;};
  const out=[]; document.querySelectorAll('.se-t a').forEach(a=>{const t=a.textContent.trim(); if(!t) return; const cs=getComputedStyle(a); const c=cs.color; let el=a, bg=null; while(el&&!bg){const b=getComputedStyle(el).backgroundColor; if(b&&b!=='rgba(0, 0, 0, 0)'&&b!=='transparent') bg=b; el=el.parentElement;}
    const textLum=lum(c), bgLum=bg?lum(bg):null; const box=a.closest('.sb'); out.push(`${box?box.id:'?'} | "${t.slice(0,40)}" | text ${c} | bg ${bg||'none'} | ${(textLum!==null&&bgLum!==null&&Math.abs(textLum-bgLum)<0.35)?'LOW CONTRAST':'ok'}`);});
  return out;});
 console.log(r.join('\n')); await b.close();})();
