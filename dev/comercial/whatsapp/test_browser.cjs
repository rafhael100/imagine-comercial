// Teste de renderização offline. Lê HTML por stdin. Bloqueia qualquer comunicação.
const assert=require('node:assert/strict');
const fs=require('node:fs');
const {chromium}=require('playwright-core');

async function test() {
  const html=fs.readFileSync(0,'utf8');
  const shell=process.env.CHROMIUM ? null : (await import('@sparticuz/chromium')).default;
  const executablePath=process.env.CHROMIUM || await shell.executablePath();
  const env={...process.env};
  if(shell) {
    const dir=__dirname;
    env.FONTCONFIG_FILE=dir+'/wa-fonts.conf';
    fs.writeFileSync(env.FONTCONFIG_FILE,'<fontconfig><dir>'+dir+'/fonts/fonts</dir><cachedir>'+dir+'/fonts-cache</cachedir></fontconfig>');
    env.LD_LIBRARY_PATH=[dir+'/deps/usr/lib/x86_64-linux-gnu',env.LD_LIBRARY_PATH].filter(Boolean).join(':');
  }
  const browser=await chromium.launch({executablePath,env,headless:true});
  const results=[];
  try {
    const page=await browser.newPage({serviceWorkers:'block'});
    page.setDefaultTimeout(3800);
    const errors=[],network=[];
    page.on('pageerror',e=>errors.push(e.message.slice(0,120)));
    const url='https://comercial-dev.imaginecomunica.com.br/servicos/imagine-whatsapp/';
    await page.route('**/*',r=>{
      if(r.request().url()===url && r.request().isNavigationRequest()) {
        return r.fulfill({body:html,contentType:'text/html; charset=utf-8'});
      }
      if(['xhr','fetch','websocket'].includes(r.request().resourceType()) || r.request().method()!=='GET') network.push(r.request().resourceType());
      return r.abort();
    });
    const el=s=>page.locator('#wa837 '+s);
    const summary=async()=> (await el('#w-summary').innerText()).replaceAll('\u00a0',' ');
    const widthTest=async()=> {
      const values=await page.evaluate(()=>[document.documentElement.clientWidth,document.documentElement.scrollWidth]);
      assert.equal(values[0],values[1],JSON.stringify(await page.evaluate(()=>[...document.querySelectorAll('#wa837 *')].filter(e=>e.getBoundingClientRect().right>innerWidth+1).map(e=>e.tagName+'.'+e.className).slice(0,4))));
    };
    for (const w of [1440,1365,768,390,375,320]) {
      console.log('Largura',w);
      await page.setViewportSize({width:w,height:w<500?844:930});
      await page.goto(url,{waitUntil:'load'});
      await el('.w-total').first().waitFor().catch(e=>{throw new Error(errors.join(',')||e.message)});
      await page.emulateMedia({reducedMotion:'reduce'});
      await page.addStyleTag({content:'html{scroll-behavior:auto!important} *{transition:none!important;animation:none!important}'});
      assert.equal(await el('section').count(),8);
      assert.equal(await el('form, [role=tab], #buy').count(),0);
      assert.equal(await el('.w-plan').count(),3);
      assert.equal(await page.locator('#mainnav, #launch84').count(),2);
      assert.equal(await el('.w-plan').getByText(/790/).count(),0);
      assert.equal((await el('#planos').innerText()).match(/790/g).length,1);
      assert(!(await page.locator('main').innerText()).includes('199,00'));
      await widthTest();
      if(process.env.QA_DIR) await page.screenshot({path:process.env.QA_DIR+'/inicio-'+w+'.png'});
      for (const a of await el('.w-nav a').all()) {
        const target=await a.getAttribute('href');
        await a.click();
        await page.waitForFunction(hash=>location.hash===hash,target);
        const h=await el(target+' h2').boundingBox();
        assert(h && h.y>60 && h.y<800,target+' '+h?.y);
      }
      await el('.w-compare summary').click();
      assert.equal(await el('tbody tr').count(),15);
      await widthTest();
      const help=el('button.w-info').first();
      await help.focus(); await page.keyboard.press('Enter');
      assert((await el('#w-detail').innerText()).includes('uma única vez'));
      await page.keyboard.press('Escape');
      await page.waitForFunction(()=>!document.querySelector('#w-dialog').open);
      assert(await help.evaluate(e=>document.activeElement===e));
      if (w===1365) {
        for (const b of await el('button.w-info').all()) {
          await b.click();
          assert((await el('#w-detail').innerText()).length>20);
          await el('#w-close').click();
        }
      }
      for (const item of await el('.w-faq details').all()) {
        await item.locator('summary').click();
        assert(await item.locator('p').isVisible());
      }
      await widthTest();
      assert((await summary()).includes('1.789'), await summary());
      await el('[data-w-plan=essencial]').click();
      await el('[data-w-add=api]').click();
      assert((await summary()).includes('989') && (await summary()).includes('1.779'));
      await el('#w-api').fill('2');
      assert((await summary()).includes('1.479'));
      await el('[data-w-plan=profissional]').click();
      assert.equal(await el('#w-api').inputValue(),'2');
      await el('#w-api').fill('0');
      await el('[data-w-add=voice]').click();
      assert((await summary()).includes('1.589') && (await summary()).includes('2.379'));
      await el('.w-controls summary').click();
      await el('#w-setupVoice').check();
      assert((await summary()).includes('2.869') && (await summary()).includes('2.379'));
      await el('#w-setupVoice').uncheck();
      await el('[data-w-add=api]').click();
      assert((await summary()).includes('2.079') && (await summary()).includes('2.869'));
      await el('#w-number').fill('1'); await el('#w-calls').fill('4');
      assert.equal(await el('#w-calls').inputValue(),'2');
      await el('#w-number').fill('0');
      assert.equal(await el('#w-calls').inputValue(),'1');
      await el('#w-agent').check(); await el('#w-custom').check();
      assert((await summary()).includes('Imagine Agentes') && (await summary()).includes('sob consulta'));
      await el('#w-review').click();
      assert((await el('textarea').inputValue()).includes('Meta'));
      await el('#w-copy').click();
      await el('dialog [role=status]').filter({hasText:/copiado|selecionado/}).waitFor();
      await el('#w-close').click();
      await el('#w-reset').click();
      assert((await summary()).includes('1.789'), await summary());
      await el('[data-w-plan=escala]').click();
      assert((await summary()).includes('2.280'));
      await widthTest();
      assert.deepEqual(errors,[]);
      assert.deepEqual(network,[]);
      console.log('OK',w,'px: âncoras, modais, comparativo, FAQ, simulador, largura');
      results.push(w);
    }
    console.log('QA OK',results.join('/'));
  } finally {await browser.close();}
}
test().catch(e=>{console.error(e.message.slice(0,560),e.stack.split('\n').find(t=>t.includes('test_browser.cjs')));process.exitCode=1;});
