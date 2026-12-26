;(function () {
  'use strict';
  // Somente apresentação e simulação em centavos. Nenhuma instrução de execução.
  const initial = () => ({mode:'mensal', plan:'growth', site:'externo', extras:{}});
  const policy = s => {
    if(s.mode==='auditoria') return 'A Auditoria Avulsa entrega o diagnóstico em PDF. Nenhum site é alterado, mesmo quando foi desenvolvido pela Imagine.';
    if(s.mode==='mensal' && s.site==='imagine') return 'Apenas sites Imagine com vínculo nativo confirmado e autorização podem receber ajustes técnicos de baixo risco. Publicações e mudanças sensíveis exigem aprovação. Esta seleção não concede acesso.';
    return 'Site externo. Você recebe análises, recomendações e conteúdos previstos no plano. Sua equipe implementa. A Imagine não escreve no CMS, instala plugins, edita código ou páginas nem publica.';
  };
  function quote(cat, s) {
    const monthly=s.mode==='mensal', p=cat.planos[s.plan], a=cat.auditoria_avulsa;
    if ((!monthly && s.mode!=='auditoria') || !Object.hasOwn(cat.planos,s.plan)) throw Error('Confira a seleção');
    const base=monthly?p.mensalidade_centavos:a.preco_unico_centavos;
    let repeat=0, once=monthly?0:base;
    const selected=[], custom=[];
    for(const [k,ad] of Object.entries(cat.adicionais)) {
      const units=s.extras[k]||0;
      if(!units) continue;
      if(!Number.isSafeInteger(units)||units<0) throw Error('Quantidade inválida');
      if(ad.tipo) {
        custom.push(k==='dominio_adicional'?'Domínio adicional com contrato e plano independentes':'Projeto complexo sob orçamento');
        continue;
      }
      if(monthly===(k==='auditoria_urls_trinta')) continue;
      const cents=units*ad.preco_centavos;
      const perMonth=ad.recorrencia==='mensal';
      if(perMonth) repeat+=cents; else once+=cents;
      selected.push({name:ad.nome,units,cents,perMonth});
    }
    const fee=(monthly?base:0)+repeat;
    const total=fee+once;
    if(!Number.isSafeInteger(total)) throw Error('Total inválido');
    const plus=k=>s.extras[k]||0;
    const units=monthly?
      [p.paginas_mes+2*plus('paginas_duas')+' páginas/mês',p.temas+10*plus('temas_dez')+' temas',
       p.conteudos_mes+' conteúdos/mês',...(plus('conteudo_um')?[plus('conteudo_um')+' conteúdo(s) avulso(s)']:[]),
       typeof p.concorrentes==='number'?'até '+(p.concorrentes+2*plus('concorrentes_dois'))+' concorrentes':
       'concorrência básica'+(plus('concorrentes_dois')?' + 2 concorrentes':'')]:
      ['até '+(a.urls+30*plus('auditoria_urls_trinta'))+' URLs','até '+a.temas+' temas','até '+a.concorrentes+' concorrentes'];
    return {name:monthly?'Imagine SEO '+p.nome:'Auditoria SEO Avulsa',units:'1 domínio · '+units.join(' · '),
      base,repeat,once,fee,total,selected,custom,rule:policy(s)};
  }
  // Não há requisição à URL, DNS, armazenamento, envio ao guia ou geração de métricas.
  function validAddress(raw) {
    if(typeof raw!=='string'||raw.length>2048) return false;
    const value=raw.trim();
    if(!value||/[\s\\<>"\u0000-\u001f]/.test(value)||/^(?!https?:\/\/)[a-z][a-z\d+.-]*:/i.test(value)) return false;
    try {
      const candidate=/^https?:\/\//i.test(value)?value:'https://'+value;
      if(!/^https?:\/\/[^/?#]/i.test(candidate))return false;
      const u=new URL(candidate), host=u.hostname;
      return !u.username&&!u.password&&!u.port && !candidate.split('/')[2].includes('@')
        && host.length<=253 && /^(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+(?:[a-z]{2,63}|xn--[a-z0-9-]{2,59})$/.test(host)
        && !/\.(?:local|localhost|internal|lan|home|onion|invalid|test|arpa)$/.test(host);
    }catch{return false}
  }
  if(typeof document==='undefined'){module.exports={initial,quote,validAddress,policy};return}
  const root=document.getElementById('seo-v1');
  if(!root)return;
  const cat=/*SEO_DATA*/null;
  const by=id=>document.getElementById(id);
  const each=(selector,fn)=>root.querySelectorAll(selector).forEach(fn);
  const money=n=>(n/100).toLocaleString('pt-BR',{style:'currency',currency:'BRL'});
  const set=(id,v)=>{by('se-'+id).textContent=v};
  let state=initial(), summary='';
  const modal=by('se-dialog'), url=by('site-url'), output=by('url-result');
  const hint=output.textContent;
  function render(){
    const q=quote(cat,state), monthly=state.mode==='mensal';
    each('[data-se-mode]',el=>el.setAttribute('aria-pressed',String(el.dataset.seMode===state.mode)));
    each('[data-se-site]',el=>el.setAttribute('aria-pressed',String(el.dataset.seSite===state.site)));
    by('se-plan').value=state.plan;
    by('se-month').hidden=by('se-recurring').hidden=!monthly;
    by('se-blocks').hidden=by('se-audit-info').hidden=monthly;
    set('site-label',(monthly?'3':'2')+'. Seu site');
    each('[type="checkbox"]',el=>{el.checked=!!state.extras[el.name]});
    each('[data-less]',el=>{
      const k=el.dataset.less, n=state.extras[k]||0;
      set(k,n);el.disabled=!n;
    });
    set('policy',q.rule);set('name',q.name);set('units',q.units);
    set('base-label',monthly?'Plano mensal':'Auditoria avulsa');
    set('base',money(q.base));set('add',money(q.repeat));set('single',money(monthly?q.once:q.once-q.base));
    by('se-single').previousElementSibling.textContent=monthly?'Conteúdos avulsos':'Blocos adicionais de URLs';
    set('fee',money(q.fee));set('total',money(q.total));
    by('se-quote').hidden=!q.custom.length;
    set('quote',q.custom.join('. ')+'. Fora dos totais, com proposta e aceite à parte.');
    const lines=[q.name+' · '+money(q.base)+(monthly?'/mês':' uma vez'),q.units,
      state.site==='imagine'?'Site Imagine':'Site de terceiros',
      ...q.selected.map(x=>x.units+' × '+x.name+' · '+money(x.cents)+(x.perMonth?'/mês':' avulso')),
      'Mensalidade de '+money(q.fee),'Avulsos de '+money(q.once),'Valor inicial de referência de '+money(q.total),
      ...q.custom.map(c=>c+' (fora do total)')];
    set('review-text',lines.join('\n'));set('review-rule',q.rule);
    summary=lines.concat([q.rule,'Sem taxa obrigatória de implantação. Simulação sem contratação ou ativação.']).join('\n');
    set('feedback','');by('se-manual').hidden=true;by('se-manual').value='';
  }
  function choose(mode,plan){
    if(mode!==state.mode) state.extras={};
    state.mode=mode;
    if(plan)state.plan=plan;
    render();
  }
  function jump(id){
    const target=by(id);
    if(!target)return;
    if(location.hash!=='#'+id)history.pushState(null,'','#'+id);
    target.scrollIntoView({block:'start'});
    const focus=id==='inicio'?url:target.querySelector('h2')||target;
    if(focus!==url)focus.tabIndex=-1;
    focus.focus({preventScroll:true});
  }
  function openGuide(key){
    const launch=by('launch84');
    if(launch&&!launch.hidden)launch.click();
    document.dispatchEvent(new CustomEvent('seo:guide',{detail:key}));
  }
  function evaluate(){
    const ok=validAddress(url.value);
    url.setAttribute('aria-invalid',String(!ok));output.toggleAttribute('data-error',!ok);
    output.textContent=ok?'Formato válido. O site não foi acessado. O Faísca pode orientar sua escolha nesta demonstração.':
      'Informe um domínio público, como www.suaempresa.com.br, sem credenciais ou endereços internos.';
    if(ok)openGuide('seo-check');else url.focus();
  }
  url.addEventListener('input',()=>{url.removeAttribute('aria-invalid');output.removeAttribute('data-error');output.textContent=hint});
  url.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();evaluate()}});
  by('seo-evaluate').onclick=evaluate;
  by('se-help').onclick=()=>openGuide('seo-choice');
  each('[data-se-mode]',el=>el.onclick=()=>choose(el.dataset.seMode));
  each('[data-se-site]',el=>el.onclick=()=>{state.site=el.dataset.seSite;render()});
  each('[type="checkbox"]',el=>el.onchange=()=>{state.extras[el.name]=Number(el.checked);render()});
  each('[data-less],[data-more]',el=>el.onclick=()=>{
    const k=el.dataset.more||el.dataset.less;
    state.extras[k]=Math.max(0,(state.extras[k]||0)+(el.dataset.more?1:-1));render();
  });
  by('se-plan').onchange=e=>choose('mensal',e.target.value);
  each('[data-se-plan]',el=>el.onclick=()=>{choose('mensal',el.dataset.sePlan);jump('simulador')});
  by('select-audit').onclick=()=>{choose('auditoria');jump('simulador')};
  each('[data-se-extra]',el=>el.onclick=()=>{
    const k=el.dataset.seExtra;
    if(k!=='projetos_complexos') choose(k==='auditoria_urls_trinta'?'auditoria':'mensal');
    state.extras[k]=['conteudo_um','auditoria_urls_trinta'].includes(k)?(state.extras[k]||0)+1:1;
    render();jump('simulador');
  });
  by('se-reset').onclick=()=>{state=initial();render();set('feedback','Simulação restaurada.');jump('simulador')};
  by('se-review').onclick=()=>modal.showModal();
  by('se-close').onclick=()=>modal.close();
  by('se-copy').onclick=async()=>{
    const text=summary;
    try{await navigator.clipboard.writeText(text);if(summary===text)set('feedback','Resumo copiado.')}
    catch{const box=by('se-manual');box.value=summary;box.hidden=false;box.select();set('feedback','Selecione e copie o resumo abaixo.')}
  };
  document.addEventListener('seo:choice',e=>{
    if(e.detail==='url')return jump('inicio');
    if(e.detail==='auditoria')choose('auditoria');
    else if(Object.hasOwn(cat.planos,e.detail))choose('mensal',e.detail);
    else return;
    jump('simulador');
  });
  const menu=by('se-menu');
  const collapse=()=>menu.setAttribute('aria-expanded','false');
  menu.onclick=()=>menu.setAttribute('aria-expanded',String(menu.getAttribute('aria-expanded')!=='true'));
  document.addEventListener('click',e=>{
    if(!menu.contains(e.target))collapse();
    const link=e.target.closest('a[href^="#"]');
    if(!link||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
    const id=link.hash.slice(1);
    if(id&&root.contains(by(id))){e.preventDefault();jump(id)}
  });
  document.addEventListener('keydown',e=>{
    if(e.key==='Escape'&&menu.getAttribute('aria-expanded')==='true'){collapse();menu.focus()}
  });
  const header=document.querySelector('header.header');
  if(header&&window.ResizeObserver)new ResizeObserver(()=>root.style.setProperty('--se-top',header.offsetHeight+'px')).observe(header);
  const links=Array.from(by('se-links').querySelectorAll('a'));
  let scheduled=false;
  function active(){
    scheduled=false;
    const bar=menu.parentElement.getBoundingClientRect();
    const edge=bar.bottom+50;
    const y=bar.top<0 ? innerHeight-65 : bar.top+(menu.offsetHeight?7:9);
    document.documentElement.style.setProperty('--seo-launch-top',Math.round(y)+'px');
    const current=links.filter(a=>by(a.hash.slice(1)).getBoundingClientRect().top<=edge).at(-1);
    for(const a of links)if(a===current)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current');
  }
  window.addEventListener('scroll',()=>{if(!scheduled){scheduled=true;requestAnimationFrame(active)}},{passive:true});
  window.addEventListener('resize',active);
  window.addEventListener('load',active);
  render();active();
})();
