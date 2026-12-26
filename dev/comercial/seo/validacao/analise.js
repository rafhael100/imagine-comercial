// Executado na mesma função de seo.js. O motor fixado é léxico. Não cria DOM a partir do HTML recebido.
const seoEngineDev=(()=>{
/* ENGINE_STATIC */
  return markup=>{
    if(!markup||markup.length>524288||markup.includes('\0'))throw Error();
    const parts=extractDocumentSections(markup);
    const head=filterStaticHtml(parts.head,{removeScriptsStyles:true});
    const body=filterStaticHtml(parts.body,{removeScriptsStyles:true});
    if(!head.trim()||!body.trim())throw Error();
    const meta=inspectHeadMetadata(head);
    const metaBody=inspectBodyRobotsMetadata(body);
    const named=k=>meta.metas.filter(m=>m.name?.toLowerCase()===k);
    const valid=k=>named(k).length===1&&!!named(k)[0].content?.trim();
    let h1=0;
    for(const t of iterateOpeningHtmlTags(body))if(t.name==='h1')h1++;
    const languages=extractRootHtmlLanguages(markup);
    const aliases=meta.links.filter(l=>l.rel?.toLowerCase().split(/\s+/).includes('canonical'));
    const blocked=meta.invalidCount>0||metaBody.invalidCount>0||[...meta.metas,...metaBody.metas].some(
      m=>/^(robots|googlebot)$/i.test(m.name?.trim())&&/(^|[\s,:])(none|noindex)($|[\s,])/i.test(m.content||''));
    return [!!extractHeadTitleText(head).trim(),valid('description'),h1===1,
      languages.length===1&&!!languages[0],valid('viewport')&&/width\s*=\s*device-width/i.test(named('viewport')[0].content),
      aliases.length===1&&/^https:\/\/[^\s/]+(?:\/|$)/i.test(aliases[0].href||'')&&!hasUnsupportedDocumentBase(markup),!blocked];
  };
})();
const scanText=/* CHECK_NAMES */null;
const registered=new Set(['/','/servicos/','/servicos/seo/','/servicos/imagine-whatsapp/','/servicos/imagine-crm/',
  '/servicos/gestao-de-redes-sociais/','/servicos/anuncios-patrocinados/','/comparar-solucoes/']);
