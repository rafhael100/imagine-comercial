"""Interface do cliente, com o cabeçalho, a sessão e o Faísca da Conta Dev."""
class SitesClienteDev(SitesTrilhaDev):
    icons={**SeoClienteDev.icons,
      'projetos':'M2 6h7l2 2h11v12H2Z M2 11h20',
      'briefing':SeoClienteDev.icons['conteudos'],
      'marca':'M4 4h16v16H4z M5 18l6-7 5 5 2-2 2 2 M15 9a1 1 0 1 0 0-2 1 1 0 1 0 0 2',
      'busca':SeoClienteDev.icons['diagnostico'],
      'previa':'M2 4h20v13H2z M12 17v4 M7 21h10 M2 8h20',
      'revisao':SeoClienteDev.icons['aprovacoes'],
      'versoes':'M4 11a8 8 0 1 1 1 6 M4 5v6h5 M12 7v6l3 2',
      'entrega':'M12 2a10 10 0 1 0 0 20 10 10 0 1 0 0-20 M2 12h20 M12 2q-9 10 0 20 9-10 0-20',
      'manutencao':'M3 4h18v13H9l-6 4z M7 9h10 M7 13h5',
      'arquivos':SeoClienteDev.icons['exportar']}
    tips={
      'inicio':'A etapa em destaque indica o que falta para conferir a entrega. Cada projeto tem sua própria trilha.',
      'projetos':'Use um projeto por site ou campanha. Os projetos arquivados conservam a prévia e as versões.',
      'briefing':'Explique quem vai visitar a página, o que procura e o próximo passo que você espera. Não inclua senhas ou dados de clientes.',
      'marca':'Indique arquivos liberados para uso. Descreva o que deve aparecer e evite links privados ou com tokens.',
      'paginas':'Abra com o benefício principal. Em seguida, responda às dúvidas mais comuns e ofereça uma ação clara.',
      'busca':'Use a linguagem do visitante. O título e a descrição são sugestões. Buscadores podem exibir outros trechos.',
      'previa':'Verifique legibilidade, ordem das informações e destino do botão em cada página. Esta é uma prévia de conteúdo.',
      'revisao':'Cite a página, o trecho atual e o resultado esperado. Uma edição gera outra versão e exige nova conferência.',
      'versoes':'Selecione um registro para comparar com a versão atual. A restauração cria um rascunho e preserva o histórico.',
      'entrega':'Domínio é o endereço do site. A Imagine cuida da implantação técnica após as aprovações do Portal.',
      'manutencao':'Descreva uma mudança por pedido. Inclua página, trecho e prioridade. A contratação e os prazos ficam no Portal.',
      'conexoes':'Defina com sua equipe o destino dos contatos e os indicadores que quer acompanhar antes de ativar uma integração.',
      'arquivos':'Guarde o PDF para a conferência. O arquivo de dados contém o conteúdo do projeto e deve ficar com sua equipe.'}

    def screen(self,body):
        raw,nonce,cc=box24('sites','<!--sites-client-slot-->')
        head,tail=raw.split('<!--sites-client-slot-->')
        page=head.split('<main>')[0]
        require('<header>' in page and '<script' in tail and '<nav' in page)
        page=page.replace('</style>',SEO3_STYLE.replace('#seo-','#sites-')+SITES4_STYLE+'</style>',1)
        page=page.replace('<header>','<a class="skip" href="#conteudo">Pular para o conteúdo</a><header>',1)
        page=page.replace('</nav>','<a href="'+E(ORIGIN['portal']+'/via-conta/painel')+'">'+self.icon('plano')+'Central Financeira</a></nav>',1)
        groups={'inicio':'Planejamento','paginas':'Conteúdo','revisao':'Validação','manutencao':'Acompanhamento'}
        menu=''
        for k,label in self.names.items():
            if k in groups:menu+='<small>'+groups[k]+'</small>'
            active=' aria-current="page"' if self.tab==k else ''
            count={'manutencao':self.opened,'revisao':int(self.state in ('Ajustes','Em revisão'))}.get(k,0)
            badge='<em>'+str(count)+'</em>' if count else ''
            menu+=f'<a href="{E(self.link(k))}"{active}>{self.icon(k)}{label}{badge}</a>'
        aside='<aside><button type="button" id="sites-menu" aria-controls="sites-nav" aria-expanded="false">'+self.icon('menu')+' Menu do projeto</button><nav id="sites-nav" aria-label="Imagine Sites">'+menu+'</nav></aside>'
        switch='<details class="switch"><summary>'+E(self.name if self.pid else 'Selecionar projeto')+'</summary>'
        for k,(_,_,d) in self.projects.items():
            if not d.get('arch'):switch+='<a href="?t=inicio&amp;p='+E(k)+'">'+E((d.get('c') or {}).get('name','Revisar briefing'))+'</a>'
        switch+=self.a('briefing','+ Novo projeto',new=1)+self.a('projetos','Ver todos e arquivo')+'</details>'
        h='<div class="wrap" data-sites-client="4">'+aside+'<main id="conteudo" tabindex="-1">'
        h+='<div class="top"><div><small>Imagine Sites &nbsp; / &nbsp; Área do cliente · Dev</small><h1>'+self.names[self.tab]+'</h1></div>'+switch+'</div>'
        guide='<details class="help"><summary>'+self.robot+'Ajuda do Faísca</summary><p>'+E(self.tips[self.tab])+'</p>'+self.a('inicio','Ver minha trilha →')+'</details>'
        footer,script=tail.split('</main>',1)
        script=script.replace('</script>','\n;'+SITES4_UI+'\n</script>',1)
        return page+h+body+guide+footer+'</main></div>'+script,nonce,cc

    def render(self,db):
        found=re.search(r'src="(data:image/webp;base64,[\w+/=]+)" id="face84"',globals().get('WIDGET89','') or PAGE80)
        self.robot='<img alt="" src="'+found[1]+'">' if found else self.icon('geo')
        self.portal='<a href="'+E(ORIGIN['portal']+'/via-conta/painel')+'">Abrir o Portal →</a>'
        self.new=self.q.get('new')=='1' or self.q.get('edit')=='1' and not self.pid
        if self.new and self.tab=='briefing':
            self.pid,self.version,self.state,self.opened='',0,'Rascunho',0
        if self.tab not in ('inicio','projetos','briefing','conexoes') and not self.pid:
            return self.invite()
        if self.archived and self.pid and self.tab not in ('projetos','versoes','arquivos','previa'):
            return '<section class="card"><h2>Projeto arquivado</h2><p>Reative o projeto para retomar a trilha.</p>'+self.form('archive','Reativar projeto')+'</section>'
        return getattr(self,'view_'+self.tab)(db)

    def invite(self):
        return self.hero(self.names[self.tab],self.tips[self.tab],'briefing','Começar pelo briefing')+self.trail()
    def hero(self,title,detail,tab,button):
        return '<section class="hero"><div><small>'+self.icon('geo')+' Faísca &nbsp; · &nbsp; Próximo passo</small><h2>'+E(title)+'</h2><p>'+E(detail)+'</p>'+self.a(tab,button+' →','btn')+'</div><div class="art" aria-hidden="true">'+self.robot+'</div></section>'
    def trail(self):
        steps=self.stages()
        done=sum(bool(s[-1]) for s in steps)
        current=self.next_step()[0]
        h=f'<section class="card trail"><div class="between"><h2>Trilha do projeto</h2><b>{done} de 7</b></div><progress value="{done}" max="7" aria-label="Etapas concluídas"></progress>'
        for n,(k,title,note,ok) in enumerate(steps,1):
            style='done' if ok else 'next' if k==current else ''
            mark=self.icon('ok')+'<span class="sr">Concluída</span>' if ok else str(n)
            h+=f'<a class="step {style}" href="{E(self.link(k))}"><span>{mark}</span><div><b>{title}</b><p>{note}</p></div>'+self.icon('seta')+'</a>'
        return h+'</section>'
    def view_inicio(self,db):
        k,title,note,_=self.next_step()
        button={'marca':'Definir a identidade','paginas':'Preparar páginas','busca':'Revisar títulos','previa':'Abrir prévia',
                'revisao':'Ver revisão','entrega':'Ver lista de entrega','arquivos':'Abrir meus arquivos'}.get(k,'Revisar briefing')
        if k=='previa':title='Seu conteúdo está pronto para revisão'
        if k=='arquivos':title='Conferência concluída'
        if not self.pid:
            title,note,button='Como será o seu site?','Conte o que sua empresa oferece. Vou ajudar você a reunir os materiais, conferir cada página e acompanhar a entrega.','Começar meu projeto'
        elif self.state=='Ajustes':
            k,title,note,button='revisao','Há ajustes para revisar',self.data.get('reason','Veja as observações e atualize o briefing.'),'Ver ajustes'
        elif self.state=='Em revisão':
            k,title,note,button='revisao','Sua prévia está pronta','Confira as páginas e registre a decisão sobre esta versão.','Revisar agora'
        elif k=='entrega' and not self.c.get('domain'):
            k,note,button='briefing','Informe o endereço pretendido e confira a nova versão.','Informar domínio'
        def metric(k,label,val,hint):
            return f'<a href="{E(self.link(k))}"><span>{self.icon(k)}{label}</span><strong>{val}</strong><p>{hint}</p></a>'
        counts=metric('paginas','Páginas',len(self.pages),'Neste projeto')+metric('marca','Materiais',len(self.materials),'Referências')
        counts+=metric('versoes','Versão','v'+str(self.rev) if self.rev else '—','Conteúdo atual')+metric('manutencao','Pedidos',self.opened,'Em aberto')
        info='<section class="card"><h2>'+E(self.name if self.pid else 'Qual formato escolher?')+'</h2>'
        if self.pid:
            info+='<small>'+E(self.formats.get(self.kind,self.kind))+'</small><p>'+E(self.c.get('domain') or 'Domínio a definir')+'</p><b class="pill">'+E(self.state)+'</b>'
            info+='<p>'+self.a('previa','Conferir a prévia →')+'</p><hr><h3>Atividade recente</h3>'
            for v,at,event in self.history(db,3):
                info+='<p>'+self.a('versoes',event,rev=v)+'<br>'+E(at)+'</p>'
        else:
            for name,description in [('One Page','Sua empresa, serviços e contato em uma página.'),('Landing Page','Uma oferta com foco em uma ação de campanha.'),('Site completo','Páginas internas para organizar serviços e informações.')]:
                info+='<h3>'+name+'</h3><p>'+description+'</p>'
            info+='<hr><p>Consulte seu contrato no Portal antes de escolher o formato.</p>'+self.portal
        return self.hero(title,note,k,button)+'<div class="metrics">'+counts+'</div><div class="duo">'+self.trail()+info+'</section></div>'

    def history(self,db,n,offset=0):
        return db.execute('select v,at,action from changes where org=? and who=? and app=? and id=? order by v desc limit ? offset ?',(*self.key,n,offset))


    def view_projetos(self,db):
        active=sum(not r[2].get('arch') for r in self.projects.values())
        archive=self.q.get('archive')=='1'
        h='<section class="card"><div class="between">'+self.a('briefing','+ Novo projeto','btn',new=1)
        h+=self.a('projetos',f'Ativos ({active})',archive=0)+self.a('projetos',f'Arquivo ({len(self.projects)-active})',archive=1)+'</div>'
        h+='<h2 class="space">'+('Arquivo' if archive else 'Projetos ativos')+'</h2><label>Filtrar por nome ou formato<input type="search" id="sites-filter"></label>'
        for i,(v,at,d) in self.projects.items():
            if bool(d.get('arch'))!=archive:continue
            c=d.get('c') or {}
            tab='previa' if archive else 'inicio'
            h+='<div class="project"><div><small>'+E(c.get('kind','Projeto'))+' · '+E(d.get('state','Incompleto'))+'</small>'
            h+='<h3><a href="?p='+E(i)+'&amp;t='+tab+'">'+E(c.get('name','Revisar briefing'))+' →</a></h3><p>'+E(at)+'</p></div>'
            h+='<form action="painel" method="post">'+''.join(self.hidden(k,x) for k,x in dict(p=i,id=i,op='archive',proof=self.proof,v=v).items())+'<button class="quiet">'+('Reativar' if archive else 'Arquivar')+'</button></form></div>'
        return h+'<p id="sites-none" role="status"'+(' hidden' if ('class="project"' in h) else '')+'>Nenhum projeto nesta lista.</p></section>'

    @staticmethod
    def hidden(k,x):
        return '<input type="hidden" name="'+k+'" value="'+E(x)+'">'

    def view_briefing(self,db):
        new=not self.pid
        c={} if new else self.c
        h='<section class="card"><h2>'+('Conte sobre seu projeto' if new else 'Objetivo e público')+'</h2>'
        h+='<p>Vamos preparar uma proposta de conteúdo. Escolher um formato aqui não altera seu contrato.</p>'
        f='<div class="pair">'+self.field('name','Nome do projeto',c.get('name',''),130,'Ex. Oficina da Praça')
        f+=self.select('kind','Formato previsto',self.formats,c.get('kind'))+'</div><p id="kind-guide" aria-live="polite"></p>'
        f+=self.field('goal','O que o visitante deve fazer?',c.get('goal',''),250,'Ex. Pedir um orçamento de instalação')
        f+=self.field('brief','Quem é o público e o que ele procura?',c.get('brief',''),900,area=True)
        f+=self.field('offer','Serviços, produtos e diferenciais',c.get('offer',''),600,area=True)
        f+='<div class="pair">'+self.field('region','Região de atendimento (opcional)',c.get('region',''),130,required=False)
        f+=self.field('domain','Domínio pretendido (opcional)',c.get('domain',''),253,'empresa.com.br',required=False)+'</div>'
        priv=c.get('privacy') or {}
        f+='<h3>Privacidade do site</h3><p>Informe apenas dados públicos da organização. Você pode salvar e completar antes da revisão. Se o site não coleta dados, explique isso nos campos correspondentes.</p>'
        for k,(label,limit) in SitesPrivacy.labels.items():
            f+=self.field(k,label,priv.get(k,''),limit,area=limit>300,required=False)
        f+=self.select('priv_mode','Recursos previstos',SitesPrivacy.modes,priv.get('priv_mode','essenciais'))
        f+='<p>Medição de audiência, publicidade, vídeos externos e chat precisam de integração e nova verificação antes da entrega.</p>'
        f+='<p>Você pode informar o domínio depois. Não alteramos o DNS. Mudanças no briefing exigem nova revisão.</p>'
        return h+self.form('novo' if new else 'briefing','Salvar e preparar a marca →',f)+'</section>'

    def view_marca(self,db):
        c=self.c
        h='<section class="card"><h2>Como sua marca deve aparecer?</h2>'
        f=self.field('brand','Nome que aparece no site',c.get('brand',self.name),130)
        f+='<div class="pair">'+self.field('tone','Tom de voz',c.get('tone',''),130,'Ex. Próximo e profissional')+self.field('color','Cor da marca',c.get('color','#F9941D'),7,kind='color')+'</div>'
        f+=self.field('directions','Direção visual (opcional)',c.get('directions',''),700,'Imagens, estilo e elementos que devemos evitar',True,False)
        h+=self.form('marca','Salvar identidade e seguir →',f)+'</section><section class="card"><h2>Materiais de referência</h2>'
        h+='<p>Salve as alterações da marca antes de adicionar uma referência. Use links HTTPS públicos autorizados. Eles ficam registrados no briefing, sem baixar arquivos. Não inclua senhas nem links com credenciais.</p>'
        for i,m in enumerate(self.materials):
            h+='<div class="project"><div><b>'+E(m['name'])+'</b><p>'+E(m['url'])+'<br>'+E(m['note'])+'</p></div>'+self.form('retirar','Retirar referência',self.hidden('pos',i))+'</div>'
        f=self.field('asset','Nome do material','',130,'Ex. Logotipo em fundo branco')+self.field('url','Link do material','',500,kind='url')
        f+=self.field('note','Como usar (opcional)','',280,required=False)+self.tick('rights','Tenho autorização para indicar este material.')
        return h+self.form('material','Adicionar referência',f)+'</section>'

    def tabs(self,area):
        h='<div class="pagenav">'
        for i,p in enumerate(self.pages):
            h+=self.a(area,p['title'],'pill active' if self.n==i else 'pill',page=i)
        if area=='paginas' and self.multi:h+=self.a(area,'+ Página interna','pill',page=len(self.pages))
        return h+'</div>'

    def view_paginas(self,db):
        p=self.pg
        h='<section class="card"><h2>Mapa do site</h2><p>'+('A página inicial é fixa. Organize o menu das páginas internas abaixo.' if self.multi else 'Seu formato reúne todas as seções em uma página.')+'</p>'
        if self.n>0 and not self.multi:return h+self.a('paginas','Abrir a página principal')+'</section>'
        h+=self.tabs('paginas')+'</section><section class="card"><h2>'+('Página inicial' if not self.n else 'Página interna')+'</h2>'
        f=self.hidden('pos',self.n)+self.field('title','Nome no menu',p.get('title','' if self.n else 'Início'),90)
        if self.n:f+=self.field('slug','Caminho depois da barra',p.get('slug',''),90,'Ex. nossos-servicos')
        f+=self.field('headline','Chamada principal',p.get('headline',''),130,'O que o visitante ganha?')
        f+=self.field('copy','Texto de apresentação',p.get('copy',''),6000,area=True)
        f+=self.field('benefits','Benefícios ou serviços, um por linha',p.get('benefits',''),900,area=True)
        f+=self.field('extra','Informações complementares (opcional)',p.get('extra',''),1200,'Ex. Perguntas frequentes ou horários',True,False)
        f+='<div class="pair">'+self.field('cta','Texto do botão',p.get('cta',''),130,'Ex. Pedir orçamento')+self.field('url','Destino HTTPS do botão',p.get('url',''),900,kind='url')+'</div>'
        h+=self.form('pagina','Salvar página e revisar SEO →',f)
        if p and self.n:
            h+='<hr><h3>Organizar no menu</h3><div class="row">'
            for step,label in [(-1,'Mover para cima'),(1,'Mover para baixo')]:
                if 0<self.n+step<len(self.pages):h+=self.form('mover',label,self.hidden('pos',self.n)+self.hidden('dir',step))
            h+='</div><details><summary>Retirar página desta versão</summary>'+self.form('remover','Retirar página',self.hidden('pos',self.n)+self.tick('confirm','Quero retirar esta página e revisar o novo rascunho.'))+'</details>'
        return h+'</section>'

    def view_busca(self,db):
        if not self.pg:return self.hero('Qual é a sua primeira página?','Salve a apresentação para planejar como ela vai aparecer na busca.','paginas','Preparar conteúdo')
        p=self.pg
        h=self.tabs('busca')+'<section class="card"><h2>Como o visitante encontra esta página?</h2><p>Confira uma simulação do resultado. O buscador pode adaptar o texto.</p>'
        h+='<div class="snippet"><small>'+E(self.c.get('domain') or 'seu-dominio')+'/'+E(p['slug'])+'</small><h3 id="meta-title"></h3><p id="meta-copy"></p></div>'
        f=self.hidden('pos',self.n)+self.field('term','Busca principal',p.get('term',''),90)
        f+=self.field('meta','Título sugerido',p.get('meta',p['headline'][:90]),90)
        f+=self.field('description','Descrição',p.get('description',p['copy'][:160]),230,area=True)
        f+='<p id="meta-check" role="status"></p><h3>Conversão</h3><p>'+E(p['cta'])+' → '+E(p['url'])+'</p>'
        if self.kind=='Landing page':f+=self.field('form','Campos desejados no formulário (opcional)',p.get('form',''),260,'Nome, e-mail e telefone',required=False)+'<p>Informe os nomes dos campos. A prévia não coleta nem envia contatos.</p>'
        return h+self.form('busca','Salvar e abrir prévia →',f)+'</section>'


    def sample(self,p,export=False):
        return self.sample_for(self.c,p,export)

    @staticmethod
    def sample_for(c,p,export=False,live=False):
        color=c.get('color','')
        if not re.fullmatch('#[a-fA-F0-9]{6}',color):color='#F9941D'
        title='h1' if export else 'h3'
        h='<article class="mock" style="border-top:6px solid '+color+'"><div class="mockhead"><strong>'+E(c.get('brand') or c.get('name',''))+'</strong>'
        h+='<span>'+E(p['title'])+'</span></div><div class="pitch"><'+title+'>'+E(p['headline'])+'</'+title+'><p>'+E(p['copy'])+'</p></div>'
        h+='<ul>'+''.join('<li>'+E(x.strip())+'</li>' for x in p['benefits'].splitlines() if x.strip())+'</ul>'
        if p.get('extra'):h+='<p>'+E(p['extra'])+'</p>'
        if c.get('kind')=='Landing page' and p.get('form'):
            h+='<div class="fields"><b>Formulário ilustrativo</b>'+''.join('<span>'+E(x.strip())+'</span>' for x in p['form'].split(',') if x.strip())+'</div>'
        return h+'<p><strong class="example">'+E(p['cta'])+' →</strong></p><p>Destino previsto · '+E(p['url'])+'</p></article>'+SitesPrivacy.footer(c,live)

    def view_previa(self,db):
        if not self.pg:return self.hero('Prepare a primeira página','A prévia usa o conteúdo que você salvar no projeto.','paginas','Descrever página')
        h=self.tabs('previa')+'<section class="card"><div class="between"><h2>Versão '+str(self.rev)+' · '+E(self.state)+'</h2><button class="quiet" type="button" aria-pressed="false" id="mobile-view">Ver no celular</button></div>'
        h+='<p>Prévia do conteúdo. O desenho final é produzido pela Imagine. Botões e formulários são ilustrativos.</p><div id="site-sample">'+self.sample(self.pg)+'</div></section>'
        if not SitesPrivacy.valid(self.c):
            return h+self.a('briefing','Completar privacidade no briefing →')
        if self.c['privacy']['priv_mode']=='leitura':
            doc=SitesPrivacy.document(self.scope,self.pid,self.c,self.pg)
            h+=self.download('Testar preferências de leitura em HTML','demonstracao-leitura.html','text/html',doc.encode())
        if self.archived:return h+self.a('projetos','Voltar ao arquivo',archive=1)
        if self.state=='Rascunho' and all(s[-1] for s in self.stages()[:4]):
            h+='<section class="card"><h2>Enviar para revisão</h2>'+self.form('review','Iniciar revisão no painel',self.tick('preview','Conferi o texto, as páginas e o destino de cada botão desta versão.'))+'</section>'
        else:h+=self.forward()
        return h

    def forward(self):
        k,title,note,_=self.next_step()
        return '<section class="card"><small>Próxima etapa</small><p>'+E(note)+'</p>'+self.a(k,title+' →','btn')+'</section>'

    def view_revisao(self,db):
        h='<section class="card"><small>Versão '+str(self.rev)+'</small><h2>'+E(self.state)+'</h2>'
        h+='<p>A conferência vale para o conteúdo de todas as páginas desta versão. O aceite oficial é registrado no Portal.</p>'
        for i,p in enumerate(self.pages):h+='<p>'+self.a('previa','Conferir '+p['title']+' →',page=i)+'</p>'
        if self.data.get('reason'):
            h+='<div class="notice"><b>Último ajuste pedido · v'+str(self.data['reason_rev'])+'</b><p>'+E(self.data['reason'])+'</p></div>'
        if self.state=='Em revisão':
            h+=self.form('ok','Aprovar prévia no Dev',self.tick('confirm',f'Conferi a versão {self.rev} e aprovo a prévia. Isso não publica o site.'))
            h+='<hr><h3>Precisa mudar algo?</h3>'+self.form('fix','Registrar pedido de ajuste',self.field('reason','O que deve mudar e em qual página?','',500,area=True))
        if self.state=='Ajustes':
            h+='<p>Salve a alteração para gerar um novo rascunho.</p><p>'+self.a('paginas','Revisar conteúdo →')+'</p>'
        if self.approved:h+='<p>'+self.a('arquivos','Baixar versão conferida →')+'</p>'
        return h+'</section>'+('' if self.state in ('Em revisão','Ajustes') else self.forward())

    def flatten(self,c):
        result={name:c.get(key,'') for key,name in [('name','Projeto'),('kind','Formato'),('brief','Público'),('offer','Oferta'),('region','Região'),('goal','Objetivo'),
               ('domain','Domínio'),('brand','Marca'),('color','Cor'),('tone','Tom de voz'),('directions','Direção visual')]}
        privacy=c.get('privacy') or {}
        for k,(label,_) in SitesPrivacy.labels.items():result[label]=privacy.get(k,'')
        result['Recursos de privacidade']=SitesPrivacy.modes.get(privacy.get('priv_mode'),'Pendente')
        for i,m in enumerate(c.get('materials',[]),1):
            result['Material '+str(i)]=' · '.join(m.get(k,'') for k in ('name','url','note'))
        for i,p in enumerate(c.get('pages',[]),1):
            for key,label in [('title','Menu'),('slug','Caminho'),('headline','Chamada'),('copy','Texto'),('benefits','Benefícios'),('extra','Complemento'),
                              ('cta','Botão'),('url','Destino'),('term','Busca'),('meta','Título'),('description','Descrição'),('form','Formulário')]:
                result[f'Página {i} · {label}']=p.get(key,'')
        return result

    def view_versoes(self,db):
        h=''
        if self.q.get('rev'):
            num=self.q['rev']
            past,now=self.flatten(self.past(db,num)),self.flatten(self.c)
            h='<section class="card"><h2>Registro '+E(num)+' e conteúdo atual</h2>'
            changed=0
            for key in dict.fromkeys([*past,*now]):
                if past.get(key)==now.get(key):continue
                h+='<h3>'+E(key)+'</h3><div class="pair diff"><div><small>Anterior</small><p>'+E(past.get(key) or '—')+'</p></div><div><small>Atual</small><p>'+E(now.get(key) or '—')+'</p></div></div>'
                changed+=1
            if not changed:h+='<p>O conteúdo é o mesmo da versão atual.</p>'
            elif not self.archived:h+=self.form('restore','Restaurar em novo rascunho',self.hidden('rev',num)+self.tick('confirm','Quero restaurar esse conteúdo. Será necessária uma nova revisão.'))
            h+='</section>'
        skip=self.index(self.q.get('offset','0'),1000000)
        h+='<section class="card"><h2>Atividades do projeto</h2><p>Cada registro preserva o conteúdo daquela etapa, inclusive os pedidos de ajustes.</p>'
        rows=list(self.history(db,21,skip))
        for v,at,event in rows[:20]:
            h+='<div class="project"><div><small>'+E(at)+' · Registro '+str(v)+'</small><h3>'+E(event)+'</h3></div>'+self.a('versoes','Comparar →',rev=v,offset=skip)+'</div>'
        if skip:h+=self.a('versoes','← Mais recentes ',offset=max(0,skip-20))
        if len(rows)>20:h+=self.a('versoes',' Mais antigos →',offset=skip+20)
        return h+'</section>'

    def view_entrega(self,db):
        h='<section class="card"><small>Endereço pretendido</small><h2>'+E(self.c.get('domain') or 'Domínio a definir')+'</h2><p>'+self.a('briefing','Revisar endereço no briefing →')+'</p>'
        h+='<p>A confirmação do domínio, o DNS e o certificado HTTPS ficam com a equipe técnica. Nenhuma publicação acontece aqui.</p></section>'
        if not SitesPrivacy.current(self.scope,self.pid,self.data):
            h+='<p>Privacidade pendente para esta versão. Confira os dados no briefing e encaminhe a prévia para revisão.</p>'
        elif self.ready:h+='<div class="notice">Conferência concluída para a versão '+str(self.rev)+'. Entrega oficial e publicação ainda não confirmadas.</div>'
        elif self.approved and self.c.get('domain'):
            f=self.tick('domain_ok','Conferi o endereço pretendido.')+self.tick('content_ok','Conferi os textos, os contatos e os botões.')+self.tick('privacy_ok','Revisei a autorização dos materiais e os campos previstos no formulário.')
            h+='<section class="card"><h2>Antes da entrega</h2>'+self.form('check','Concluir conferência',f)+'</section>'
        elif not self.approved:h+=self.forward()
        return h+'<section class="card"><h2>O que acontece depois?</h2><ol><li>O Portal reúne o aceite do cliente e as condições da contratação.</li><li>A Imagine prepara a publicação e verifica o acesso seguro.</li><li>A confirmação técnica e a entrega oficial ficam no Portal.</li></ol>'+self.portal+'</section>'

    def view_manutencao(self,db):
        h='<section class="card"><h2>Organize uma solicitação</h2><p>O pedido fica registrado neste projeto Dev. Para atendimento oficial e condições de manutenção, use o Portal. '+self.portal+'</p>'
        f=self.field('topic','Assunto','',85,'Ex. Atualizar o horário de atendimento')+self.field('detail','Página, mudança esperada e prioridade','',700,area=True)
        h+=self.form('ticket','Registrar pedido no Dev',f)+'</section><section class="card"><h2>Pedidos · '+str(self.opened)+' em aberto</h2>'
        for i in reversed(range(len(self.tickets))):
            x=self.tickets[i]
            closed=x.get('closed')
            h+='<div class="project"><div><small>'+E(date82(x['date']))+' · v'+str(x['rev'])+(' · Encerrado' if closed else ' · Aberto')+'</small><h3>'+E(x['topic'])+'</h3><p>'+E(x['detail'])+'</p></div>'
            h+=self.form('reabrir' if closed else 'fechar','Reabrir' if closed else 'Encerrar',self.hidden('pos',i))+'</div>'
        return h+('' if self.tickets else '<p>Seus pedidos aparecerão aqui.</p>')+'</section>'

    def view_conexoes(self,db):
        h='<p>Abra os produtos com a Imagine Conta. A disponibilidade depende dos seus acessos. Os atalhos não ativam integrações nem enviam dados.</p><div class="pair">'
        for key,title,desc in [('portal','Imagine Portal','Contratação, aceite, atendimento e financeiro.'),('seo','Imagine SEO','Planejamento de buscas e acompanhamento das páginas.'),('crm','Imagine CRM','Organização de contatos e oportunidades.'),('performance','Imagine Performance','Campanhas e acompanhamento de resultados.')]:
            h+='<section class="card"><small>Imagine Conta</small><h2>'+title+'</h2><p>'+desc+'</p><a href="'+E(ORIGIN[key]+'/via-conta/painel')+'">Abrir '+title+' →</a></section>'
        return h+'</div><section class="card"><h2>Conexões técnicas</h2><p>O envio de formulários ao CRM, as tags de medição, o WhatsApp e a publicação pelo Sites Engine dependem de configuração e homologação. Nenhuma chave é necessária nesta tela.</p></section>'

    def view_arquivos(self,db):
        sections=[('Projeto e revisão',self.name+' · v'+str(self.rev)+' · '+self.state+' · '+self.at)]
        sections.extend((k,v) for k,v in self.flatten(self.c).items() if v)
        h='<section class="card"><h2>Briefing e conteúdo</h2><p>Guarde a versão atual e seus materiais. Os arquivos não incluem acesso à Conta ou ao sistema de publicação.</p><div class="row">'
        h+=self.download('Baixar briefing em PDF','Imagine-Sites-v'+str(self.rev)+'.pdf','application/pdf',pdf82('Imagine Sites / Briefing',date82(self.today),sections))
        content=dict(projeto=self.c,versao=self.rev,estado=self.state,pedidos=self.tickets,conferido=self.ready)
        h+=self.download('Baixar dados em JSON','Imagine-Sites.json','application/json',json.dumps(content,ensure_ascii=False,indent=2).encode())
        h+='</div></section><section class="card"><h2>Conteúdo aprovado</h2>'
        if self.approved and self.pages and SitesPrivacy.current(self.scope,self.pid,self.data):
            h+='<p>O HTML de leitura contém os textos aprovados. Formulários e botões permanecem inativos.</p><div class="row">'
            for i,p in enumerate(self.pages,1):
                text='<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+E(p['title'])+'</title><main>'+self.sample(p,True)+'</main></html>'
                h+=self.download('Baixar página '+str(i)+' em HTML','pagina-'+str(i)+'.html','text/html',text.encode())
            return h+'</div></section>'
        return h+'<p>O arquivo de leitura em HTML fica disponível depois da aprovação da prévia.</p>'+self.a('revisao','Conferir revisão →')+'</section>'

