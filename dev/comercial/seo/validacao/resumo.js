// Mantém a Conta, a navegação e o fluxo dos pedidos já existentes no Portal.
async function seoPortalDev(){
  const serialSEO=++serial;
  const sales=data.sales+'/servicos/seo/';
  document.body.classList.remove('identity91');
  nav();portal90.mount('seo-v1');
  document.title='Revisão do Imagine SEO | Imagine Portal';
  const back=link(sales+'#simulador','Voltar ao simulador','primary');
  const section=(title,description,body)=>shell('<section class="section" id="seo-review-dev">'+
      head('Imagine SEO · Simulação no Portal',title,description)+body+'</section>');
  section('Conferindo sua seleção','Calculando os valores no Portal…','');
  try{
    const raw=location.hash.slice('#seo-v1='.length);
    if(!portal||raw.length>1500||!raw)throw Error();
    const input=JSON.parse(decodeURIComponent(raw));
    const allowed=['paginas_duas','temas_dez','conteudo_um','concorrentes_dois','auditoria_urls_trinta','projetos_complexos','dominio_adicional'];
    if(!input||Object.keys(input).sort().join()!=='extras,mode,plan,site'||
        !['imagine','externo'].includes(input.site)||!['auditoria','mensal'].includes(input.mode)||
        !['essencial','growth','autoridade'].includes(input.plan)||
        !input.extras||typeof input.extras!=='object'||Array.isArray(input.extras)||
        !Object.entries(input.extras).every(([k,v])=>allowed.includes(k)&&Number.isSafeInteger(v)&&v>=0))throw Error();
    const r=await fetch('/contratar/api',{method:'POST',headers:{'Content-Type':'application/json'},
      cache:'no-store',credentials:'omit',redirect:'error',referrerPolicy:'no-referrer',body:JSON.stringify({op:'seoEstimateDev',input})});
    if(!r.ok)throw Error();
    const z=await r.json();
    if(serial!==serialSEO)return;
    if(z.status!=='simulacao'||z.canPurchase!==false||z.version!=='1.0')throw Error();
    const line=(title,value)=>'<div class="line"><span>'+e(title)+'</span><strong>'+e(value)+'</strong></div>';
    const rows=z.items.map(x=>line(x.units+' × '+x.name,money(x.price)+(x.monthly?'/mês':' avulso'))).join('');
    const notices=z.custom.map(txt=>'<p>'+e(txt)+' Fora dos totais.</p>').join('');
    const limits='<h2>'+e(z.site)+'</h2><p>'+e(z.rule)+'</p><p>Você pode contratar sem Google. Dados do Search Console e do Analytics indisponíveis nesta simulação.</p>';
    section(z.name,z.limits,'<div class="seo-review-grid"><div class="box"><h2>Serviço e adicionais</h2>'+rows+
      notices+limits+'</div><div class="box"><h2>Resumo da simulação</h2>'+
      line('Mensalidade',money(z.fee))+line('Serviços avulsos',money(z.single))+line('Implantação obrigatória',money(0))+
      '<p>Valor inicial de referência</p><strong class="big">'+money(z.total)+'</strong>'+
      '<p>O Portal confirma o ciclo e eventuais proporcionais antes do aceite. Sem crédito de auditoria ou desconto permanente por usar o Imagine Sites.</p>'+
      '<p class="note">Contratação em homologação. Esta consulta não reserva pedido, registra aceite, ativa serviço nem gera cobrança. Seu carrinho foi preservado.</p>'+back+'</div></div>');
  }catch{
    if(serial===serialSEO)section('Não foi possível conferir a seleção','Revise os itens no Comercial. Nenhuma contratação foi realizada.',back);
  }
}