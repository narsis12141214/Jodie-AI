// usage: NODE_PATH=<dir with puppeteer-core> node shot.js <url> <out.png> <width> <height> [mobile]
const puppeteer = require('puppeteer-core');
(async () => {
  const [url, out, w, h, mobile] = process.argv.slice(2);
  const b = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new', args: ['--hide-scrollbars'] });
  const p = await b.newPage();
  await p.setViewport({ width: +w, height: +h, deviceScaleFactor: 1, isMobile: !!mobile, hasTouch: !!mobile });
  await p.goto(url, { waitUntil: 'networkidle2', timeout: 90000 });
  await p.evaluate(async () => {
    const H = document.documentElement.scrollHeight;
    for (let y = 0; y < H; y += 500) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 160)); }
    window.scrollTo(0, 0);
    await Promise.all([...document.images].filter(i => i.currentSrc && i.complete).map(i => Promise.race([i.decode().catch(() => {}), new Promise(r => setTimeout(r, 2000))])));
    await new Promise(r => setTimeout(r, 900));
  });
  const H = await p.evaluate(() => document.documentElement.scrollHeight);
  await p.screenshot({ path: out, fullPage: true });
  console.log(out, 'page height', H);
  await b.close();
})();
