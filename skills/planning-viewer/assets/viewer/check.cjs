// Optional browser regression checks. Run after generating the standalone file.
const { chromium } = require('playwright');
const { pathToFileURL } = require('node:url');
const { mkdirSync } = require('node:fs');
const assert = require('node:assert/strict');

async function check() {
  const browser = await chromium.launch({channel: process.env.CHROME_CHANNEL ?? 'chrome', headless: true, args: ['--enable-unsafe-swiftshader']});
  const url = pathToFileURL(process.argv[2] || 'comparison.html').href;
  mkdirSync('checks', {recursive: true});
  const errors = [];
  try {
    const page = await browser.newPage({viewport: {width: 1200, height: 900}, hasTouch: true});
    page.on('pageerror', e => errors.push(e.message));
    page.on('request', req => {
      if (req.url().startsWith('http')) errors.push(req.url());
    });
    const canvas = page.locator('canvas:visible');
    const view = page.locator('.viewport');
    const before = page.getByRole('button', {name: 'Before'});
    const after = page.getByRole('button', {name: 'After'});
    const hot = page.getByRole('checkbox');
    const camera = () => canvas.evaluate(el => [el.dataset.camera, el.dataset.bearing, el.dataset.zoom]);
    const settle = () => page.evaluate(() => new Promise(done => requestAnimationFrame(() => requestAnimationFrame(() => done()))));
    async function shot(name) {
      await settle();
      return view.screenshot({path: 'checks/'+name+'.png'});
    }
    await page.goto(url);
    const a = await shot('opening-after');
    assert.equal(await canvas.getAttribute('data-gl'), '');
    assert.equal(await canvas.getAttribute('data-scheme'), 'proposed');
    assert.equal(await hot.isChecked(), false);
    const first = await camera();
    const {id, camera: start} = await page.evaluate(() => {
      const {id,camera} = JSON.parse(document.querySelector('[data-geometry]').textContent);
      return {id,camera};
    });
    const key = id+'-view-v1';
    const reset = () => page.evaluate(k => sessionStorage.removeItem(k),key);
    await before.click();
    const b = await shot('opening-before');
    assert.equal(await canvas.getAttribute('data-scheme'), 'existing');
    assert(!a.equals(b));
    assert.deepEqual(await camera(), first);
    await after.click();
    assert(a.equals(await shot('after-return')), 'Same view must render identically after a round trip');
    await hot.check();
    assert(!a.equals(await shot('highlight')));
    assert.deepEqual(await camera(), first);
    const bounds = await canvas.boundingBox();
    const cx = bounds.x+bounds.width/2, cy = bounds.y+bounds.height/2;
    await page.mouse.move(cx,cy);
    await page.mouse.down();
    await page.mouse.move(cx-180,cy+100,{steps:6});
    await page.mouse.up();
    await settle();
    const dragged = await camera();
    assert.notDeepEqual(dragged,first);
    await page.mouse.wheel(0,-80);
    await page.waitForTimeout(400);
    const zoomed = await camera();
    assert.notEqual(zoomed[2],dragged[2]);
    await before.click();
    await settle();
    assert.deepEqual(await camera(),zoomed);
    await page.reload();
    await settle();
    assert.deepEqual(await camera(),zoomed);
    assert(await hot.isChecked());
    await view.focus();
    await page.keyboard.press('ArrowLeft');
    await settle();
    assert.notDeepEqual(await camera(),zoomed);
    for (const [name,az,el,zoom] of [
      ['side',start.angle+Math.PI/2,.45,1.2],
      ['opposite',start.angle+Math.PI,.38,1.35],
      ['overhead',start.angle,1.4,1.75]
    ]) {
      await page.evaluate(([k,s]) => sessionStorage.setItem(k,JSON.stringify(s)),
        [key,{scene:'proposed',az,el,zoom,highlight:false}]);
      await page.reload();
      await shot(name+'-after');
      const state = await camera();
      await before.click();
      await shot(name+'-before');
      assert.deepEqual(await camera(),state);
    }
    await reset();
    await page.reload();
    for (const width of [320,390,768]) {
      await page.setViewportSize({width,height:820});
      await settle();
      assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
      await page.screenshot({path:'checks/width-'+width+'.png',fullPage:true});
    }
    const client = await page.context().newCDPSession(page);
    const mobile = await canvas.boundingBox();
    const y = mobile.y+mobile.height/2;
    const touch = (type,span) => client.send('Input.dispatchTouchEvent', {
      type, touchPoints: span ? [{x:370-span,y,id:0},{x:370+span,y,id:1}] : []
    });
    await touch('touchStart',40);
    await touch('touchMove',85);
    await touch('touchEnd');
    await settle();
    assert(Number((await camera())[2])<1);
    await reset();
    await page.setViewportSize({width:1200,height:900});
    await page.addInitScript(() => {
      const get = HTMLCanvasElement.prototype.getContext;
      HTMLCanvasElement.prototype.getContext = function(k,...args) {
        return k==='webgl' ? null : get.call(this,k,...args);
      };
    });
    await page.reload();
    await shot('fallback');
    assert.equal(await canvas.getAttribute('data-2d'), '');
    assert.deepEqual(await camera(),first);
    await before.click();
    await hot.check();
    await shot('fallback-before');
    assert.deepEqual(await camera(),first);
    assert.deepEqual(errors,[]);
    console.log('Passed camera, scheme, highlights, drag, wheel, keyboard, pinch, layout, offline and Canvas checks.');
  } finally {
    await browser.close();
  }
}
check().catch(e => { console.error(e); process.exitCode=1; });
