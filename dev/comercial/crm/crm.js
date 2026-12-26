// O CRM usa os dados da vitrine. Nada é gravado ou enviado.
;(() => {
'use strict';
const root=document.getElementById('crm677');
if (!root) return;
const source=/*CATALOGO*/null;

'use strict';
const plans=source.plans;
const storagePrices={0:0,1:7.9,5:19,10:29,25:59,50:99};
const state={plan:2,users:0,rules:0,exec:0,prof:0,connectors:0,agenda:false,storage:0,storageQty:0,setup:0};
const $=id=>document.getElementById(id);const money=v=>Number(v).toLocaleString('pt-BR',{style:'currency',currency:'BRL'});
function recalc(){
 const p=plans[state.plan];
 if(state.plan===0){state.users=0;state.rules=0;state.prof=0;state.connectors=0;state.agenda=false;}
 if(state.plan!==1)state.agenda=false;
 const agendaAvailable=state.plan>=2||(state.plan===1&&state.agenda);
 if(!agendaAvailable)state.prof=0;
 $('agendaToggle').disabled=state.plan!==1;
 $('agendaToggle').checked=state.agenda;
 $('agendaToggle').parentElement.style.opacity=state.plan===1?'1':'.45';
 const optionsEnabled=state.plan>=1;
 for(const name of ['users','rules','connectors']){const x=root.querySelectorAll(`[data-step^="${name}:"]`);x.forEach(b=>{b.disabled=!optionsEnabled;b.style.opacity=optionsEnabled?'1':'.35'})}
 root.querySelectorAll('[data-step^="prof:"]').forEach(b=>{b.disabled=!agendaAvailable;b.style.opacity=agendaAvailable?'1':'.35'});
 for(const name of ['users','rules','exec','prof','connectors'])$(`q-${name}`).textContent=state[name];
 $('planSelect').value=String(state.plan);
 $('selectedDetails').textContent=`Inclui ${p.users} ${p.users===1?'usuário':'usuários'}, ${p.gb} GB para anexos, ${p.funis} ${p.funis===1?'funil':'funis'} e ${p.rules} jornadas ativas*. Capacidade técnica: ${p.execs.toLocaleString('pt-BR')} acionamentos/mês*, conforme detalhes dos planos.`;
 $('storageSelect').value=String(state.storage);
 $('storageQty').value=state.storageQty;
 $('setupSelect').value=String(state.setup);
 const recurringExtras=state.users*29+state.rules*49+state.prof*19+state.connectors*99+(state.agenda?79:0)+storagePrices[state.storage]*state.storageQty;
 const monthly=p.price+recurringExtras,cycle=state.exec*49,first=monthly+cycle+state.setup;
 $('summaryName').textContent='Imagine CRM '+p.name;
 $('sumBase').textContent=money(p.price);$('sumRecurringExtras').textContent=money(recurringExtras);$('sumMonth').innerHTML=`${money(monthly)} <span>/mês</span>`;
 $('sumCycle').textContent=money(cycle);$('sumSetup').textContent=money(state.setup);$('sumFirst').textContent=money(first);
 root.querySelectorAll('[data-plan-card]').forEach(el=>el.classList.toggle('selected',Number(el.dataset.planCard)===state.plan));
 root.querySelectorAll('#compareTable thead th').forEach((el,i)=>el.classList.toggle('chosen',i===state.plan+1));
 root.querySelectorAll('#compareTable tbody tr').forEach(row=>[...row.querySelectorAll('td')].forEach((el,i)=>el.classList.toggle('chosen',i===state.plan)));
 $('selectedDetails').textContent += ' Com extras: '+(p.rules+state.rules*10)+' jornadas e '+(p.execs+state.exec*10000).toLocaleString('pt-BR')+' acionamentos neste ciclo. Retentativas não contam novamente.';
 const cand=plans.find((v,i)=>i>state.plan&&v.users>=p.users+state.users&&v.price<=p.price+state.users*29);
 const note=$('recommend');if(cand){note.hidden=false;note.textContent=`Vale comparar: o plano ${cand.name} inclui ${cand.users} usuários por ${money(cand.price)}/mês, antes dos demais adicionais. Ele também oferece outros recursos.`}else{note.hidden=true;note.textContent=''}
 return {plan:p.name,users:p.users+state.users,monthly,recurringExtras,cycle,setup:state.setup,first};
}
$('planSelect').addEventListener('change',e=>{state.plan=Number(e.target.value);recalc()});
root.querySelectorAll('[data-choose]').forEach(button=>button.addEventListener('click',()=>{state.plan=Number(button.dataset.choose);recalc();$('planSelect').focus({preventScroll:true});$('simulador').scrollIntoView()}));
root.querySelectorAll('[data-step]').forEach(button=>button.addEventListener('click',()=>{const [k,d]=button.dataset.step.split(':');state[k]=Math.min(99,Math.max(0,state[k]+Number(d)));recalc()}));
$('agendaToggle').addEventListener('change',e=>{state.agenda=e.target.checked;recalc()});
$('storageSelect').addEventListener('change',e=>{state.storage=Number(e.target.value);state.storageQty=state.storage?Math.max(1,state.storageQty):0;recalc()});
$('storageQty').addEventListener('change',e=>{state.storageQty=Math.min(100,Math.max(0,Math.trunc(Number(e.target.value))||0));if(state.storageQty>0&&state.storage===0)state.storage=1;recalc()});
$('setupSelect').addEventListener('change',e=>{state.setup=Number(e.target.value);recalc()});
$('copyQuote').addEventListener('click',async()=>{const s=recalc();const parts=[$("selectedDetails").textContent,`Imagine CRM — Proposta em avaliação (Jornadas Inteligentes)`,`Plano: ${s.plan} · ${s.users} usuários totais`,`Mensalidade do plano: ${money(plans[state.plan].price)}`,`Adicionais recorrentes: ${money(s.recurringExtras)}`,`Mensalidade total: ${money(s.monthly)}`,`Capacidade extra de acionamentos neste ciclo: ${money(s.cycle)}`,`Implantação opcional: ${money(s.setup)}`,`Total ilustrativo do primeiro mês: ${money(s.first)}`,`Conectores externos: ${state.connectors} · Profissionais agendáveis extras: ${state.prof}`,`Proposta sujeita a aprovação; não inclui consumo de IA, WhatsApp e terceiros.`].join('\n');try{await navigator.clipboard.writeText(parts);$('copyStatus').textContent='Resumo copiado!'}catch(e){const field=document.createElement('textarea');field.value=parts;document.body.appendChild(field);field.select();const ok=document.execCommand('copy');field.remove();$('copyStatus').textContent=ok?'Resumo copiado!':'Não foi possível copiar automaticamente. Selecione o conteúdo do simulador.';}});
root.querySelectorAll('[data-tab]').forEach(b=>b.addEventListener('click',()=>{const active=b.dataset.tab;root.querySelectorAll('[data-tab]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));root.querySelectorAll('[data-category]').forEach(x=>{x.hidden=active!=='todos'&&x.dataset.category!==active});}));
recalc();
(function(){
'use strict';
const details=source.details;
const cases=source.origins;
const byId=id=>document.getElementById(id);
let priorFocus=null;
function showHelp(key){
 const d=details[key];if(!d)return;
 priorFocus=document.activeElement;
 byId('featureTitle').textContent=d.title;
 byId('featureDescription').textContent=d.description;
 byId('featureExample').textContent=d.example?'Exemplo: '+d.example:'';
 byId('featureExample').hidden=!d.example;
 byId('featureNote').textContent=d.note;
 byId('featureVeil').classList.add('show');byId('featureClose').focus();
}
function closeHelp(){byId('featureVeil').classList.remove('show');if(priorFocus&&priorFocus.focus)priorFocus.focus();}
byId('compareTable').addEventListener('click',e=>{const b=e.target.closest('[data-help]');if(b)showHelp(b.getAttribute('data-help'));});
byId('featureClose').addEventListener('click',closeHelp);byId('featureOk').addEventListener('click',closeHelp);
byId('featureVeil').addEventListener('click',e=>{if(e.target===byId('featureVeil'))closeHelp();});
byId('featureVeil').addEventListener('keydown',e=>{
 if(e.key==='Escape'){e.preventDefault();closeHelp();}
 if(e.key==='Tab'){const a=Array.from(byId('featureVeil').querySelectorAll('button:not([disabled])'));if(!a.length)return;const f=a[0],l=a[a.length-1];if(e.shiftKey&&document.activeElement===f){e.preventDefault();l.focus()}else if(!e.shiftKey&&document.activeElement===l){e.preventDefault();f.focus()}}
});
function groupState(group,open){const header=root.querySelector(`[data-group-header="${group}"]`);if(!header)return;const b=header.querySelector('.group-toggle');b.setAttribute('aria-expanded',String(open));b.setAttribute('aria-label',`${open?'Recolher':'Expandir'} grupo ${b.textContent.trim()}`);root.querySelectorAll(`.compare-feature[data-group="${group}"]`).forEach(row=>row.hidden=!open);}
const groups = [...root.querySelectorAll('[data-group-header]')];
const normalize = value => value.toLocaleLowerCase('pt-BR').normalize('NFD').replace(/[\u0300-\u036f]/g,'').trim();
function filterTable(expand) {
 const q=normalize(byId('compareSearch').value);
 let visible=0;
 for(const header of groups){
   const button=header.querySelector('.group-toggle');
   const group=header.dataset.groupHeader;
   const open=expand ?? (button.getAttribute('aria-expanded')==='true');
   groupState(group,open);
   let matches=0;
   for(const row of root.querySelectorAll(`.compare-feature[data-group="${group}"]`)){
     const help=details[row.querySelector('[data-help]').dataset.help];
     const matched=normalize(row.dataset.label+' '+help.description+' '+help.note).includes(q);
     if(matched) matches++;
     row.hidden=!(open && matched);
     if(!row.hidden) visible++;
   }
   header.hidden=!matches;
 }
 byId('compareCount').textContent=visible+' funcionalidades visíveis';
}
root.querySelectorAll('.group-toggle').forEach(b=>b.addEventListener('click',()=>{
 b.setAttribute('aria-expanded',String(b.getAttribute('aria-expanded')!=='true'));filterTable();
}));
byId('expandGroups').addEventListener('click',()=>filterTable(true));
byId('collapseGroups').addEventListener('click',()=>filterTable(false));
byId('compareSearch').addEventListener('input',()=>filterTable(true));
function updateOrigin(name){const s=cases[name];if(!s)return;
 byId('leadChannel').textContent=s.channel;byId('leadMedium').textContent=s.medium;
 byId('leadCampaign').textContent=s.campaign;byId('leadEvidence').textContent=s.evidence;byId('leadDataNote').textContent=s.note;
 root.querySelectorAll('[data-source]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.source===name)));
}
root.querySelectorAll('[data-source]').forEach(b=>b.addEventListener('click',()=>updateOrigin(b.dataset.source)));
updateOrigin('googleAds');
})();

(function(){
 'use strict';
 const cases=source.cases;
 const byId=id=>document.getElementById(id);
 function setList(id,items,numbered){const box=byId(id);box.replaceChildren();items.forEach((text,i)=>{const li=document.createElement('li');li.textContent=text;box.appendChild(li)});}
 function updateCase(i){const a=cases[i];if(!a)return;
   byId('ci-permissions').textContent='Permissões e integrações · '+a.permission;byId('auto4-case-title').textContent=a.title;byId('auto4-case-subtitle').textContent=a.subtitle;
   byId('auto4-channel').textContent=a.channel;byId('auto4-benefit').textContent=a.benefit;byId('auto4-require').textContent=a.require;
   setList('auto4-before',a.before);setList('auto4-after',a.after);
   root.querySelectorAll('[data-case]').forEach(b=>b.setAttribute('aria-pressed',String(Number(b.dataset.case)===i)));
 }
 root.querySelectorAll('[data-case]').forEach(b=>b.addEventListener('click',()=>updateCase(Number(b.dataset.case))));
 function impact(){const count=Number(byId('auto4-count').value),minutes=Number(byId('auto4-minutes').value),pct=Number(byId('auto4-coverage').value);
  byId('auto4-count-value').textContent=count.toLocaleString('pt-BR');byId('auto4-minutes-value').textContent=minutes+' min';byId('auto4-coverage-value').textContent=pct+'%';
  const hours=count*minutes*pct/6000;byId('auto4-hours').textContent=Number(hours.toFixed(1)).toLocaleString('pt-BR',{maximumFractionDigits:1});
  byId('auto4-calc').textContent=count.toLocaleString('pt-BR')+' eventos × '+minutes+' minutos × '+pct+'% / 60';
 }
 ['auto4-count','auto4-minutes','auto4-coverage'].forEach(id=>byId(id).addEventListener('input',impact));
 const cross = {
  crm:['Avisar sobre lead sem contato','Se o lead ficar sem atendimento efetivo no prazo escolhido, avisar o responsável no CRM.','Aviso interno candidato; não equivale a envio de WhatsApp ou cobrança de IA.'],
  whatsapp:['Encaminhar conversa para o setor certo','Ao receber mensagem, classificar por regra e direcionar à equipe autorizada no Imagine WhatsApp.','Depende do contrato WhatsApp, estado do atendimento, janela de mensagens e fluxos homologados.'],
  sites:['Entregar automaticamente o lead ao CRM','Um formulário do Imagine Sites preserva a origem rastreável e entrega o lead à conta CRM autorizada.','Integração nativa elegível sujeita a contrato de recepção segura e homologação.'],
  performance:['Alertar sobre campanha que exige atenção','Se uma métrica configurada sair do intervalo esperado, sugerir revisão e solicitar aprovação antes de ações de mídia.','Sem alteração automática de orçamento ou anúncios sem autorização e confirmação oficial.'],
  agents:['Solicitar ao SDR a qualificação','Novo lead pode acionar um agente profissional autorizado para qualificar e devolver resultado ao CRM.','Exige licença Imagine Agentes de IA, provedor do cliente, orçamento e canal habilitado.'],
  social:['Publicar apenas conteúdo aprovado','Após aprovação de uma peça, o sistema pode programar a publicação no canal autorizado.','Depende de integração e permissão efetivas; jamais publicar rascunho não aprovado.']
 };
 root.querySelectorAll('[data-cross]').forEach(b=>b.addEventListener('click',()=>{
 const c=cross[b.dataset.cross];if(!c)return;
 byId('crossTitle').textContent=c[0];byId('crossDesc').textContent=c[1];byId('crossCaveat').textContent=c[2];
 root.querySelectorAll('[data-cross]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));
 }));
 const connectors={
 imagine:['Seu site Imagine conectado ao CRM','O formulário entrega novos leads à organização CRM vinculada, com metadados de origem quando disponíveis.','Integração nativa sem taxa de conexão, conforme vínculo elegível e homologação.'],
 external:['Conecte seu site ou landing page atual','Use widget, formulário incorporável ou conector guiado com mapeamento de campos, dados e rastreamento, conforme tecnologia do site.','O conector externo pronto poderá ter cobrança separada. Validar origem, consentimento e entrega antes de ativar.'],
 api:['Integração via API e webhooks','Um sistema próprio transmite leads autenticados, consulta dados autorizados e acompanha eventos por APIs versionadas e limites definidos.','Proposta: API programável completa no Profissional/Empresarial. Nenhum endpoint é real nesta prévia.'],
 meta:['Formulários de leads Meta','Com autorização da empresa, a integração recebe notificações do formulário instantâneo e consulta dados pela API oficial.','Requer aplicativo, permissões e homologação na Meta; não é garantido para todas as contas.']
 };
 root.querySelectorAll('[data-connector]').forEach(b=>b.addEventListener('click',()=>{
 const x=connectors[b.dataset.connector];if(!x)return;
 byId('connectorTitle').textContent=x[0];byId('connectorDesc').textContent=x[1];byId('connectorFoot').textContent=x[2];
 root.querySelectorAll('[data-connector]').forEach(a=>a.setAttribute('aria-pressed',String(a===b)));
 }));
 updateCase(0);impact();
})();


(function(){
'use strict';
const filters=[...root.querySelectorAll('[data-journey-filter]')];
const entries=[...root.querySelectorAll('#automacoes [data-case][data-journey-area]')];
if(!filters.length||!entries.length)return;
filters.forEach(button=>button.addEventListener('click',()=>{
 const group=button.dataset.journeyFilter;
 filters.forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
 let first=null;
 entries.forEach(entry=>{
  const visible=group==='all'||entry.dataset.journeyArea===group;
  entry.hidden=!visible;
  if(visible&&!first)first=entry;
 });
 const active=entries.find(e=>e.getAttribute('aria-pressed')==='true');
 if((!active||active.hidden)&&first)first.click();
}));
 root.querySelectorAll('[data-template-case]').forEach(button=>button.addEventListener('click',()=>{
   const all=root.querySelector('[data-journey-filter="all"]');if(all)all.click();
   const target=root.querySelector('[data-case="'+button.dataset.templateCase+'"]');if(target)target.click();
   const showcase=root.querySelector('.auto4-showcase');if(showcase)showcase.scrollIntoView({behavior:'auto',block:'start'});
 }));
})();

})();
