const p=require('puppeteer-core');
(async()=>{const url=process.argv[2]; const sids=process.argv[3].split(',');
 const b=await p.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:'new'});
 for(const w of [1440,412]){const pg=await b.newPage(); await pg.setViewport({width:w,height:900});
  await pg.goto(url,{waitUntil:'networkidle2',timeout:60000}); await pg.evaluate(()=>document.querySelectorAll('.tr').forEach(e=>e.classList.add('in'))); await new Promise(r=>setTimeout(r,1200));
  const r=await pg.evaluate((sids)=>{const upx=innerWidth>=768? innerWidth/1440 : innerWidth/320;
    return sids.map(s=>{const box=document.querySelector(`[data-sid="${s}"]`); const t=box.querySelector('.se-t'); const rg=document.createRange(); rg.selectNodeContents(t); const tr=rg.getBoundingClientRect(); const br=box.getBoundingClientRect(); const blk=box.closest('.sb').getBoundingClientRect();
      return `${s}: boxTop ${((br.top-blk.top)/upx).toFixed(0)}u boxH ${(br.height/upx).toFixed(0)}u textH ${(tr.height/upx).toFixed(0)}u textBottom ${((tr.bottom-blk.top)/upx).toFixed(0)}u font ${(parseFloat(getComputedStyle(t).fontSize)/upx).toFixed(0)}u`;});}, sids);
  console.log(w+': '+r.join(' | ')); }
 await b.close();})();
