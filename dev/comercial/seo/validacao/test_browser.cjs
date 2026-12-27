// Duas origens Dev com respostas isoladas. Nenhum acesso efetivo à rede neste teste.
const assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path');
const {chromium}=require('playwright-core');
const source='https://comercial-dev.imaginecomunica.com.br',portal='https://portal-dev.imaginecomunica.com.br';
const product=source+'/servicos/seo/',checkout=portal+'/contratar/';
const storage='imagine.checkout.v80',draft=JSON.stringify({cart:{site:'demo'},day:10});
const sample='<!doctype html><html lang="pt-BR"><head><title>Exemplo sintético</title><meta name="description" content="Teste"><link rel="canonical" href="https://example.org/"><meta name="viewport" content="width=device-width"><script>throw Error("indevido")</script></head><body><h1>Produto</h1><img src="https://example.org/foto.png"><!-- <h1>dois</h1> --></body></html>';
const init={area:'portal',account:null,orders:[],catalog:{},sales:source,portal,day:10};
async function run(){
  const x=JSON.parse(fs.readFileSync(0,'utf8')),folder=process.env.QA_DIR;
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
    const ctx=await browser.newContext({locale:'pt-BR',serviceWorkers:'block',reducedMotion:'reduce'});
    ctx.setDefaultTimeout(4500);
    const errors=[],traffic=[],docs=[];
    let get=0,quotes=0,deny=false;
    await ctx.addInitScript(({storage,draft})=>{if(location.protocol==='https:'&&self===top)sessionStorage.setItem(storage,draft)},{storage,draft});
    ctx.on('page',p=>{
      p.on('pageerror',e=>errors.push(e.message.slice(0,60)));
      p.on('websocket',()=>errors.push('websocket'));
      p.on('dialog',d=>{errors.push('script');return d.dismiss()});
    });
    await ctx.route('**/*',async r=>{
      const a=r.request(),url=a.url().split('#')[0],type=a.resourceType();
      if(a.isNavigationRequest()&&a.method()==='GET'&&[product,checkout].includes(url))
        return r.fulfill({body:url===product?x.page:x.portal,contentType:'text/html; charset=utf-8'});
      if(url===product&&type==='fetch'&&a.method()==='GET'){
        get++;
        if(deny)return r.fulfill({status:404,body:'Sem HTML'});
        return r.fulfill({body:x.page,contentType:'text/html; charset=utf-8'});
      }
      if(type==='fetch'&&a.method()==='POST'&&[source,portal].some(host=>url===host+'/contratar/api')){
        const input=a.postDataJSON();
        if(input.op==='init'&&url.startsWith(portal))return r.fulfill({json:init});
        if(input.op==='seoReportDev'&&url.startsWith(source)){
          docs.push(input);return r.fulfill({json:x.pdf});
        }
        if(input.op==='seoEstimateDev'&&url.startsWith(portal)){
          const found=x.quotes.find(([s])=>JSON.stringify(s,Object.keys(s).concat(Object.keys(s.extras)).sort())===
            JSON.stringify(input.input,Object.keys(input.input).concat(Object.keys(input.input.extras)).sort()));
          if(found&&Object.keys(input).length===2){quotes++;return r.fulfill({json:found[1]})}
        }
      }
      if(!url.startsWith(source+'/')&&!url.startsWith(portal+'/')||!['image','font','stylesheet'].includes(type))traffic.push(type);
      return r.abort();
    });
    const p=await ctx.newPage();
    const width=async page=>assert(await page.evaluate(()=>innerWidth===document.documentElement.scrollWidth&&[...document.querySelectorAll('dialog[open],#seo-review-dev')].every(el=>el.scrollWidth<=el.clientWidth+1)));
    const save=async(page,name,w)=>{if(folder&&[1440,390,768].includes(w))await page.screenshot({path:path.join(folder,name+'-'+w+'.png')})};
    const file=html=>p.locator('#se-file').setInputFiles({name:'teste.html',mimeType:'text/html',buffer:Buffer.from(html)});
    const hit=s=>p.locator(s).click();
    const facts=async()=>p.locator('#se-facts strong').evaluateAll(rows=>rows.map(r=>r.textContent==='Conferido'));
    for(const w of [1440,390,768,320]){
      const dimensions={width:w,height:w<500?844:900};
      await p.setViewportSize(dimensions);await p.goto(product);
      const before=get;
      await hit('#se-sample');
      await p.locator('#se-findings[open]').waitFor();
      assert.equal(get,before+1);assert.equal((await facts()).length,7);
      assert((await facts())[0]);assert((await facts())[2]);
      await width(p);await save(p,'analise',w);await p.keyboard.press('Escape');
      await file(sample);
      await p.locator('#se-findings[open]').waitFor();
      assert.deepEqual(await facts(),Array(7).fill(true));
      const download=p.waitForEvent('download');await hit('#se-pdf');
      const doc=await download;
      assert.equal(doc.suggestedFilename(),'Imagine-SEO-Pre-avaliacao.pdf');
      assert.equal(fs.readFileSync(await doc.path()).toString('base64'),x.pdf.document);
      assert.deepEqual(docs.at(-1),{op:'seoReportDev',input:{source:'arquivo',checks:Array(7).fill(true)}});
      await hit('#se-dismiss');
      await file(sample.replace('<title>Exemplo sintético</title>','<meta name="robots" content="noindex">').replace('<h1>Produto</h1>','<h1>Um</h1><h1>Dois</h1>'));
      await p.locator('#se-findings[open]').waitFor();
      assert.deepEqual(await facts(),[false,true,false,true,true,true,false]);
      await hit('#se-advice');
      assert.match(await p.locator('#chatStory').innerText(),/3 pontos/);
      await p.locator('#chatStory').getByText('Produzir conteúdo todo mês').click();
      await p.locator('#chatStory').getByText('Simular esta opção').click();
      assert.equal(get,before+1);
      await hit('#se-review');await width(p);await save(p,'revisao',w);
      const target=await p.locator('#se-portal').getAttribute('href');
      assert(target.startsWith(checkout+'#seo-v1='));
      assert.deepEqual(JSON.parse(decodeURIComponent(target.split('=')[1])),x.quotes[0][0]);
      const next=ctx.waitForEvent('page');await hit('#se-portal');const q=await next;
      await q.setViewportSize(dimensions);
      await q.locator('#seo-review-dev .big').waitFor();
      await save(q,'portal',w);
      await q.locator('#launch84').click();
      assert.match(await q.locator('#chatStory').innerText(),/Nenhum pedido foi criado/);
      await q.locator('#close84').click();
      for(const [s,z] of x.quotes){
        await q.goto(checkout+'#seo-v1='+encodeURIComponent(JSON.stringify(s)));
        await q.waitForFunction(name=>document.querySelector('#seo-review-dev h1')?.textContent===name,z.name);
        const total=await q.locator('#seo-review-dev .big').innerText();
        assert.equal(total.replace(/\D/g,''),String(z.total));
        assert((await q.locator('#seo-review-dev').innerText()).includes(z.rule));
        assert.equal(await q.locator('#seo-review-dev form,#seo-review-dev [data-act]').count(),0);
        assert.equal(await q.evaluate(k=>sessionStorage.getItem(k),storage),draft);
        await width(q);
      }
      const last=quotes;
      await q.goto(checkout+'#seo-v1='+encodeURIComponent(JSON.stringify({...x.quotes[0][0],url:'https://example.org'})));
      await q.locator('#seo-review-dev h1').getByText('Não foi possível conferir').waitFor();
      assert.equal(quotes,last);
      await q.close();await hit('#se-close');
      assert.equal(await p.evaluate(k=>sessionStorage.getItem(k),storage),draft);
      assert.deepEqual(errors,[]);assert.deepEqual(traffic,[]);
      console.log('HTML, Faísca, PDF, Portal, carrinho e largura OK',w);
    }
    await file('x'.repeat(524289));await p.locator('#url-result').getByText(/512 KB/).waitFor();
    await file('Arquivo sem marcação');await p.locator('#url-result').getByText(/512 KB/).waitFor();
    assert.equal(await p.locator('#se-findings[open]').count(),0);
    const before=get;
    for(const u of ['http://127.0.0.1','https://usuario@example.org/','https://example.org/','https://example.org/privado',product+'?x=1',source+'/contratar/']){
      await p.goto(product);await p.locator('#site-url').fill(u);await hit('#seo-evaluate');
      assert.equal(await p.locator('#se-findings[open]').count(),0);
    }
    assert.equal(get,before);deny=true;await p.goto(product);await hit('#se-sample');
    await p.locator('#url-result').getByText(/Nenhum diagnóstico/).waitFor();
    assert.equal(get,before+1);assert.equal(docs.length,4);
    assert.deepEqual(errors,[]);assert.deepEqual(traffic,[]);
    console.log('Entradas recusadas e falha de leitura OK. Sem alterações, rede externa ou erros JavaScript.');
  }finally{await browser.close()}
}
run().catch(error=>{console.error(error.message.slice(0,360),error.stack.split('\n').filter(l=>l.includes('test_browser.cjs')).at(-1));process.exitCode=1});