const seFile=by('se-file'),seResult=by('se-findings'),seDoc=by('se-pdf'),seMessage=by('se-file-msg');
const seNote=seMessage.textContent;
let seTicket=0,seLast=null,seAbort=null;
function cancelPreview(){
  seTicket++;seAbort?.abort();seAbort=null;seLast=null;
  by('seo-evaluate').disabled=false;by('se-sample').disabled=false;
  by('se-local').disabled=false;
  delete root.dataset.seReview;
}
function displayPreview(html,kind,origin){
  const checks=seoEngineDev(html);
  seLast={source:kind,checks};
  const pending=checks.filter(ok=>!ok).length;
  root.dataset.seReview=String(pending);
  by('se-origin').textContent=origin+' · '+(pending===0?'Sem pendências nestes sete sinais.':pending===1?'Um ponto para revisar.':pending+' pontos para revisar.');
  const list=by('se-facts');list.replaceChildren();
  checks.forEach((ok,i)=>{
    const row=document.createElement('li'),label=document.createElement('b'),tag=document.createElement('strong');
    label.textContent=scanText[i][0];tag.textContent=ok?'Conferido':'Revisar';
    row.append(label,tag);
    if(!ok){tag.className='se-attend';const detail=document.createElement('small');detail.textContent=scanText[i][1];row.append(detail)}
    list.append(row);
  });
  seMessage.textContent=seNote;seDoc.disabled=false;
  output.textContent=origin+' · Pré-avaliação concluída. Nenhum dado do Google foi consultado.';
  seResult.showModal();seResult.scrollTop=0;
}
async function scanPublic(path){
  const stamp=seTicket;
  const ctrl=new AbortController();seAbort=ctrl;
  const timeout=setTimeout(()=>ctrl.abort(),6500);
  by('seo-evaluate').disabled=by('se-sample').disabled=by('se-local').disabled=true;
  output.textContent='Conferindo o HTML público da página Dev…';
  try{
    if(!registered.has(path)||location.origin!=='https://comercial-dev.imaginecomunica.com.br')throw Error();
    const response=await fetch(path,{method:'GET',credentials:'omit',mode:'same-origin',cache:'no-store',
      referrerPolicy:'no-referrer',redirect:'error',signal:ctrl.signal});
    if(response.status!==200||response.redirected||!/^text\/html(?:;|$)/i.test(response.headers.get('Content-Type')||''))throw Error();
    const reader=response.body.getReader(),decoder=new TextDecoder('utf-8',{fatal:true});
    let text='',length=0;
    try{
      for(;;){
        const {value,done}=await reader.read();if(done)break;
        length+=value.byteLength;
        if(length>524288)throw Error();
        text+=decoder.decode(value,{stream:true});
      }
      text+=decoder.decode();
    }finally{reader.cancel().catch(()=>{})}
    if(stamp===seTicket)displayPreview(text,'dev','Leitura pública do Comercial Dev · '+path);
  }catch{
    if(stamp===seTicket)output.textContent='Não foi possível analisar esta página. Nenhum diagnóstico foi produzido. Tente novamente ou selecione um HTML salvo.';
  }finally{
    clearTimeout(timeout);
    if(stamp===seTicket){
      by('seo-evaluate').disabled=by('se-sample').disabled=by('se-local').disabled=false;seAbort=null;
    }
  }
}
function evaluate(){
  cancelPreview();
  const raw=url.value.trim(),ok=validAddress(raw);
  url.setAttribute('aria-invalid',String(!ok));output.toggleAttribute('data-error',!ok);
  if(!ok){
    output.textContent='Informe um domínio público sem credenciais, como www.suaempresa.com.br.';url.focus();return;
  }
  const u=new URL(/^https?:\/\//i.test(raw)?raw:'https://'+raw);
  if(u.origin===location.origin&&registered.has(u.pathname)&&!u.search&&!u.hash&&!raw.includes('%'))return scanPublic(u.pathname);
  output.textContent='Formato válido. Endereço fora das páginas públicas habilitadas no Dev. Não acessamos o site. Selecione um HTML salvo para analisar o conteúdo localmente.';
  openGuide('seo-check');
}
url.addEventListener('input',cancelPreview);
by('se-sample').onclick=()=>{url.value=location.origin+'/servicos/seo/';evaluate()};
by('se-local').onclick=()=>{seFile.value='';seFile.click()};
seFile.onchange=async()=>{
  const file=seFile.files[0];if(!file)return;
  cancelPreview();const stamp=seTicket;url.removeAttribute('aria-invalid');output.removeAttribute('data-error');
  try{
    if(!/\.html?$/i.test(file.name)||file.size>524288||file.size===0)throw Error();
    const doc=new TextDecoder('utf-8',{fatal:true}).decode(await file.arrayBuffer());
    if(stamp===seTicket)displayPreview(doc,'arquivo','HTML local · Sem acesso ao site ou comprovação de domínio');
  }catch{
    if(stamp===seTicket)output.textContent='Selecione uma página HTML completa em UTF-8, com cabeçalho e corpo, de até 512 KB. Nenhum arquivo foi enviado.';
  }finally{seFile.value=''}
};
by('se-dismiss').onclick=()=>seResult.close();
by('se-advice').onclick=()=>{seResult.close();openGuide('seo-scan')};
seDoc.onclick=async()=>{
  const result=seLast;if(!result||seDoc.disabled)return;
  seDoc.disabled=true;seMessage.textContent='Preparando o PDF preliminar…';
  const ctrl=new AbortController(),timeout=setTimeout(()=>ctrl.abort(),10000);
  try{
    const r=await fetch('/contratar/api',{method:'POST',headers:{'Content-Type':'application/json'},
      credentials:'omit',redirect:'error',mode:'same-origin',cache:'no-store',referrerPolicy:'no-referrer',
      body:JSON.stringify({op:'seoReportDev',input:result}),signal:ctrl.signal});
    if(!r.ok)throw Error();
    const z=await r.json();
    if(seLast!==result||!seResult.open)return;
    if(z.status!=='preliminar'||typeof z.document!=='string'||z.document.length>250000||!z.document.startsWith('JVBERi0'))throw Error();
    const blob=new Blob([Uint8Array.from(atob(z.document),c=>c.charCodeAt(0))],{type:'application/pdf'});
    const link=document.createElement('a');
    link.href=URL.createObjectURL(blob);link.download='Imagine-SEO-Pre-avaliacao.pdf';
    document.body.append(link);link.click();link.remove();setTimeout(()=>URL.revokeObjectURL(link.href),20000);
    seMessage.textContent='PDF preparado. Este resumo não é uma auditoria paga.';
  }catch{if(seLast===result)seMessage.textContent='O PDF está indisponível. Os resultados continuam nesta janela.'}
  finally{clearTimeout(timeout);if(seLast===result)seDoc.disabled=false}
};
