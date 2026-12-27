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
    const origin='https://sites-dev.imaginecomunica.com.br',url=origin+'/via-conta/painel';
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
    const contrast=() => {
 const rgb=s=>s.match(/[\d.]+/g)?.map(Number);
 const lum=a=>a.slice(0,3).map(c=>c/255).map(n=>n<=0.04045?n/12.92:((n+0.055)/1.055)**2.4).reduce((v,n,i)=>v+n*[.2126,.7152,.0722][i],0);
 const failed=new Set();
 for(const el of document.querySelectorAll('body *')){
  if(el.matches("header nav b i"))continue; // O ponto laranja integra a marca.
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
};
    const visit=async key=>{
      doc=data[key];await p.goto(url);seen++;
      const report=await p.evaluate(()=>({
        over:document.documentElement.scrollWidth-innerWidth,
        nav:document.querySelectorAll('#sites-nav a').length,
        current:document.querySelectorAll('#sites-nav [aria-current=page]').length,
        h1:document.querySelectorAll('h1').length,
        unlabelled:[...document.querySelectorAll('input:not([type=hidden]),select,textarea')].some(el=>!el.labels.length&&!el.getAttribute('aria-label')),
        images:[...document.images].every(el=>el.naturalWidth>0),
        post:[...document.forms].filter(f=>f.method==='post'&&f.action.endsWith('/painel')).every(f=>f.elements.proof?.value&&f.elements.op?.value)
      }));
      if(p.viewportSize().width===1440)assert.deepEqual(await p.evaluate(contrast),[],key+' contraste');
      assert.deepEqual(report,{over:0,nav:13,current:1,h1:1,unlabelled:false,images:true,post:true},key+JSON.stringify(report));
    };
    for (const width of [1440,1024,768,390,320]){
      await p.setViewportSize({width,height:width===390?844:960});
      for(const key of Object.keys(data)){
        await visit(key);
        if(dir&&[1440,390].includes(width)&&['vazio','ativo-inicio','limpa','andamento'].includes(key))
          await p.screenshot({path:path.join(dir,'sites-painel-'+key+'-'+width+'.png'),fullPage:true});
      }
      await visit('vazio');
      if(width<=950){await p.locator('#sites-menu').click();await p.locator('#sites-nav').waitFor();await p.keyboard.press('Escape');await p.locator('#sites-nav').waitFor({state:'hidden'})}
      await p.locator('details.help summary').click();assert(await p.locator('details.help p').isVisible());
      assert((await p.locator('.hero a').getAttribute('href')).includes('t=briefing'));
    }
    await visit('base-briefing');
    await p.locator('[name=kind]').selectOption('Landing page');
    assert((await p.locator('#kind-guide').textContent()).includes('formulário'));
    for(const key of ['name','goal','brief','offer'])await p.locator('[name='+key+']').fill('Teste sintético');
    await p.locator('main form button').click();await p.waitForLoadState();
    assert.equal(posts.at(-1).op,'novo');assert.equal(posts.at(-1).p,'');
    await visit('ativo-previa');
    await p.locator('#mobile-view').click();
    assert.equal(await p.locator('#mobile-view').getAttribute('aria-pressed'),'true');
    await p.locator('#mobile-view').click();
    assert.equal(await p.locator('#mobile-view').getAttribute('aria-pressed'),'false');
    await visit('ativo-busca');
    await p.locator('[name=meta]').fill('<b>Exemplo</b>');
    assert.equal(await p.locator('#meta-title').textContent(),'<b>Exemplo</b>');
    assert.equal(await p.locator('#meta-title b').count(),0);
    await visit('revisao');
    assert.equal(await p.locator('[name=confirm]').evaluate(el=>el.checkValidity()),false);
    await p.locator('[name=confirm]').check();
    await p.locator('form:has([name=confirm]) button').click();
    assert.equal(posts.at(-1).op,'ok');assert.equal(posts.at(-1).confirm,'sim');
    await visit('ativo-projetos');
    await p.locator('#sites-filter').fill('nao existe');
    assert(await p.locator('#sites-none').isVisible());
    await p.locator('#sites-filter').fill('atelie');
    assert.equal(await p.locator('.project:visible').count(),1);
    await visit('ativo-arquivos');
    for(const [i,ext] of ['pdf','json','html','html'].entries()){
      const [file]=await Promise.all([p.waitForEvent('download'),p.locator('button.file').nth(i).click()]);
      assert(file.suggestedFilename().endsWith('.'+ext));
      assert(fs.statSync(await file.path()).size>150);
    }
    assert.deepEqual(errors,[]);assert.deepEqual(blocked,[]);
    console.log('OK',seen,'renderizações, 5 larguras, menu, ajuda, filtro, prévia, formulários, aprovação, arquivos e CSP. Sem tráfego externo ou erros JS.');
  } finally {await browser.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1});
