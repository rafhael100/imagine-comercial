"""Projetos e conferência editorial de Sites. A contratação e o aceite pertencem ao Portal."""
class SitesTrilhaDev:
    names={'inicio':'Visão geral','projetos':'Meus projetos','briefing':'Briefing','marca':'Marca e materiais',
           'paginas':'Páginas e seções','busca':'SEO e conversão','previa':'Prévia do site',
           'revisao':'Revisão e ajustes','versoes':'Histórico de versões','entrega':'Domínio e entrega',
           'manutencao':'Manutenção','conexoes':'Integrações','arquivos':'Meus arquivos'}
    formats={'Onepage':'One Page','Landing page':'Landing Page','Site completo':'Site completo'}
    # Compartilha componentes de apresentação. Não herda operações do SEO.
    icon=SeoClienteDev.icon
    a=SeoClienteDev.a
    field=SeoClienteDev.field
    tick=SeoClienteDev.tick
    form=SeoClienteDev.form
    select=SeoClienteDev.select
    download=SeoClienteDev.download
    link=SeoClienteDev.link
    def __init__(self,service,path,read,origin,cookies,body,query):
        require(ENV56=='dev' and not PROD56 and path=='painel' and len(query)<200)
        self.scope=(O,P,'sites')
        self.proof=digest('area24-sites'+credential(AUTH,cookies))
        self.today=now24().date().isoformat()
        self.q=one24(query)
        require(not set(self.q)-{'p','t','i','edit','rev','archive','new','page','offset'})
        self.b=None
        if not read:
            require(not query and origin==ORIGIN['sites'] and 0<len(body)<110000 and
                    service.headers.get('Content-Type','').split(';')[0]=='application/x-www-form-urlencoded')
            self.b=one24(body)
            require(self.b.get('op') and secrets.compare_digest(self.b.get('proof',''),self.proof))
        q=self.q if read else self.b
        fallback='versoes' if 'rev' in q else 'briefing' if q.get('edit') else 'previa' if q.get('i') else 'projetos' if 'archive' in q else 'inicio'
        self.tab=q.get('t',fallback)
        self.pid=q.get('p',q.get('i'))
        require(self.tab in self.names and (read or self.pid is not None))

    @staticmethod
    def config(data):
        c=json.loads(json.dumps(data.get('c') or {}))
        if c.get('headline') and 'pages' not in c:
            c['pages']=[dict(title='Início',slug='',**{k:c.get(k,'') for k in ('headline','copy','benefits','cta','url')})]
        c.setdefault('pages',[])
        return c

    def load(self,db):
        self.projects=all24(db,self.scope)
        if self.q.get('edit') and not self.q.get('i') and 'p' not in self.q:self.pid=''
        if self.pid is None:
            self.pid=next((k for k,r in self.projects.items() if not r[2].get('arch')),'')
        require(not self.pid or self.pid in self.projects)
        self.version,self.at,self.data=self.projects.get(self.pid,(0,'',{}))
        self.c=self.config(self.data)
        self.pages=self.c['pages']
        self.kind=self.c.get('kind','Onepage')
        self.name=self.c.get('name','Projeto sem briefing')
        self.state=self.data.get('state','Rascunho')
        self.rev=self.data.get('rev',0)
        self.archived=bool(self.data.get('arch'))
        self.tickets=self.data.get('tickets',[])
        self.opened=sum(1 for x in self.tickets if not x.get('closed'))
        self.materials=self.c.get('materials',[])
        self.multi=self.kind=='Site completo'
        self.n=self.index(self.q.get('page','0'),len(self.pages)+1)
        self.pg=self.pages[self.n] if self.n<len(self.pages) else {}
        self.key=(*self.scope,self.pid)
        self.approved=self.state=='Aprovado' and bool(self.pages)
        self.ready=self.approved and self.data.get('checked')==self.rev and SitesPrivacy.current(self.scope,self.pid,self.data)
        if self.pid and not self.pg and self.pages and self.tab in ('busca','previa'):self.n,self.pg=0,self.pages[0]

    def index(self,value,limit):
        require(re.fullmatch('[0-9]{1,6}',value) and int(value)<limit)
        return int(value)

    def past(self,db,num):
        require(self.pid and re.fullmatch(r'[1-9]\d{0,7}',num))
        row=db.execute('select data from changes where org=? and who=? and app=? and id=? and v=?',(*self.key,int(num))).fetchone()
        require(row)
        return self.config(json.loads(row[0]))

    def stages(self):
        c=self.c
        return [('briefing','Definir o projeto','Indique a oferta, o público e o objetivo.',bool(c.get('brief') and c.get('name'))),
                ('marca','Preparar a marca','Escolha uma cor e indique os materiais disponíveis.',bool(c.get('brand'))),
                ('paginas','Organizar o conteúdo','Revise as seções, os benefícios e o botão principal.',bool(self.pages)),
                ('busca','Planejar a busca e a conversão','Preencha título e descrição de cada página.',bool(self.pages) and all(p.get('meta') and p.get('description') for p in self.pages)),
                ('previa','Conferir a prévia','Confira no celular e no computador e encaminhe para revisão.',self.state in ('Em revisão','Aprovado','Ajustes')),
                ('revisao','Revisar esta versão','Confira a versão atual e aprove ou registre ajustes.',self.approved),
                ('entrega','Conferir a entrega','Revise o domínio pretendido e os itens de entrega.',self.ready)]

    def next_step(self):
        return next((s for s in self.stages() if not s[-1]),
                    ('arquivos','Guardar os arquivos','Baixe o resumo e consulte as próximas etapas no Portal.',False))


    @staticmethod
    def destination(value):
        msg='Use um destino HTTPS público, sem usuário ou senha.'
        check24(value.startswith('https://') and not re.search(r'''[\s\x00-\x1f\x7f\\<>"']''',value),msg)
        u=urlsplit(value)
        check24('@' not in u.netloc and ':' not in u.netloc,msg)
        seo3url('https://'+u.netloc)
        return value

    def change(self,db):
        b,d,c=self.b,self.data,self.c
        op=b['op']
        require(self.pid==b.get('id') and (self.pid or op=='novo'))
        check24(b.get('v')==str(self.version),'Este projeto mudou em outra aba. Reabra a versão atual antes de salvar.')
        require(not self.archived or op=='archive')
        txt=lambda key,n,optional=False:text24(b,key,n,optional)
        confirm=lambda field:check24(b.get(field)=='sim','Confirme os itens indicados para continuar.')
        dest='inicio'
        edit=op in ('novo','briefing','marca','material','retirar','pagina','mover','remover','busca','restore')
        if op in ('novo','briefing'):
            kind=txt('kind',30)
            require(kind in self.formats)
            check24(kind=='Site completo' or len(self.pages)<=1,'Revise as páginas internas antes de mudar para uma página única.')
            if op=='novo':
                require(not self.pid)
                check24(len(self.projects)<120,'Limite de projetos do ambiente Dev atingido.')
                self.pid=secrets.token_hex(8)
            domain=txt('domain',253,True)
            if domain:
                host,url=seo3url(domain)
                check24(url=='https://'+host+'/','Informe apenas o domínio, sem o caminho da página.')
                domain=host
            if kind!='Landing page':
                for page in self.pages:page.pop('form',None)
            c['privacy']=SitesPrivacy.read(b,c.get('privacy',{}))
            c.update(name=txt('name',130),kind=kind,brief=txt('brief',900),goal=txt('goal',250),
                     offer=txt('offer',600),domain=domain,region=txt('region',130,True))
            event='Projeto criado' if op=='novo' else 'Briefing atualizado'
            dest='marca'
        elif op=='marca':
            color=txt('color',7)
            check24(re.fullmatch('#[a-fA-F0-9]{6}',color),'Escolha uma cor válida para a marca.')
            c.update(color=color,brand=txt('brand',130),tone=txt('tone',130),directions=txt('directions',700,True))
            event,dest='Identidade visual revisada','paginas'
        elif op=='material':
            confirm('rights')
            check24(len(self.materials)<30,'Limite de referências do ambiente Dev atingido.')
            c.setdefault('materials',[]).append(dict(name=txt('asset',130),url=self.destination(txt('url',500)),note=txt('note',280,True)))
            event,dest='Referência autorizada incluída','marca'
        elif op=='retirar':
            self.materials.pop(self.index(b['pos'],len(self.materials)))
            event,dest='Referência retirada da versão atual','marca'
        elif op in ('pagina','busca','mover','remover'):
            i=self.index(b['pos'],len(self.pages)+int(op=='pagina'))
            if op=='pagina':
                check24(self.multi or i==0,'Este formato tem uma única página.')
                slug=txt('slug',90) if i else ''
                check24(not i or re.fullmatch('[a-z0-9]+(?:-[a-z0-9]+)*',slug),'Use letras minúsculas, números e hífen no caminho.')
                check24(not any(j!=i and p['slug']==slug for j,p in enumerate(self.pages)),'Esse caminho já está em uso.')
                if i==len(self.pages):self.pages.append({})
                self.pages[i].update(title=txt('title',90),slug=slug,headline=txt('headline',130),copy=txt('copy',6000),
                    benefits=txt('benefits',900),cta=txt('cta',130),url=self.destination(txt('url',900)),extra=txt('extra',1200,True))
                event,dest='Conteúdo revisado','busca'
            elif op=='busca':
                fields=txt('form',260,True) if self.kind=='Landing page' else ''
                self.pages[i].update(meta=txt('meta',90),description=txt('description',230),term=txt('term',90),form=fields)
                event,dest='Busca e conversão revisadas','previa'
            else:
                require(i>0 and self.multi)
                if op=='remover':
                    confirm('confirm')
                    self.pages.pop(i)
                    event='Página retirada da versão atual'
                else:
                    require(b.get('dir') in ('-1','1'))
                    j=i+int(b['dir'])
                    require(0<j<len(self.pages))
                    self.pages[i],self.pages[j]=self.pages[j],self.pages[i]
                    event='Menu reordenado'
                dest='paginas'
        elif op=='restore':
            confirm('confirm')
            c=self.past(db,b['rev'])
            check24(c.get('name'),'O registro antigo está incompleto. Atualize seu briefing.')
            event='Restaurado o registro '+b['rev']+' como rascunho'
        elif op=='archive':
            d['arch']=not self.archived
            event='Arquivado' if d['arch'] else 'Reativado'
            dest='projetos'
        elif op=='review':
            require(self.state=='Rascunho')
            check24(all(s[-1] for s in self.stages()[:4]),'Complete o briefing, a marca, as páginas e a busca antes de revisar.')
            confirm('preview')
            fingerprint=SitesPrivacy.check(self.scope,self.pid,c,self.rev)
            check24(fingerprint,SitesPrivacy.missing)
            d.update(state='Em revisão',privacy_review=fingerprint)
            event,dest='Prévia encaminhada para conferência no painel','revisao'
        elif op in ('ok','fix'):
            require(self.state=='Em revisão' and self.pages)
            if op=='fix':
                d.update(state='Ajustes',reason=txt('reason',500),reason_rev=self.rev)
                event,dest='Ajustes solicitados','revisao'
            else:
                confirm('confirm')
                check24(SitesPrivacy.current(self.scope,self.pid,d),'Confira novamente a privacidade desta versão no briefing.')
                d.update(state='Aprovado',approved=self.today)
                event,dest='Prévia aprovada no Dev','entrega'
        elif op=='check':
            require(self.approved)
            check24(c.get('domain'),'Preencha o domínio no briefing e revise a nova versão.')
            for field in ('domain_ok','content_ok','privacy_ok'):confirm(field)
            check24(SitesPrivacy.current(self.scope,self.pid,d),'Confira novamente a privacidade desta versão no briefing.')
            d['checked']=self.rev
            event,dest='Lista de entrega conferida','entrega'
        elif op=='ticket':
            check24(len(self.tickets)<100,'Limite de solicitações de teste atingido.')
            d.setdefault('tickets',[]).append(dict(topic=txt('topic',85),detail=txt('detail',700),date=self.today,rev=self.rev))
            event,dest='Pedido de manutenção registrado no Dev','manutencao'
        elif op in ('fechar','reabrir'):
            t=self.tickets[self.index(b['pos'],len(self.tickets))]
            require(bool(t.get('closed'))==(op=='reabrir'))
            t['closed']=op=='fechar'
            event,dest=('Pedido encerrado' if t['closed'] else 'Pedido reaberto'),'manutencao'
        else:raise PermissionError
        if edit:
            if self.pid in self.projects and c==self.config(self.data) and op!='restore':
                return self.link(dest)
            if c['pages']:
                for field in ('headline','copy','benefits','cta','url'):c[field]=c['pages'][0][field]
            d.update(c=c,state='Rascunho',rev=self.rev+1)
            for k in ('approved','checked','decision','privacy_review'):d.pop(k,None)
        save24(db,self.scope,self.pid,self.version,event,d)
        db.commit()
        return self.link(dest,**({'page':i} if op in ('pagina','busca') else {}))

    def response(self):
        with closing(openPanel24()) as db:
            try:
                if self.b is not None:db.execute('begin immediate')
                self.load(db)
                if self.b is not None:return ROOT+'painel'+self.change(db),'redirect',None
                return self.screen(self.render(db))
            except (ValueError,Invalid80) as exc:
                db.rollback()
                return box24('sites','<p><a href="painel">Voltar à visão geral</a></p>',str(exc))
