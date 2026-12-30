// Renderização inteiramente local. As únicas respostas vêm de test_privacidade.py.
const {chromium}=require('playwright');
const {execFileSync}=require('node:child_process');
const assert=require('node:assert/strict');
const docs=JSON.parse(execFileSync('python3',['test_privacidade.py','--html'],{cwd:__dirname}));
(async()=>{
 const b=await chromium.launch({executablePath:process.env.CHROMIUM||undefined});
 try {
  for(const width of [360,1366]){
   const page=await b.newPage({viewport:{width,height:800}});
   page.setDefaultTimeout(3000);
   const errors=[];
   page.on('pageerror',e=>errors.push(e.message));
   const root='https://loja.example.test';
   await page.route('**/*',r=>{
    const u=r.request().url(),doc=docs[u.slice(root.length)];
    if(u.startsWith(root+'/')&&doc&&r.request().isNavigationRequest())
      return r.fulfill({body:doc,contentType:'text/html;charset=utf-8'});
    errors.push(u);return r.abort();
   });
   const click=id=>page.locator('#'+id).click();
   const edit=async()=>{
     const summary=page.getByText('Preferências de cookies',{exact:true});
     if(!await page.locator('#change').isVisible())await summary.click();
     await click('change');
   };
   const stored=()=>page.evaluate(()=>JSON.parse(localStorage.getItem('leitura:'+document.body.dataset.project)));
   for(const path of Object.keys(docs)){
     await page.goto(root+path);
     assert.equal(await page.locator('footer').count(),1);
     await page.getByText('Política de Privacidade',{exact:true}).click();
     assert((await page.locator('footer').innerText()).includes('dados@loja.example.test'));
     assert(await page.evaluate(()=>innerWidth>=document.documentElement.scrollWidth&&!document.cookie&&!localStorage.length));
     if(path.startsWith('/essenciais'))assert.equal(await page.locator('button').count(),0);
     else{
      assert(await page.locator('#choices').isVisible());
      await click('configure');
      assert.equal(await page.locator('input:checked').count(),0);
      await click('close');await click('contrast');assert.equal(await stored(),null);
     }
   }
   await page.goto(root+'/leitura/2/2');
   await click('refuse');await click('larger');
   assert.deepEqual((await stored()).textValue,false);
   await page.reload();assert(!await page.locator('#choices').isVisible());
   await edit();await click('text');await click('save');await click('larger');await click('contrast');
   const c=await stored();
   assert(c.text&&c.textValue&&!c.color&&!c.colorValue);
   await page.goto(root+'/leitura/2/0');
   assert.equal(await page.locator('body').getAttribute('class'),'large');
   await edit();await click('accept');await click('contrast');
   assert((await stored()).colorValue);
   await page.goto(root+'/leitura/0/0');assert.equal(await stored(),null);
   await page.goto(root+'/leitura/2/1');await edit();await click('refuse');
   const no=await stored();
   assert(!no.text&&!no.color&&!no.textValue&&!no.colorValue);
   await page.evaluate(()=>{const k='leitura:'+document.body.dataset.project;localStorage.setItem(k,JSON.stringify({...JSON.parse(localStorage[k]),until:1}))});
   await page.reload();assert(await page.locator('#choices').isVisible());assert.equal(await stored(),null);
   await page.addInitScript(()=>Object.defineProperty(window,'localStorage',{get:()=>{throw new Error('disabled')}}));
   await page.reload();await click('accept');assert((await page.locator('#result').innerText()).includes('somente nesta página'));
   assert.deepEqual(errors,[]);
   console.log(width,Object.keys(docs).length,'páginas e modos, isolamento, recusa, escolha parcial, aceite, retirada, expiração e armazenamento bloqueado OK');
   await page.close();
  }
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
