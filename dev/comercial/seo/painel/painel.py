"""Visões servidas no painel autenticado, com o mesmo formulário e sessão da Conta."""
class SeoClienteDev(SeoTrilhaDev):
    icons={
      'diagnostico':'M16 16l5 5 M18 10a8 8 0 1 1-16 0 8 8 0 0 1 16 0Z',
      'inicio':'M3 3h7v7H3z M14 3h7v7h-7z M3 14h7v7H3z M14 14h7v7h-7z',
      'projeto':'M3 7h18v13H3z M8 7V4h8v3 M3 12h18 M12 11v3',
      'plano':'M2 6h20v13H2z M2 10h20 M6 15h4',
      'paginas':'M5 3h9l5 5v13H5z M14 3v6h5 M9 13h6 M9 17h4',
      'conteudos':'M4 16L16 4q2-2 4 0t0 4L8 20l-5 1z M14 6l4 4 M13 21h8',
      'temas':'M13 4a8.5 8.5 0 1 0 7 7 M12 8a4 4 0 1 0 4 4 M12 12l8-8 M17 7V3l2 2h3l-3 3z',
      'aprovacoes':'M20 12v8H4V4h10 M9 10l3 3 9-10',
      'desempenho':'M3 3v17h18 M7 15l5-6 3 3 6-8 M16 4h5v5',
      'geo':'M10 4q1 8 8 8-7 0-8 9-1-9-8-9 7 0 8-8Z M19 2v6 M16 5h6 M19 17v4 M17 19h4',
      'relatorios':'M4 20V10h3v10z M11 20V4h3v16z M18 20V8h3v12z',
      'conexoes':'M9 7l-5 5a5 5 0 0 0 7 7l3-3 M10 8l3-3a5 5 0 0 1 7 7l-5 5 M8 16l8-8',
      'exportar':'M12 2v13 M7 10l5 5 5-5 M4 16v5h16v-5',
      'seta':'M4 12h16 M14 6l6 6-6 6','ok':'M4 12l5 5 11-11','menu':'M3 6h18M3 12h18M3 18h18'}
    tips={
      'diagnostico':'Salve uma cópia HTML da página. Confira os alertas antes de criar uma tarefa para a equipe.',
      'inicio':'Siga a etapa destacada na trilha. Você pode voltar a qualquer uma delas pelo menu.',
      'projeto':'Use a URL principal do seu negócio. Cada domínio tem sua própria trilha. Não cole chaves, senhas ou dados de clientes.',
      'plano':'Escolha a auditoria para um diagnóstico pontual ou a gestão para acompanhar melhorias todo mês. Nada é contratado aqui.',
      'paginas':'Escolha uma busca por página. Revise título, descrição, H1 e texto. Abra a página salva para ver os oito critérios e incluir resultados.',
      'conteudos':'Comece pela pergunta do cliente. Fundamente a resposta com evidências, revise o texto e solicite aprovação da versão.',
      'temas':'Agrupe perguntas com a mesma intenção em um tema. Compare a cobertura dos assuntos com a de outras empresas.',
      'aprovacoes':'Confira a versão, as fontes e o pedido de alteração. Uma aprovação editorial não autoriza publicar ou cobrar.',
      'desempenho':'Impressões contam exibições. CTR é a parcela das impressões que gerou cliques. Uma posição média menor costuma ser melhor.',
      'geo':'GEO avalia como a marca aparece em respostas geradas por IA. AEO cuida de respostas diretas. Registre a pergunta e a evidência, sem presumir citações.',
      'relatorios':'Escolha o mês para separar as entregas dos resultados observados. Cliques e posições não são garantia de vendas.',
      'conexoes':'Você pode começar sem o Google. Use dados do Search Console para consultas e do Analytics para comportamento no site.',
      'exportar':'Guarde uma cópia do trabalho em JSON ou baixe as métricas para uma planilha. Compartilhe esses arquivos só com sua equipe.'}
    def icon(self,name):
        return '<svg aria-hidden="true" width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="'+self.icons[name]+'"/></svg>'

    def a(self,tab,label,style='',**args):
        return f'<a class="{style}" href="{E(self.link(tab,**args))}">{E(label)}</a>'

    def field(self,key,title,value='',n=135,hint='',area=False,required=True,kind='text'):
        attrs=f' name="{key}" maxlength="{n}" placeholder="{E(hint)}"'+(' required' if required else '')
        if kind=='date':attrs+=' max="'+self.today+'" min="2000-01-01"'
        control=f'<textarea{attrs}>{E(value)}</textarea>' if area else f'<input type="{kind}" value="{E(value)}"{attrs}>'
        return f'<label>{title}{control}</label>'

    def select(self,key,label,options,value=''):
        return '<label>'+label+'<select name="'+key+'">'+''.join(
            '<option value="'+E(k)+'"'+(' selected' if k==value else '')+'>'+E(txt)+'</option>' for k,txt in options.items())+'</select></label>'

    def tick(self,key,label,mandatory=True):
        return '<label class="tick"><input type="checkbox" name="'+key+'" value="sim"'+(' required' if mandatory else '')+'>'+label+'</label>'

    def form(self,op,label,fields='',key=None,v=None,native=False):
        args={'op':op,'p':self.pid,'v':self.version if v is None else v,'proof':self.proof,'t':self.tab,
              ('i' if native else 'id'):self.pid if key is None else key}
        hidden=''.join(f'<input type="hidden" name="{k}" value="{E(val)}">' for k,val in args.items())
        return f'<form method="post" action="painel">{hidden}{fields}<button>{label}</button></form>'

    def screen(self,body):
        raw,nonce,cc=box24('seo','<!--seo-client-slot-->')
        head,tail=raw.split('<!--seo-client-slot-->')
        page=head.split('<main>')[0]
        require('<header>' in page and '<script' in tail and '<nav' in page)
        # Mantém o formulário de saída e os links de acesso nativos.
        page=page.replace('</style>',SEO3_STYLE+'</style>',1)
        page=page.replace('<header>','<a class="skip" href="#conteudo">Pular para o conteúdo</a><header>',1)
        menu=''
        for k,label in self.names.items():
            if k in ('inicio','diagnostico','desempenho','conexoes'):
                menu+='<small>'+{'inicio':'Planejamento','diagnostico':'Produção','desempenho':'Resultados','conexoes':'Configurações'}[k]+'</small>'
            count=f'<em>{len(self.pending)}</em>' if k=='aprovacoes' and self.pending else ''
            active=' aria-current="page"' if self.tab==k else ''
            menu+=f'<a href="{E(self.link(k))}"{active}>{self.icon(k)}{label}{count}</a>'
        switch='<details class="switch"><summary>'+E(self.domain or 'Selecionar projeto')+'</summary>'
        switch+=''.join('<a href="?t=inicio&amp;p='+k+'">'+E(d['domain'])+'</a>' for k,(_,_,d) in self.projects.items())
        switch+=self.a('projeto','+ Novo domínio',new=1)+'</details>'
        tip=self.tips[self.tab]
        if self.tab=='paginas' and 'seo' in globals().get('GUIDES89',{}):
            tip=GUIDES89['seo'][0]+'. '+tip
        aside='<aside><button type="button" id="seo-menu" aria-controls="seo-nav" aria-expanded="false">'+self.icon('menu')+' Menu do projeto</button><nav id="seo-nav" aria-label="Imagine SEO">'+menu+'</nav></aside>'
        finance='<a href="'+E(ORIGIN['portal']+'/via-conta/painel')+'">'+self.icon('plano')+'Central Financeira</a>'
        page=page.replace('</nav>',finance+'</nav>',1)
        h='<div class="wrap" data-seo-client="3">'+aside+'<main id="conteudo" tabindex="-1">'
        h+='<div class="top"><div><small>Imagine SEO &nbsp; / &nbsp; Área do cliente · Dev</small><h1>'+self.names[self.tab]+'</h1></div>'+switch+'</div>'
        guide='<details class="help"><summary>'+self.robot+'Ajuda do Faísca</summary><p>'+E(tip)+'</p>'+self.a('inicio','Ver minha trilha →')+'</details>'
        footer=tail.split('</main>',1)[0]
        script=tail.split('</main>',1)[1].replace('</script>','\n;'+SEO3_UI+'\n</script>',1)
        return page+h+body+guide+footer+'</main></div>'+script,nonce,cc

    def render(self,db):
        widget=globals().get('WIDGET89','') or PAGE80
        found=re.search(r'src="(data:image/webp;base64,[\w+/=]+)" id="face84"',widget)
        self.robot='<img alt="" src="'+found[1]+'">' if found else self.icon('geo')
        return getattr(self,'view_'+self.tab)(db)

    def view_inicio(self,db):
        steps=[
        ('projeto','Configurar domínio','Defina o site que quer acompanhar.',bool(self.pid)),
        ('plano','Planejar o serviço','Confira os limites e valores do catálogo.',bool(self.offer)),
        ('temas','Escolher temas','Mapeie as perguntas do seu público.',bool(self.listing('tema'))),
        ('paginas','Revisar páginas','Confira oito critérios de conteúdo.',bool(self.pages)),
        ('conexoes','Definir fontes','Você pode continuar sem o Google.',bool(self.cfg.get('manual'))),
        ('desempenho','Medir resultados','Registre a primeira leitura deste mês.',bool(self.manual))]
        done=sum(int(x[3]) for x in steps)
        current=next((x for x in steps if not x[3]),('relatorios','Revisar meu relatório','Confira os resultados do período.',False))
        intro={'projeto':('Vamos começar pelo seu site?','Informe o domínio. Vou te orientar na escolha dos temas, na revisão das páginas e na leitura dos resultados.','Configurar meu projeto'),
               'plano':('Qual é o seu objetivo?','Compare o diagnóstico pontual com o acompanhamento mensal. Você pode simular o investimento sem contratar.','Comparar modalidades')}
        title,detail,btn=intro.get(current[0],(current[1],current[2],current[1]))
        if self.pending:
            title='Sua revisão está pendente'
            detail='Confira os itens que precisam de uma decisão, de um ajuste ou de informações adicionais.'
            btn='Revisar pendências'
        tab='aprovacoes' if self.pending else current[0]
        hero='<section class="hero"><div><small>'+self.icon('geo')+' Faísca &nbsp; · &nbsp; Próximo passo</small><h2>'+title+'</h2><p>'+detail+'</p>'+self.a(tab,btn+' →','btn')+'</div><div class="art" aria-hidden="true">'+self.robot+'</div></section>'
        def metric(k,label,val,hint):
            return f'<a href="{E(self.link(k))}"><span>{self.icon(k)}{label}</span><strong>{val}</strong><p>{hint}</p></a>'
        counts=metric('paginas','Páginas',len({r[2]['c']['url'] for r in self.pages.values()}),'URLs em análise')
        counts+=metric('temas','Temas',len(self.listing('tema')),'Buscas planejadas')
        counts+=metric('aprovacoes','Pendências',len(self.pending),'Para revisar')
        counts+=metric('desempenho','Cliques',sum(r['hits'] for dt,i,r in self.manual) if self.manual else '—','Neste mês' if self.manual else 'Sem dados no mês')
        trail='<section class="card trail"><div class="between"><h2>Trilha do projeto</h2><b>'+str(done)+' de '+str(len(steps))+'</b></div><progress value="'+str(done)+'" max="6" aria-label="Etapas concluídas"></progress>'
        for n,(k,title,note,ok) in enumerate(steps,1):
            style='done' if ok else 'next' if k==current[0] else ''
            trail+=f'<a class="step {style}" href="{E(self.link(k))}"><span>'+(self.icon('ok')+'<span class="sr">Concluída</span>' if ok else str(n))+'</span><div><b>'+title+'</b><p>'+note+'</p></div>'+self.icon('seta')+'</a>'
        overview='<section class="card"><h2>Meu serviço</h2><p>'+E(self.domain or 'Domínio ainda não configurado')+'</p>'
        if self.offer:
            q=seoEstimateDev(self.selection())
            overview+='<h3>'+E(q['name'])+'</h3><p>'+E(q['limits'])+'</p><small>Simulação · sem ativação</small>'
        else:overview+='<p>Compare os planos mensais e a auditoria avulsa. Salve uma referência para organizar o trabalho.</p>'
        overview+='<p>'+self.a('plano','Ver meu plano →')+'</p><hr><h3>Últimas atividades</h3>'
        recent=sorted([(r[2].get('updated',''),i,r[2]) for i,r in self.items.items()],reverse=True)
        for dt,i,d in recent[:3]:
            overview+='<p>'+self.a(self.types[d['kind']],d['name'],item=i)+'<br>'+E(date82(dt))+'</p>'
        if not recent and self.pages:
            for i,(v,ts,p) in list(self.pages.items())[:3]:
                overview+='<p>'+self.a('paginas',p['c']['name'],i=i)+'<br>'+E(ts)+'</p>'
        if not recent and not self.pages:overview+='<p>As versões das páginas e as revisões da sua equipe aparecerão aqui.</p>'
        return hero+'<div class="metrics">'+counts+'</div><div class="duo">'+trail+'</section>'+overview+'</section></div>'

    def view_projeto(self,db):
        new=not self.pid or self.q.get('new')
        info='<p>Um domínio por projeto. Você pode começar apenas com a URL, sem vincular o Google. Use dados de teste no Dev.</p>'
        fields=''
        if new:
            fields=self.field('url','URL principal',n=450,hint='https://exemplo.com.br')
            fields+=self.select('site','Quem desenvolveu o site?',{'externo':'Outra empresa ou equipe própria','imagine':'Imagine Sites'})
            fields+=self.tick('one','Meu site tem apenas uma página',False)
        else:
            fields='<h3>'+E(self.cfg['url'])+'</h3><p>'+('Imagine Sites · vínculo não verificado' if self.cfg['site']=='imagine' else 'Site externo · somente recomendações')+(' · One Page' if self.cfg.get('one') else '')+'</p>'
        c={} if new else self.cfg
        fields+=self.field('goal','Objetivo principal (opcional)',c.get('goal',''),210,'Ex. receber orçamentos em Fortaleza',required=False)
        fields+=self.field('region','Público e região (opcional)',c.get('region',''),100,required=False)
        return '<section class="card"><h2>'+('Comece pelo domínio' if new else 'Escopo do projeto')+'</h2>'+info+self.form('novo' if new else 'objetivo','Salvar e comparar planos' if new else 'Salvar objetivo',fields)+'</section><p class="notice">O tipo declarado não comprova propriedade. A integração nativa depende de permissões e aprovação. Em sites de terceiros, sua equipe implementa as recomendações. A auditoria nunca altera páginas.</p>'

    def setup(self):
        return '<div class="notice">Para salvar dados nesta trilha, '+self.a('projeto','configure o domínio →')+'</div>'

    def view_plano(self,db):
        h='<p>Escolha uma referência para organizar o projeto. O Portal cuida do contrato, do pagamento, das alterações e do cancelamento.</p>'
        if not self.pid:h+=self.setup()
        if self.offer:
            data=self.selection()
            q=seoEstimateDev(data)
            url=ORIGIN['portal']+'/contratar/#seo-v1='+seo3quote(json.dumps(data,separators=(',',':')),safe='')
            h+='<section class="card quote"><small>Simulação salva · sem contrato ou ativação</small><h2>'+E(q['name'])+'</h2><p>'+E(q['limits'])+'</p>'
            h+=''.join('<p>'+E(x['name'])+' × '+str(x['units'])+' · '+value82(x['price'])+(' por mês' if x['monthly'] else ' uma vez')+'</p>' for x in q['items'])
            h+='<h3>Mensal '+value82(q['fee'])+' &nbsp; · &nbsp; Avulso '+value82(q['single'])+'</h3><p>'+E(q['rule'])+'</p>'
            h+=''.join('<p>'+E(x)+'</p>' for x in q['custom'])
            h+='<div class="row"><a class="btn" href="'+E(url)+'">Revisar no Portal →</a>'+self.a('temas','Escolher temas →')+'</div></section>'
        h+='<div class="pair">'
        cat=SEO_PUBLIC_2612
        for key,p in [*cat['planos'].items(),('auditoria',cat['auditoria_avulsa'])]:
            audit=key=='auditoria'
            sel=dict(site=self.cfg.get('site','externo'),mode='auditoria' if audit else 'mensal',plan='essencial' if audit else key,extras={})
            q=seoEstimateDev(sel)
            h+='<section class="card"><h2>'+E(q['name'])+'</h2><h3>'+value82(q['total'])+(' uma vez' if audit else '/mês')+'</h3><p>'+E(q['limits'])+'</p>'
            h+=('<p>PDF em até 10 dias úteis após o início. Sem implementação, recorrência ou crédito.</p>' if audit else '<p>Revisão técnica e temas com frequência '+E(p['tecnica'].lower())+'. Visibilidade em IA · '+E(p['ia'].lower())+'. SEO local · '+E(p['local'].lower())+'. Auditoria inicial e relatório mensal.</p>')
            if self.pid:
                fields='<input type="hidden" name="offer" value="'+key+'"><details><summary>Simular adicionais</summary>'
                for name,x in cat['adicionais'].items():
                    if 'tipo' not in x and audit!=(name=='auditoria_urls_trinta'):continue
                    val=self.cfg.get('extras',{}).get(name,0) if key==self.offer else 0
                    label=E(x['nome'])+' · '+(value82(x['preco_centavos'])+('/mês' if x['recorrencia']=='mensal' else ' por unidade') if 'preco_centavos' in x else 'sob consulta')
                    if name in ('auditoria_urls_trinta','conteudo_um'):
                        fields+=f'<label>{label}<input type="number" name="{name}" value="{val}" min="0" max="999"></label>'
                    else:fields+=f'<label class="tick"><input type="checkbox" name="{name}" value="1"'+(' checked' if val else '')+'>'+label+'</label>'
                fields+='</details>'
                h+=self.form('plano','Salvar simulação',fields)
            h+='</section>'
        return h+'</div><p>Sem taxa obrigatória de implantação, desconto permanente ou extras automáticos. Outro domínio requer plano e contrato próprios. A mudança de plano é prevista para o próximo ciclo. Antecipar um upgrade proporcional depende de aceite expresso no Portal.</p>'

    def view_paginas(self,db):
        if self.pageid or self.q.get('edit'):
            def post(i,v,op,label,h):
                if op=='ok':h+=self.tick('confirm','Conferi o conteúdo e aprovo somente esta versão editorial.')
                return self.form(op,label,h,i,v,True)
            if self.pageid in self.incomplete:
                v,_,d=self.incomplete[self.pageid]
                h='<p class="notice">O registro anterior não contém todos os campos. Preencha os dados da página para salvar uma nova versão. O histórico será preservado.</p>'
                if d.get('arch') or d.get('series'):
                    return '<p>Este registro incompleto precisa de revisão da equipe para preservar o arquivo e as medições.</p>'
                return h+editor24('seo',{},lambda op,label,fields:post(self.pageid,v,op,'Salvar nova versão',fields))
            if self.pageid and self.q.get('rev'):
                self.page_version(db,self.pageid,self.q['rev'])
            h=workspace24(db,self.scope,{k:v for k,v in self.q.items() if k in ('i','edit','rev')},post)
            h=h.replace('href="painel"','href="'+E(self.link('paginas'))+'"').replace('href="?i=','href="'+E(self.link('paginas'))+'&amp;i=')
            if not self.pageid and self.pid:
                h=h.replace('value="" maxlength="900"','value="'+E(self.cfg['url'])+'" maxlength="900"',1)
            return '<div class="native">'+h.replace('<h1>','<h2>').replace('</h1>','</h2>')+'</div>'
        if self.item:return self.job(db)
        archive=self.q.get('archive')=='1'
        rows={i:r for i,r in self.rows.items() if bool(r[2].get('arch'))==archive} if archive or self.q.get('all') else self.pages
        h='<div class="row">'+self.a('paginas','+ Analisar página','btn',edit=1)+self.a('paginas','Do projeto')+self.a('paginas','Todas as páginas',all=1)+self.a('paginas','Arquivo',archive=1)+'</div>'
        for i,(_,stamp,_) in self.incomplete.items():
            h+='<p class="notice">'+self.a('paginas','Revisar cadastro incompleto de '+stamp+' →',i=i)+'</p>'
        h+='<p class="notice">Revise o texto de cada URL, acompanhe versões e registre as métricas da busca. A análise usa o conteúdo que você informar.</p>'
        if rows:
            h+='<input type="search" aria-label="Filtrar páginas" id="filter" placeholder="Buscar por página ou termo"><div class="grid">'
            for i,(v,ts,r) in rows.items():
                c=r['c']
                h+=f'<a class="card" href="{E(self.link("paginas",i=i))}"><small>{E(r["state"])} · v{r["rev"]}</small><h3>{E(c["name"])}</h3><p>{E(c["url"])}</p><b>{E(c["key"])}</b><p>{E(ts)}</p></a>'
            h+='</div>'
        else:h+='<p>'+('Nenhuma página arquivada.' if archive else 'Nenhuma página cadastrada nesta seleção. Comece pela URL de maior interesse comercial.')+'</p>'
        return h+self.board('tarefa')

    def view_conteudos(self,db):
        if self.item:return self.job(db)
        return '<p>Organize pautas, prepare o rascunho e registre a revisão das fontes. O recebimento fica separado da publicação.</p>'+self.board('conteudo')

    def board(self,kind):
        title='tarefa' if kind=='tarefa' else 'pauta'
        h='<h2>'+('Quadro de tarefas' if kind=='tarefa' else 'Fluxo editorial')+'</h2>'
        if not self.pid:return h+self.setup()
        h+='<details><summary>+ Nova '+title+'</summary>'+self.editor(kind)+'</details>'
        cols={'Preparação':['Rascunho','Ajustes'],'Revisão':['Em revisão','Bloqueado'],'Decisão':['Aguardando aprovação'],'Finalização':['Aprovado','Recebido']}
        h+='<div class="board">'
        for label,states in cols.items():
            found=[(i,r[2]) for i,r in self.listing(kind).items() if r[2]['state'] in states]
            h+='<section><h3>'+label+' · '+str(len(found))+'</h3>'
            for i,r in found:
                h+='<a href="'+E(self.link(self.types[kind],item=i))+'"><small>'+E(r['priority'])+' · v'+str(r['revision'])+'</small><b>'+E(r['name'])+'</b><p>'+E(r['state'])+'</p></a>'
            if not found:h+='<p>'+{'Preparação':'Crie um rascunho.','Revisão':'Confira as fontes.','Decisão':'Aprove ou peça ajustes.','Finalização':'Confirme o recebimento.'}[label]+'</p>'
            h+='</section>'
        return h+'</div>'

    def editor(self,kind,key='',rev=0,d=None):
        d=d or {}
        names={'tarefa':'O que precisa melhorar?','conteudo':'Título da pauta','tema':'Tema de busca','concorrente':'Domínio concorrente','observacao':'Pergunta pesquisada'}
        isjob=kind in ('tarefa','conteudo')
        h='<input type="hidden" name="kind" value="'+kind+'">'+self.field('name',names[kind],d.get('name',''))
        if isjob:
            options={'':'Domínio principal',**{i:r[2]['c']['name'] for i,r in self.pages.items()}}
            h+='<div class="pair">'+self.select('page','Página relacionada',options,d.get('page',''))
            h+=self.select('priority','Prioridade',{k:k for k in ('Normal','Alta','Baixa')},d.get('priority'))+'</div>'
        if kind=='tema':h+=self.select('intent','Intenção de busca',{k:k for k in ('Conhecer','Comparar','Comprar','Busca local')},d.get('intent'))
        if kind=='observacao':
            h+=self.field('day','Data da consulta',d.get('day',self.today),10,kind='date')+self.field('engine','Fonte da resposta',d.get('engine',''),80)
            h+=self.select('mention','Presença da marca',{k:k for k in ('Sem citação','Citado')},d.get('mention'))
        prompt={'tarefa':'Diagnóstico e recomendação','conteudo':'Texto para revisão','observacao':'Evidência observada'}.get(kind,'Observações (opcional)')
        h+=self.field('note',prompt,d.get('note',''),5500 if isjob else 650,area=True,required=isjob or kind=='observacao')
        return self.form('salvar','Salvar rascunho' if isjob else 'Salvar registro',h,key,rev)

    def job(self,db):
        i=self.item
        rev,ts,d=self.jobs[i] if i in self.jobs else (0,'',{})
        require(rev and self.types[d['kind']]==self.tab)
        state=d['state']
        def send(op,title,fields=''):return self.form(op,title,fields,i,rev)
        h=self.a(self.tab,'← Voltar ao quadro')+'<section class="card"><small>'+E(state)+' · Versão '+str(d['revision'])+'</small><h2>'+E(d['name'])+'</h2>'
        h+='<p>'+E(d['url'])+'<br>Cliente · '+d['cycle']+' · '+E(ts)+' · Prioridade '+E(d['priority'])+'</p><pre>'+E(d['note'])+'</pre>'
        if d.get('reason'):h+='<p class="notice">'+E(d['reason'])+'</p>'
        if d.get('check'):h+='<p>Conferência de '+date82(d['reviewed'])+' · '+E(d['check'])+'</p>'
        h+='<hr>'
        if state in ('Rascunho','Ajustes'):
            h+='<details><summary>Editar e gerar nova versão</summary>'+self.editor(d['kind'],i,rev,d)+'</details>'
            h+=send('enviar','Enviar para revisão')
        if state=='Em revisão':
            h+='<h3>Conferência editorial</h3>'+send('conferir','Registrar revisão e pedir aprovação',
                self.field('check','Fontes e evidências da revisão',n=380)+self.tick('facts','Conferi os fatos e as fontes.')+self.tick('quality','O texto é adequado, original e não promete posições nos buscadores.'))
        if state=='Aguardando aprovação':
            h+=send('aprovar','Aprovar esta versão',self.tick('confirm','Aprovo a versão '+str(d['revision'])+' para entrega, sem publicação automática.'))
        if state in ('Em revisão','Aguardando aprovação'):
            h+='<details><summary>Solicitar ajustes</summary>'+send('ajustar','Devolver para ajuste',self.field('reason','O que deve mudar?',n=500,area=True))+'</details>'
        if state in ('Em revisão','Aguardando aprovação','Rascunho','Ajustes'):
            h+='<details><summary>Registrar impedimento</summary>'+send('bloquear','Aguardar informação',self.field('reason','O que falta?',n=500))+'</details>'
        if state=='Bloqueado':
            h+='<p>As outras atividades podem continuar. Esta pendência não altera o ciclo financeiro nem apaga entregas.</p>'+send('retomar','Retomar a etapa anterior')
        if state in ('Aprovado','Recebido'):
            h+='<p>'+('Auditoria sem implementação.' if self.audit else 'A implementação é responsabilidade da sua equipe.' if self.cfg['site']=='externo' else 'A aplicação nativa exige vínculo e autorização verificados. Nada publicado.')+'</p>'
            h+=self.download('Baixar material','material.txt','text/plain', (d['name']+'\n'+d['url']+'\n\n'+d['note']).encode())
            if state=='Aprovado':h+=send('receber','Confirmar recebimento do material')
        h+='</section><details><summary>Histórico de versões e decisões</summary>'
        for v,at,ev,data in db.execute('select v,at,action,data from changes where org=? and who=? and app=? and id=? order by v desc',(*self.itemscope,i)):
            prev=json.loads(data)
            h+='<p>'+E(at)+' · v'+str(prev['revision'])+' · '+E(ev)+'</p>'
            if ev in ('Registro criado','Dados revisados'):h+='<details><summary>'+E(prev['name'])+'</summary><pre>'+E(prev['note'])+'</pre></details>'
            if prev.get('reason'):h+='<p>'+E(prev['reason'])+'</p>'
        return h+'</details>'

    def view_aprovacoes(self,db):
        h='<p>Confira o conteúdo e as evidências. A decisão vale para a versão exibida, sem alterar o site ou o contrato.</p>'
        for i,(_,ts,d) in self.pending.items():
            tab=self.types[d['kind']] if i in self.jobs else 'paginas'
            name=d.get('name') if i in self.jobs else d['c']['name']
            url=self.link(tab,**({'item':i} if i in self.jobs else {'i':i}))
            h+='<a class="entry" href="'+E(url)+'"><div><small>'+E(d['state'])+'</small><h3>'+E(name)+'</h3><p>'+E(ts)+' · '+self.names[tab]+'</p></div>'+self.icon('seta')+'</a>'
        if not self.pending:h+='<section class="card"><h2>Nenhuma revisão pendente</h2><p>Abra uma tarefa ou uma página e envie a versão para revisão.</p>'+self.a('paginas','Ver páginas e tarefas →')+'</section>'
        return h

    def records(self,kind,title):
        h='<section class="card"><h2>'+title+' · '+str(len(self.listing(kind)))+'</h2>'
        h+='<details><summary>Adicionar registro</summary>'+self.editor(kind)+'</details>'
        archive=''
        for i,(v,ts,d) in self.items.items():
            if d['kind']!=kind:continue
            meta=d.get('intent',ts)
            if kind=='observacao':meta=date82(d['day'])+' · '+d['engine']+' · '+d['mention']
            line='<details'+(' open' if self.item==i else '')+'><summary>'+E(d['name'])+'</summary><p>'+E(meta)+'</p><pre>'+E(d['note'])+'</pre>'
            if not d.get('arch'):line+='<details><summary>Editar</summary>'+self.editor(kind,i,v,d)+'</details>'
            line+=self.form('guardar','Reativar' if d.get('arch') else 'Arquivar','',i,v)+'</details>'
            if d.get('arch'):archive+=line
            else:h+=line
        if archive:h+='<details><summary>Arquivo</summary>'+archive+'</details>'
        return h+'</section>'

    def view_temas(self,db):
        h='<p>Mapeie uma intenção por tema. Registre os domínios de referência e o que eles explicam bem. Sua lista de planejamento não ativa monitoramento nem adicionais.</p>'
        if not self.pid:return h+self.setup()
        if self.offer:
            limits=seoEstimateDev(self.selection())['limits']
            h+='<p class="notice">Referência da simulação · '+E(limits)+'</p>'
        return h+'<div class="pair">'+self.records('tema','Temas')+self.records('concorrente','Concorrentes')+'</div>'+self.a('paginas','Continuar para páginas →')

    def view_geo(self,db):
        h='<p>Observe se sua marca é citada em respostas de IA e se suas páginas respondem diretamente às dúvidas do público. As amostras variam conforme a fonte e a data.</p>'
        if not self.geo:
            h+='<div class="notice">O acompanhamento em IA está previsto no Growth (mensal) e no Autoridade (quinzenal). '+self.a('plano','Conhecer os planos →')+'</div>'
            if not self.listing('observacao'):return h
            return h+'<p>Os registros anteriores permanecem disponíveis na exportação.</p>'
        obs=self.listing('observacao')
        h+='<h3>Observações manuais · '+E(self.plan['ia'])+'</h3>'
        if obs:h+='<p>Marca citada em '+str(sum(d['mention']=='Citado' for _,_,d in obs.values()))+' de '+str(len(obs))+' amostras. Fonte declarada pelo cliente.</p>'
        else:h+='<p>Sem amostras registradas. Não há coleta automática neste ambiente.</p>'
        return h+self.records('observacao','Consultas')

    def view_conexoes(self,db):
        h='<p>Não é preciso conectar o Google para começar. Nenhuma credencial é solicitada nesta tela.</p>'
        for name,desc,scope in [('Google Search Console','Recomendado para impressões, consultas e posição.','webmasters.readonly'),('Google Analytics 4','Opcional para visitas e eventos do site.','analytics.readonly')]:
            h+='<section class="card"><small>Não conectado</small><h2>'+name+'</h2><p>'+desc+' Dados não disponíveis.</p><details><summary>Como conectar '+name+'?</summary><p>OAuth em homologação. Quando liberado, escolha a propriedade do domínio e autorize apenas leitura ('+scope+'). Você poderá revogar o acesso. Não há sincronização ativa.</p></details></section>'
        if self.pid:
            h+='<p>Fonte escolhida · registros manuais.</p>'+self.a('desempenho','Registrar resultados →') if self.cfg.get('manual') else self.form('manual','Continuar sem Google')
        else:h+=self.setup()
        h+='<hr><h2>Imagine Sites</h2><p>'+('Vínculo pendente de validação. A ferramenta de escrita está desligada.' if self.cfg.get('site')=='imagine' and not self.audit else 'Somente recomendações, sem alterações em sites externos ou em auditorias.')+'</p>'
        return h+'<h3>Google Business Profile</h3><p>Previsto para outra etapa.</p>'


    def period(self):
        return '<form class="row" action="painel" method="get"><input type="hidden" name="t" value="'+self.tab+'"><input type="hidden" name="p" value="'+self.pid+'"><label>Mês de referência<input type="month" name="m" min="2000-01" max="'+self.today[:7]+'" value="'+self.month+'" required></label><button>Ver período</button></form>'

    def readings(self):
        days={}
        for date,key,r in self.manual:
            d=days.setdefault(date,[0,0])
            d[0]+=r['hits']
            d[1]+=r['views']
        hits=sum(d[0] for d in days.values())
        views=sum(d[1] for d in days.values())
        ctr=br24(10000*hits/views)+'%' if views else '—'
        txt=f'{hits} cliques · {views} impressões · CTR {ctr}. Última amostra em '+date82(max(days)) if days else 'Dados não disponíveis para o período.'
        return days,txt

    def view_desempenho(self,db):
        days,txt=self.readings()
        h=self.period()+'<section class="card"><small>Dados registrados manualmente</small><h2>'+E(txt)+'</h2><p>Totais das combinações de página e termo informadas. A coleta automática do Google está desligada.</p>'
        if days:
            scale=max([1]+[x[0] for x in days.values()])
            for dt,(hits,views) in sorted(days.items()):
                h+=f'<div class="chart"><span>{date82(dt)}</span><progress aria-label="Cliques em {dt}" max="{scale}" value="{hits}"></progress><b>{hits}</b></div>'
            h+='<p>Cliques por data registrada</p>'
        h+='</section><h2>Resultados por página</h2>'
        for i,(_,ts,r) in self.pages.items():
            c=r['c']
            dates=sorted((dt,v) for dt,k,v in self.manual if k==i)
            h+='<section class="card"><h3>'+E(c['name'])+' · '+E(c['key'])+'</h3>'
            if dates:
                for dt,v in dates:
                    h+=f'<p>{date82(dt)} · Posição {br24(v["rank"])} · {v["views"]} impressões · {v["hits"]} cliques</p>'
                if len(dates)>1:
                    delta=dates[-1][1]['hits']-dates[-2][1]['hits']
                    h+=f'<b>Variação das duas últimas leituras · {delta:+d} cliques</b>'
            else:h+='<p>Sem leituras no período.</p>'
            h+='<p>'+self.a('paginas','Abrir página e registrar resultados →',i=i)+'</p></section>'
        if not self.pages:h+=self.a('paginas','Analisar a primeira página →','btn',edit=1)
        return h

    def download(self,label,name,mime,data):
        return '<button type="button" class="file" data-name="'+name+'" data-type="'+mime+'" data-file="'+blob82(data)+'">'+label+'</button>'

    def report(self,db):
        _,txt=self.readings()
        archive=[]
        scopes=[(self.itemscope,set(self.items)),(self.scope,set(self.pages))]
        for scope,ids in scopes:
            if not ids:continue
            logs=db.execute('select id,v,at,action,data from changes where org=? and who=? and app=? and substr(at,4,7)=? order by rowid',(*scope,self.month[5:]+'/'+self.month[:4]))
            for i,rev,at,action,body in logs:
                if i not in ids or action.startswith('Resultados de '):continue
                d=json.loads(body)
                label=d.get('name') or d.get('c',{}).get('name','')
                archive.append(at+' · '+label+' · '+action)
        pending=[d.get('name',d.get('c',{}).get('name',''))+' · '+d['state'] for _,_,d in self.pending.values()]
        readings=[date82(dt)+' · '+self.pages[i][2]['c']['url']+' · '+self.pages[i][2]['c']['key']+' · Posição '+br24(v['rank'])+' · '+str(v['hits'])+' cliques' for dt,i,v in sorted(self.manual)]
        sections=[('Projeto e período',(self.domain or 'Páginas sem domínio configurado')+' · '+self.month+' · Gerado em '+date82(self.today)+'\nRegistro do ambiente Dev. Nenhuma alteração aplicada ou publicação automática.'),
                  ('O que fizemos','\n'.join(archive) or 'Nenhuma atividade registrada no período.'),
                  ('Pendências atuais','\n'.join(pending) or 'Nenhuma decisão pendente.'),
                  ('O que observamos',txt+'\n'+'\n'.join(readings)),
                  ('Fonte e limitações','Registros manuais do cliente. Sem conexão Google, coleta em tempo real ou garantia de posição. As ações são editoriais. O relatório é um resumo da trilha e não substitui uma entrega contratada.')]
        if self.pid:
            sections.extend((title,body) for (title,body),r in zip(self.technical(),self.diagnostics()) if r[2]['updated'][:7]==self.month)
        return sections

    def view_relatorios(self,db):
        sections=self.report(db)
        h=self.period()+'<section class="card"><small>Resumo mensal · Dev</small>'
        for title,body in sections:h+='<h3>'+title+'</h3><pre>'+E(body)+'</pre>'
        h+=self.download('Baixar relatório em PDF','Imagine-SEO-'+self.month+'.pdf','application/pdf',pdf82('Imagine SEO / Atividades',self.month,sections))+'</section>'
        h+='<h2>Entregas do serviço</h2><p>O diagnóstico avulso cobre até 30 URLs no escopo inicial e tem prazo de até 10 dias úteis. Na gestão, o relatório mensal vence até o 5º dia útil após o ciclo. Há uma rodada de revisão e correções de erro sem custo.</p>'
        return h+'<p>Os prazos dependem da confirmação do Portal. Nenhuma entrega contratada foi marcada como concluída por este resumo.</p>'

    def view_exportar(self,db):
        h='<section class="card"><h2>Leve os dados do projeto</h2><p>A exportação inclui a configuração, páginas ativas, versões atuais das tarefas, textos, temas e leituras manuais. Não inclui a sessão ou as credenciais da Conta.</p>'
        data=dict(projeto=self.cfg,paginas=[r[2] for r in self.pages.values()],trilha=[r[2] for r in self.items.values()])
        h+='<div class="row">'+self.download('Baixar projeto em JSON','Imagine-SEO-dados.json','application/json',json.dumps(data,ensure_ascii=False,indent=2).encode())
        import csv,io
        buf=io.StringIO()
        out=csv.writer(buf,delimiter=';')
        out.writerow(('URL','Termo','Data','Posição','Impressões','Cliques','Fonte'))
        def safe(value):
            return "'"+value if value.lstrip().startswith(('+','=','-','@')) or re.search(r'[\r\n\t]',value) else value
        total=0
        for i,r in self.pages.items():
            d=r[2]
            for dt,row in sorted(d.get('series',{}).items()):
                out.writerow([safe(d['c']['url']),safe(d['c']['key']),dt,br24(row['rank']),row['views'],row['hits'],'Manual'])
                total+=1
        if total:h+=self.download('Métricas em CSV','Imagine-SEO-metricas.csv','text/csv',buf.getvalue().encode('utf-8-sig'))
        else:h+='<span>CSV disponível após a primeira medição.</span>'
        return h+'</div></section>'+self.a('relatorios','Ver relatórios em PDF →')+'<p>Após o encerramento efetivo, o prazo comercial previsto para exportação é de 30 dias. O protocolo e as condições do cancelamento são geridos pelo Portal.</p>'


    def diagnostics(self):
        return sorted(self.listing('sinais').values(),key=lambda r:r[2]['url'])

    def technical(self):
        result=[]
        for v,at,r in self.diagnostics():
            actions=[tip for bit,(label,tip) in zip(r['bits'],SEO_CHECKS_2612) if bit=='0']
            result.append((r['url'],at+' · '+str(r['bits'].count('1'))+' de 7 sinais · Revisão '+str(v)+'\n'+
                ('\n'.join(actions) if actions else 'Sem pendências nos sete sinais conferidos.')))
        return result

    def view_diagnostico(self,db):
        h='<p>Confira o HTML salvo pelo seu navegador. O motor do Imagine SEO lê o arquivo no dispositivo e indica o que revisar. Nenhuma página é acessada ou modificada.</p>'
        if not self.pid:return h+self.setup()
        h+='<section class="card"><h2>Verificar uma página</h2><p>Informe a URL correspondente ao arquivo do domínio '+E(self.domain)+'. A origem é declarada por você. O arquivo fica no seu computador.</p>'
        h+='<label>Arquivo HTML em UTF-8, até 512 KB<input type="file" id="seo-file" accept=".html,.htm,text/html"></label><p role="status" id="seo-result"></p><div id="seo-lines"></div>'
        fields=self.field('url','Endereço da página analisada',self.cfg['url'],450)+'<input type="hidden" name="bits" value=""><p>Ao salvar, apenas a URL e os sete sinais entram no histórico do projeto.</p>'
        h+='<div hidden id="seo-save">'+self.form('sinais','Salvar verificação',fields)+'</div></section>'
        rows=self.technical()
        h+='<h2>Diagnóstico técnico · '+str(len(rows))+' de '+('1 URL' if self.cfg.get('one') else '30 URLs')+'</h2><p>A última conferência de cada URL aparece abaixo. Uma nova leitura da mesma página atualiza a versão. Esta triagem é limitada ao HTML fornecido e não substitui a auditoria contratada.</p>'
        if rows:
            sections=[('Escopo',self.domain+' · Arquivos fornecidos pelo cliente. Sete sinais do HTML, sem verificação de origem, coleta externa, produção ou garantias de posição.')]+rows
            h+=self.download('Baixar diagnóstico em PDF','Imagine-SEO-diagnostico.pdf','application/pdf',pdf82('Imagine SEO / Triagem',date82(self.today),sections))
        for label,notes in rows:
            h+='<details><summary>'+E(label)+'</summary><pre>'+E(notes)+'</pre>'+self.a('paginas','Planejar uma tarefa →')+'</details>'
        return h

