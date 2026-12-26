// Somente composição local. Todos os preços são centavos inteiros.
(() => {
  'use strict';
  const catalog = /*CATALOG837*/null;
  const format = new Intl.NumberFormat('pt-BR', {style:'currency', currency:'BRL', maximumFractionDigits:0});
  const brl = cents => format.format(cents / 100);
  const units = v => Number.isFinite(+v) ? Math.max(0, Math.min(999, Math.floor(+v))) : 0;
  function calculate(data, planId, input) {
    const plan = data.plans.find(p => p.id === planId);
    const count = {number: units(input.number), api: units(input.api)};
    count.calls = Math.min(units(input.calls), count.number+1);
    for (const id of ['voice','transcript','agent']) count[id] = input[id] ? 1 : 0;
    const monthly = [], pending = [], external = [], services = [];
    for (const item of data.extras) {
      const q = count[item.id];
      if (!q) continue;
      if (item.price === null) external.push('IA de mensagens · licença e consumo no Imagine Agentes de IA, à parte.');
      else monthly.push([item.name+(q>1?' × '+q:''), q*item.price]);
    }
    let proposed = 0;
    for (const item of data.once) {
      const q = item.requires ? count[item.requires] : 1;
      if (!q || !input[item.id]) continue;
      if (item.price === null) {
        pending.push(item.name+' · sob consulta, fora do cálculo.');
        continue;
      }
      services.push([item.name+(q>1?' × '+q:''), q*item.price]);
      proposed += q*item.price;
    }
    if (count.voice && !input.setupVoice) pending.push('Ativação específica de voz a confirmar.');
    if (count.voice || count.calls || count.transcript) pending.push('Minutos e excedentes sob avaliação, sujeitos a aceite.');
    if (count.api) pending.push(count.api+' sistema(s) · até 10.000 envios/mês para cada um, sem compartilhar saldo.');
    const addons = monthly.reduce((s,row) => s+row[1],0);
    const recurring = plan.fee+addons;
    const first = recurring+data.implementation;
    return {plan, count, monthly, addons, services, proposed, recurring, first, scenario:first+proposed, pending, external};
  }
  if (typeof document === 'undefined') { module.exports = {calculate,brl}; return; }
  const root = document.querySelector('#wa837');
  if (!root) return;
  const $ = id => root.querySelector('#w-'+id);
  const inputs = [...root.querySelectorAll('.w-controls input')];
  const dialog = $('dialog'), copy = $('copy'), box = dialog.querySelector('textarea');
  const status = dialog.querySelector('[role="status"]');
  let review, opener;
  function show(button, title, detail, text) {
    opener = button;
    $('title').textContent=title;
    $('detail').textContent=detail;
    box.hidden=copy.hidden=!text;
    box.value=text || '';
    status.textContent='';
    dialog.showModal();
    $('close').focus();
  }
  dialog.addEventListener('close', () => opener?.focus());
  $('close').onclick=()=>dialog.close();
  $('review').onclick=e=>show(e.currentTarget,'Sua simulação','Confira a estimativa antes de copiar. Nenhum pedido foi criado.',review);
  copy.onclick=async()=>{
    try {
      await navigator.clipboard.writeText(box.value);
      status.textContent='Resumo copiado.';
    } catch {
      box.focus(); box.select();
      status.textContent='Resumo selecionado. Use a opção Copiar do seu dispositivo.';
    }
  };
  function render() {
    const fields = {};
    for (const el of inputs) fields[el.id.slice(2)] = el.type==='checkbox'? el.checked : el.value;
    const r = calculate(catalog,$('plan').value,fields);
    for (const k of ['number','calls','api']) {
      const el=$(k);
      if ((el.value!=='' || el!==document.activeElement) && (el.value==='' || +el.value!==r.count[k])) el.value=r.count[k];
    }
    const allowed = r.count.number+1;
    $('calls').max = Math.min(999,allowed);
    $('limit').textContent=(+fields.calls>allowed?'Quantidade ajustada. ':'')+
      'Ligações disponíveis em até '+allowed+' número(s) nesta simulação. Números extras não ampliam as franquias.';
    for (const s of catalog.once) {
      if (!s.requires) continue;
      const el=$(s.id);
      el.disabled = !r.count[s.requires];
      if (el.disabled) el.checked=false;
    }
    const summary=$('summary'), lines=['Imagine WhatsApp · estimativa parcial'];
    summary.replaceChildren();
    function row(title,amount,kind='') {
      const div=document.createElement('div'), name=document.createElement('span'), value=document.createElement('b');
      div.className='w-row '+kind;
      name.textContent=title;
      value.textContent=typeof amount==='number'?brl(amount):amount;
      div.append(name,value);
      summary.append(div);
      lines.push(title+' · '+value.textContent);
    }
    function note(text) {
      const p=document.createElement('p');
      p.textContent=text; summary.append(p); lines.push(text);
    }
    row('Plano '+r.plan.name,r.plan.fee);
    for (const item of r.monthly) row(...item,'w-line');
    row('Adicionais mensais',r.addons);
    row('Mensalidade conhecida',r.recurring,'w-total');
    row('Implementação única',catalog.implementation);
    row('Primeiro ciclo conhecido',r.first,'w-total');
    if (r.services.length) {
      note('Serviços pontuais propostos · fora dos totais conhecidos');
      for (const item of r.services) row(...item,'w-line');
      row('Se os valores propostos forem aceitos',r.scenario,'w-scenario');
    } else note('Serviços e ativações opcionais fora dos totais conhecidos.');
    for (const line of [...r.pending,...r.external]) note(line);
    note('Tarifas da Meta e custos externos à parte. A simulação não ativa serviços.');
    review=lines.join('\n');
  }
  for (const input of inputs) {
    input.addEventListener('input',render);
    if (input.type==='number') input.addEventListener('blur',()=>{ if (!input.value) input.value='0'; render(); });
  }
  $('plan').addEventListener('change',render);
  $('reset').onclick=()=>{
    $('plan').value='profissional';
    for (const el of inputs) {if(el.type==='checkbox') el.checked=false; else el.value=0;}
    render();
  };
  for (const button of root.querySelectorAll('[data-w-info]')) {
    button.onclick=()=>show(button,button.dataset.wTitle,button.dataset.wInfo);
  }
  for (const link of root.querySelectorAll('a[href^="#"]')) {
    link.addEventListener('click',e=>{
      if(e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
      if(link.dataset.wPlan) $('plan').value=link.dataset.wPlan;
      if(link.dataset.wAdd) {
        const el=$(link.dataset.wAdd);
        if(el.type==='checkbox') el.checked=true;
        else if(!units(el.value)) el.value=1;
      }
      if(link.dataset.wPlan || link.dataset.wAdd) render();
      const block=root.querySelector(link.hash);
      if (block) block.focus({preventScroll:true});
    });
  }
  render();
})();
