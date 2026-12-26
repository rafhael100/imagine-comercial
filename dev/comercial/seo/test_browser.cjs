// Recebe apenas o HTML público por stdin. Todos os demais pedidos são bloqueados.
const assert=require('node:assert/strict');
const fs=require('node:fs');
const {chromium}=require('playwright-core');
const path=require('node:path');

async function test(){
  const html=fs.readFileSync(0,'utf8'),folder=process.env.QA_DIR;
  const shell=process.env.CHROMIUM?null:(await import('@sparticuz/chromium')).default;
  const executablePath=process.env.CHROMIUM||await shell.executablePath();
  const env={...process.env};
  if(shell) {
    const dir=process.env.TMPDIR;
    env.FONTCONFIG_FILE=dir+'/wa-fonts.conf';
    env.LD_LIBRARY_PATH=[dir+'/deps/usr/lib/x86_64-linux-gnu',env.LD_LIBRARY_PATH].filter(Boolean).join(':');
  }
  const browser=await chromium.launch({headless:true,executablePath,env});
  try{
    const page=await browser.newPage({locale:'pt-BR',serviceWorkers:'block',reducedMotion:'reduce'});
    page.setDefaultTimeout(3600);
    const errors=[],network=[];
    const url='https://comercial-dev.imaginecomunica.com.br/servicos/seo/';
    page.on('pageerror',e=>errors.push(e.message.slice(0,100)));
    page.on('websocket',()=>network.push('ws'));
    await page.route('**/*',r=>{
      const req=r.request();
      if(req.url()===url&&req.isNavigationRequest()&&req.method()==='GET')
        return r.fulfill({body:html,contentType:'text/html; charset=utf-8'});
      if(req.method()!=='GET'||!req.url().startsWith(new URL(url).origin+'/')||
        ['xhr','fetch','document','eventsource','ping'].includes(req.resourceType()))network.push(req.resourceType());
      return r.abort();
    });
    const el=s=>page.locator(s), txt=async s=>(await el(s).innerText()).replaceAll('\u00a0',' ');
    const hit=async s=>{await el(s).evaluate(e=>e.scrollIntoView({block:'center',behavior:'instant'}));await el(s).click()};
    const widthTest=async()=>assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth===innerWidth));
    const price=async(id,num)=>assert.equal(await txt('#se-'+id),'R$ '+num.toLocaleString('pt-BR')+',00');
    const save=async(name,w)=>{if(folder&&[390,768,1440].includes(w))
      await page.screenshot({path:path.join(folder,name+'-'+w+'.png')})};
    const answer=async q=>{await el('#input84').fill(q);await el('#input84').press('Enter');return txt('#chatStory')};
    for(const w of [1440,390,768,1365,1095,1024,375,320]){
      console.log('Viewport',w);
      await page.setViewportSize({width:w,height:w<500?844:900});
      await page.goto(url,{waitUntil:'load'});
      await page.addStyleTag({content:'html{scroll-behavior:auto!important} *{animation:none!important;transition:none!important}'});
      assert.deepEqual(errors,[]);
      await price('fee',899);
      await widthTest();
      await save('inicio',w);
      assert.deepEqual(await page.evaluate(() => {
       const rgb=s=>s.match(/[\d.]+/g)?.map(Number);
       const lum=a=>a.slice(0,3).map(c=>c/255).map(n=>n<=0.04045?n/12.92:((n+0.055)/1.055)**2.4).reduce((v,n,i)=>v+n*[.2126,.7152,.0722][i],0);
       const failed=new Set();
       for(const el of document.querySelectorAll('#seo-v1 *')){
        if(!el.offsetHeight||el.disabled||![...el.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())) continue;
        const c=getComputedStyle(el),fg=rgb(c.color);
        let bg,n=el;
        do{bg=rgb(getComputedStyle(n).backgroundColor);n=n.parentElement}while(n&&bg?.[3]===0);
        if(!bg||!fg||bg[3]===0)continue;
        const ratio=(Math.max(lum(fg),lum(bg))+.05)/(Math.min(lum(fg),lum(bg))+.05);
        if(ratio<(parseFloat(c.fontSize)>=(parseInt(c.fontWeight)>=700?18.67:24)?3:4.5))
          failed.add(el.className+' '+fg+' / '+bg+' '+ratio.toFixed(2));
       }
       return [...failed]
      }),[]);
      assert.equal(await el('#seo-v1>section').count(),11);
      assert.equal(await el('#mainnav,#cart,footer.bottom,#launch84,#principal').count(),5);
      assert.equal(await el('#seo-v1 form,#buy,[role=tab],#choose').count(),0);
      assert(!/R\$\s*240\b/.test(await txt('body')));
      assert.equal(await el('#seo-v1 .se-plan').count(),3);
      assert.equal(await el('#seo-v1 input:checked').count(),0);
      assert.equal(await el('#se-links a').count(),10);
      assert(await page.evaluate(()=>[...document.querySelectorAll('#seo-v1 [id]')].every(e=>document.querySelectorAll('[id="'+e.id+'"]').length===1)));
      assert(await page.evaluate(()=>[...document.querySelectorAll('#seo-v1 button,#seo-v1 input,#seo-v1 select,#seo-v1 summary')].every(e=>e.textContent.trim()||e.ariaLabel||e.labels?.length)));
      assert(await page.evaluate(()=>[...document.querySelectorAll('#seo-v1 a[href^="#"]')].every(e=>document.getElementById(e.hash.slice(1)))));
      const menu=el('#se-menu');
      if(await menu.isVisible()){
        await menu.click();await page.keyboard.press('Escape');
        assert.equal(await menu.getAttribute('aria-expanded'),'false');
        assert(await menu.evaluate(e=>e===document.activeElement));
      }
      for(const a of await el('#se-links a').all()){
        const hash=await a.getAttribute('href');
        if(await menu.isVisible())await menu.click();
        await a.click();
        assert.equal(new URL(page.url()).hash,hash);
        const h=await el(hash+' h2').first().boundingBox();
        const edge=await el('.se-nav-wrap').evaluate(e=>e.getBoundingClientRect().bottom);
        assert(h && h.y>=edge-1 && h.y<680,hash+' '+h?.y+' '+edge);
        await widthTest();
        if(hash==='#planos'||hash==='#simulador')await save(hash.slice(1),w);
      }
      await hit('.se-compare summary');
      assert.equal(await el('#planos tbody tr:visible').count(),15);
      await widthTest();
      for(const [id,num] of Object.entries({essencial:399,growth:899,autoridade:1590})){
        await hit('[data-se-plan="'+id+'"]');
        await price('fee',num);
      }
      await el('#se-plan').selectOption('essencial');
      await hit('[name=paginas_duas]');await price('fee',628);
      await hit('[data-more=conteudo_um]');await price('total',857);
      await hit('[name=temas_dez]');await hit('[name=concorrentes_dois]');await price('fee',846);
      await hit('[name=dominio_adicional]');await hit('[name=projetos_complexos]');await price('total',1075);
      assert.match(await txt('#se-quote'),/Fora dos totais/);
      await hit('#se-review');
      assert.match(await txt('#se-review-rule'),/não escreve no CMS/);
      await widthTest();
      await page.keyboard.press('Escape');assert(!(await el('#se-dialog').isVisible()));
      await hit('[data-se-site=imagine]');assert.match(await txt('#se-policy'),/não concede acesso/);
      await hit('#select-audit');await price('total',490);await price('fee',0);
      assert.equal(await el('#seo-v1 input:checked').count(),0);
      await hit('[data-more=auditoria_urls_trinta]');await price('total',680);await price('single',190);
      await hit('#se-review');assert.match(await txt('#se-review-rule'),/Nenhum site/);
      await el('#se-close').click();await hit('[data-less=auditoria_urls_trinta]');await price('total',490);
      await hit('#se-copy');await el('#se-feedback').filter({hasText:/copi/}).waitFor();
      await hit('#se-reset');await price('total',899);
      await hit('[data-se-extra=temas_dez]');await price('fee',968);
      await hit('[data-se-extra=auditoria_urls_trinta]');await price('total',680);
      await hit('#se-reset');
      await el('#site-url').fill('http://127.0.0.1');await hit('#seo-evaluate');
      assert.equal(await el('#site-url').getAttribute('aria-invalid'),'true');
      await el('#site-url').fill('https://loja.example.org/seletor');await el('#site-url').press('Enter');
      assert.match(await txt('#chatStory'),/Não visitei/);
      assert(!(await txt('#chatStory')).includes('example.org'));
      await el('#chatStory').getByText('Produzir conteúdo todo mês').click();
      await el('#chatStory').getByText('Simular esta opção').click();
      await price('fee',899);
      await hit('#se-help');await el('#chatStory').getByText('Quero só o diagnóstico').click();
      await el('#chatStory').getByText('Simular esta opção').click();await price('total',490);
      await el('#launch84').click();
      assert.match(await txt('#chatStory'),/1\.590/);
      assert.match(await answer('Posso instalar plugin em WordPress externo?'),/Não escrevemos/);
      assert.match(await answer('Preciso de Google Analytics?'),/opcional/);
      assert.match(await answer('Quanto custa o Essencial?'),/399/);
      assert.match(await answer('Como funciona o pagamento?'),/Portal/);
      await el('#close84').click();
      assert.equal(await el('#duvidas details').count(),16);
      for(const summary of await el('#duvidas summary').all()){
        await summary.focus();await page.keyboard.press('Enter');
        assert(await summary.evaluate(e=>e.parentElement.open));await widthTest();
      }
      await hit('.final a[href="#simulador"]');
      assert.equal(new URL(page.url()).hash,'#simulador');
      await widthTest();
      assert.deepEqual(network,[]);assert.deepEqual(errors,[]);
      assert.equal(await page.evaluate(()=>sessionStorage.getItem('imagine.checkout.v80')),null);
    }
    const cart=JSON.stringify({cart:{site:'demo'},day:10});
    await page.evaluate(d=>sessionStorage.setItem('imagine.checkout.v80',d),cart);
    await page.goto(url);assert.equal(await txt('#count'),'1');
    await hit('[data-se-plan=essencial]');await hit('#se-review');
    assert.equal(await page.evaluate(()=>sessionStorage.getItem('imagine.checkout.v80')),cart);
    assert.deepEqual(network,[]);assert.deepEqual(errors,[]);
    console.log('OK Comercial, Faísca, teclado, âncoras, FAQ, simulador e carrinho em 8 larguras. Sem erros JS nem envios.');
  }finally{await browser.close()}
}
test().catch(e=>{console.error(e.message.slice(0,500),e.stack.split('\n').filter(l=>l.includes('test_browser.cjs')).at(-1));process.exitCode=1});
