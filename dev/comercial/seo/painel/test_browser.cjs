const assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path');
const {chromium}=require('playwright-core');
async function run(){
  const shell=process.env.CHROMIUM?null:(await import('@sparticuz/chromium')).default;
  const executablePath=process.env.CHROMIUM||await shell.executablePath();
  const env={...process.env};
  if(shell){
    const dir=env.TMPDIR;
    env.FONTCONFIG_FILE=dir+'/wa-fonts.conf';
    env.LD_LIBRARY_PATH=[dir+'/deps/usr/lib/x86_64-linux-gnu',env.LD_LIBRARY_PATH].filter(Boolean).join(':');
  }
  const browser=await chromium.launch({headless:true,executablePath,env});
  try{
    const data=JSON.parse(fs.readFileSync(0,'utf8')),dir=env.QA_DIR;
    const origin='https://seo-dev.imaginecomunica.com.br',url=origin+'/via-conta/painel';
    const context=await browser.newContext({serviceWorkers:'block',locale:'pt-BR',reducedMotion:'reduce'});
    const errors=[],blocked=[],posts=[];
    let doc,seen=0;
    context.setDefaultTimeout(4000);
    await context.route('**/*',async route=>{
      const req=route.request(),u=req.url();
      if(u===origin+'/via-conta/status')return route.fulfill({json:{ok:true}});
      if(u.startsWith(url)&&req.isNavigationRequest()){
        if(req.method()==='POST')posts.push(Object.fromEntries(new URLSearchParams(req.postData())));
        return route.fulfill({body:doc.html,contentType:'text/html; charset=utf-8',headers:{
          'Content-Security-Policy':"default-src 'none'; style-src 'self' 'unsafe-inline'; img-src data:; script-src 'nonce-"+doc.nonce+"'; form-action 'self'; connect-src 'self'; base-uri 'none'"}});
      }
      blocked.push(req.resourceType());return route.abort();
    });
    const p=await context.newPage();
    p.on('pageerror',e=>errors.push(e.message.slice(0,120)));
    p.on('console',msg=>{if(msg.type()==='error')errors.push(msg.text().slice(0,120))});
    const visit=async key=>{
      doc=data[key];await p.goto(url);seen++;
      const report=await p.evaluate(()=>({
        over:document.documentElement.scrollWidth-innerWidth,
        nav:document.querySelectorAll('#seo-nav a').length,
        current:document.querySelectorAll('#seo-nav [aria-current=page]').length,
        h1:document.querySelectorAll('h1').length,
        unlabelled:[...document.querySelectorAll('input:not([type=hidden]),select,textarea')].some(el=>!el.labels.length&&!el.getAttribute('aria-label')),
        images:[...document.images].every(el=>el.naturalWidth>0),
        post:[...document.forms].filter(f=>f.method==='post'&&f.action.endsWith('/painel')).every(f=>f.elements.proof?.value&&f.elements.op?.value)
      }));
      assert.deepEqual(report,{over:0,nav:13,current:1,h1:1,unlabelled:false,images:true,post:true},key+JSON.stringify(report));
    };
    for (const width of [1440,1024,768,390,320]){
      await p.setViewportSize({width,height:width===390?844:960});
      for(const key of Object.keys(data)){
        await visit(key);
        if(dir&&[1440,390].includes(width)&&['vazio','ativo-inicio','ativo-conteudos','decisao'].includes(key))
          await p.screenshot({path:path.join(dir,'painel-'+key+'-'+width+'.png'),fullPage:key!=='vazio'});
      }
      await visit('vazio');
      if(width<=950){await p.locator('#seo-menu').click();await p.locator('#seo-nav').waitFor();await p.keyboard.press('Escape');await p.locator('#seo-nav').waitFor({state:'hidden'})}
      await p.locator('details.help summary').click();assert(await p.locator('details.help p').isVisible());
      assert((await p.locator('.hero a').getAttribute('href')).includes('t=projeto'));
    }
    await visit('base-projeto');
    await p.locator('[name=url]').fill('https://loja.example.test');
    await p.locator('main form button').click();await p.waitForLoadState();
    assert.equal(posts.at(-1).op,'novo');assert.equal(posts.at(-1).site,'externo');
    await visit('ativo-diagnostico');
    const sample='<html lang="pt-BR"><head><title>A</title><meta name="description" content="Loja"><script>throw 42</script></head><body><h1>Olá</h1><img src="https://example.test/externo"></body></html>';
    const put=buffer=>p.locator('#seo-file').setInputFiles({name:'pagina.html',mimeType:'text/html',buffer});
    await put(Buffer.alloc(524289));
    assert(await p.locator('#seo-save').isHidden());
    await put(Buffer.from(sample));
    await p.locator('#seo-save').waitFor();
    assert.equal(await p.locator('[name=bits]').inputValue(),'1111001');
    await p.locator('#seo-save button').click();await p.waitForLoadState();
    assert.deepEqual(Object.keys(posts.at(-1)).sort(),['bits','id','op','p','proof','t','url','v']);
    await visit('plano');
    const dest=new URL(await p.locator('.quote a.btn').getAttribute('href'));
    assert.equal(dest.origin,'https://portal-dev.imaginecomunica.com.br');
    assert.deepEqual(JSON.parse(decodeURIComponent(dest.hash.split('=')[1])),{plan:'growth',mode:'mensal',extras:{paginas_duas:1,conteudo_um:1},site:'externo'});
    await visit('ativo-paginas');
    await p.locator('#filter').fill('ausente');
    assert.equal(await p.locator('.grid a:visible').count(),0);
    for(const [key,ext] of [['lote','pdf'],['ativo-relatorios','pdf'],['ativo-exportar','json'],['ativo-exportar','csv'],['entrega','txt']]){
      await visit(key);
      const [download]=await Promise.all([p.waitForEvent('download'),p.locator('[data-name$=".'+ext+'"]').click()]);
      assert((await download.suggestedFilename()).endsWith('.'+ext));
      assert(fs.statSync(await download.path()).size>20);
    }
    assert.equal(posts.length,2);assert.deepEqual(errors,[]);assert.deepEqual(blocked,[]);
    console.log('OK',seen,'renderizações, 5 larguras, menu, ajuda, teclado, Portal, formulário, filtros, downloads, CSP. Sem tráfego externo ou falhas JS.');
  } finally { await browser.close(); }
}
run().catch(e=>{console.error(e);process.exitCode=1});
