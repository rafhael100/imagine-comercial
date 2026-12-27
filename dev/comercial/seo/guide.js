// Extensão de go() no guia público R89. Reutiliza o histórico visual, voz e controles do Faísca.
if (cat && cat.seo?.help && typeof key==='string' && (key==='seo' || key.startsWith('seo-') || (key==='pay' && last==='seo'))) {
  const seo=cat.seo, local=!!by('seo-v1');
  const plans=seo.url+'#planos';
  last='seo';
  title='Imagine SEO';
  answer=seo.description+'\n'+seo.plans.join('\n')+'\n'+seo.extra;
  choices=[['Ver planos e simular',plans],['Ver auditoria',seo.url+'#auditoria'],pay,more];
  if(local) {
    choices=[['Pré-avaliar meu site','seo-set-url'],['Ajude a escolher','seo-choice'],
      ['Comparar planos','#planos'],['O que pode ser alterado?','seo-scope'],pay,more];
    if(key.startsWith('seo-set-')){
      close();
      document.dispatchEvent(new CustomEvent('seo:choice',{detail:key.slice(8)}));
      return;
    }
    if(key==='seo-check'||key==='seo-choice'){
      title=key==='seo-check'?'Endereço com formato válido':'O que você quer fazer?';
      answer=(key==='seo-check'?'Conferi apenas o formato da URL. Não visitei o site nem fiz um diagnóstico. ':'')+
        'Escolha o seu objetivo para simular uma opção. Para sites complexos, vários domínios ou acesso restrito, solicite uma avaliação individual.';
      choices=[['Quero só o diagnóstico','seo-auditoria'],['Melhorar páginas atuais','seo-essencial'],
        ['Produzir conteúdo todo mês','seo-growth'],['Maior volume e IA avançada','seo-autoridade'],
        ['Preciso de uma avaliação individual','/contato/'],['Ver todas as opções','seo']];
    }
    if(key==='seo-scope'){
      title='Quem faz as alterações?';
      answer='Em sites de terceiros, sua equipe aplica as recomendações. Não escrevemos no CMS, instalamos plugins ou publicamos. No Imagine Sites, só a integração autorizada permite otimizações. Alterações sensíveis exigem aprovação. A auditoria avulsa nunca altera sites.';
      choices=[['Ver as diferenças','#para-quem'],['Escolher serviço','seo-choice'],more];
    }
    if(key==='seo-google'){
      title='Posso contratar sem Google?';
      answer='Sim. A URL pública basta. Search Console é recomendado e Analytics 4 é opcional, com permissão de leitura revogável. Sem conexão, métricas privadas ficam indisponíveis. O Perfil da Empresa é uma etapa futura.';
      choices=[['Ver integrações','#integracoes'],['Escolher serviço','seo-choice'],more];
    }
    if(key==='seo-extras'){
      title='O que muda o preço?';
      answer=seo.addons+' Nada é ativado sem seu aceite. Um segundo domínio exige outro plano e contrato. Projetos especiais ficam sob orçamento.';
      choices=[['Ver adicionais','#adicionais'],['Abrir simulador','#simulador'],more];
    }
    const id=key.slice(4);
    if(key.startsWith('seo-')&&Object.hasOwn(seo.help,id)){
      title=seo.help[id][0];answer=seo.help[id][1];
      choices=[['Simular esta opção','seo-set-'+id],['Escolher outra opção','seo-choice'],['Ver regras do site','seo-scope']];
    }
  }
  if(key==='pay'){
    title='Como funciona o pagamento do SEO?';
    answer=seo.extra+' A primeira mensalidade é devida na contratação. O Portal confirma o ciclo e os valores antes do aceite. Não há crédito da auditoria na assinatura. Esta vitrine não cobra nem ativa serviços.';
    choices=[['Simular valores',seo.url+'#simulador'],['Ver regras',seo.url+'#duvidas'],more];
  }
}