const assert=require('node:assert/strict');
const {quote,validAddress,policy,initial}=require('./seo.js');
const cat=require('./catalog.json');
const calc=(x={})=>quote(cat,{...initial(),...x});
assert.equal(cat.implantacao_obrigatoria,0);
const values={essencial:[39900,10,2,0,'basico'],growth:[89900,30,5,2,3],autoridade:[159000,60,10,4,5]};
assert.deepEqual(Object.keys(cat.planos),Object.keys(values));
let n=0;
for(const [plan,expected] of Object.entries(values)){
  const p=cat.planos[plan];
  assert.deepEqual([p.mensalidade_centavos,p.temas,p.paginas_mes,p.conteudos_mes,p.concorrentes],expected);
  assert.equal(p.dominios,1);
  for(const site of ['externo','imagine']){
    for(let mask=0;mask<8;mask++)for(const conteudo_um of [0,1,3]){
      const paginas_duas=mask&1,temas_dez=(mask>>1)&1,concorrentes_dois=(mask>>2)&1;
      const extras={paginas_duas,temas_dez,concorrentes_dois,conteudo_um,auditoria_urls_trinta:3};
      const q=calc({plan,site,extras});
      const fee=expected[0]+22900*paginas_duas+6900*temas_dez+14900*concorrentes_dois;
      assert.deepEqual([q.fee,q.once,q.total],[fee,22900*conteudo_um,fee+22900*conteudo_um]);
      assert.match(q.rule,site==='externo'?/não escreve no CMS/:/não concede acesso/);
      n++;
    }
    for(const blocks of [0,1,3]){
      const q=calc({mode:'auditoria',plan,site,extras:{auditoria_urls_trinta:blocks,conteudo_um:2,temas_dez:1}});
      assert.deepEqual([q.fee,q.once,q.total],[0,49000+19000*blocks,49000+19000*blocks]);
      assert.ok(q.units.includes((30+30*blocks)+' URLs'));
      assert.match(q.rule,/Nenhum site/);n++;
    }
  }
}
assert.equal(cat.auditoria_avulsa.implementacao,false);
assert.match(policy({site:'desconhecido',mode:'mensal'}),/não escreve/);
const q=calc({extras:{dominio_adicional:1,projetos_complexos:1}});
assert.equal(q.custom.length,2);assert.equal(q.total,89900);
assert.throws(()=>calc({plan:'toString'}));assert.throws(()=>calc({mode:'inexistente'}));
for(const value of [-1,1.2,Infinity,Number.MAX_SAFE_INTEGER])assert.throws(()=>calc({extras:{conteudo_um:value}}));
for(const v of ['example.org','www.example.com','https://loja.example.org/exemplo','http://exemplo.com.br','https://ação.com.br'])assert.ok(validAddress(v),v);
for(const v of ['', 'nome', 'localhost','127.0.0.1','http://[::1]','http://a:b@example.com','file:///tmp','javascript:alert(1)','ftp://example.org','https://x.internal','https://x.local','a.com:990','http://x y.com','https:///example.org','<b>.com'])assert.ok(!validAddress(v),v);
console.log('OK',n,'combinações em centavos, limites, escopo e validação local de URL');
