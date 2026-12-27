"""Operação do cliente no ambiente de homologação da Conta."""
import ipaddress as seo3ip
from urllib.parse import quote as seo3quote, unquote as seo3unquote, urlencode as seo3encode


def seo3url(raw):
    # Apenas identificação. Nenhum DNS, redirecionamento ou leitura remota.
    msg = 'Use um domínio público ou uma URL HTTPS sem credenciais, parâmetros ou fragmentos.'
    check24(0<len(raw)<=450 and not re.search(r'[\s\x00-\x1f\x7f\\@?#<>"\']',raw),msg)
    try:
        u=urlsplit(raw if '://' in raw else 'https://'+raw)
        host=(u.hostname or '').encode('idna').decode().lower()
        valid=u.scheme=='https' and not u.username and not u.password and u.port is None
        try:
            seo3ip.ip_address(host)
            valid=False
        except ValueError:
            pass
        path=seo3unquote(u.path,errors='strict')
    except (UnicodeError,ValueError):
        raise ValueError(msg)
    check24(valid and len(host)<=253 and re.fullmatch(r'(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}',host)
            and host.split('.')[-1] not in {'local','localhost','internal','lan','arpa','home','private','onion'}
            and not re.search(r'[\x00-\x1f\x7f\\?#<>%]',path)
            and not any(s in ('.','..') for s in path.split('/')),msg)
    return host,'https://'+host+seo3quote(path.rstrip('/') or '/',safe='/~-._')


def seo3host(url):
    try:return seo3url(url)[0]
    except ValueError:return ''


class SeoTrilhaDev:
    names={'inicio':'Visão geral','projeto':'Meu projeto','plano':'Meu plano','diagnostico':'Diagnóstico técnico','paginas':'Páginas e tarefas',
           'conteudos':'Conteúdos','temas':'Temas e concorrentes','aprovacoes':'Aprovações',
           'desempenho':'Desempenho','geo':'GEO e AEO','relatorios':'Relatórios','conexoes':'Integrações','exportar':'Exportar'}
    types={'sinais':'diagnostico','tarefa':'paginas','conteudo':'conteudos','tema':'temas','concorrente':'temas','observacao':'geo'}
    flow={'Rascunho':{'enviar':'Em revisão'},'Ajustes':{'enviar':'Em revisão'},
          'Em revisão':{'ajustar':'Ajustes','conferir':'Aguardando aprovação'},
          'Aguardando aprovação':{'aprovar':'Aprovado','ajustar':'Ajustes'},
          'Aprovado':{'receber':'Recebido'}}
    def __init__(self,service,path,read,origin,cookies,body,query):
        require(ENV56=='dev' and not PROD56 and path=='painel' and len(query)<200)
        self.proof=digest('area24-seo'+credential(AUTH,cookies))
        self.scope=(O,P,'seo')
        self.profiles=(*self.scope[:2],'seo.dev3')
        self.b=None
        self.q=one24(query)
        require(not set(self.q)-{'i','rev','archive','edit','t','p','m','item','new','all'})
        if not read:
            require(origin==ORIGIN['seo'] and not query and len(body)<110000 and
                    service.headers.get('Content-Type','').split(';')[0]=='application/x-www-form-urlencoded')
            self.b=one24(body)
            require(secrets.compare_digest(self.b.get('proof',''),self.proof))
        params=self.q if read else self.b
        self.tab=params.get('t','paginas' if set(self.q)&{'i','edit','archive'} else 'inicio')
        require(self.tab in self.names)
        self.pid=params.get('p')
        self.today=now24().date().isoformat()
        self.month=self.q.get('m',self.today[:7])
        if not re.fullmatch(r'20\d\d-(?:0[1-9]|1[012])',self.month) or self.month>self.today[:7]:
            self.month=self.today[:7]

    def load(self,db):
        self.projects=all24(db,self.profiles)
        original=all24(db,self.scope)
        self.rows={key:row for key,row in original.items() if self.valid_page(row[2])}
        self.incomplete={key:row for key,row in original.items() if key not in self.rows}
        if self.pid is None:
            page=self.rows.get(self.q.get('i'))
            domain=seo3host(page[2]['c']['url']) if page else ''
            self.pid=next((k for k,r in self.projects.items() if r[2]['domain']==domain),next(iter(self.projects),''))
        require(self.pid in self.projects or self.pid=='' and not self.projects)
        self.version,_,self.cfg=self.projects.get(self.pid,(0,'',{}))
        self.itemscope=(*self.scope[:2],'seo.dev3.'+self.pid)
        self.items=all24(db,self.itemscope) if self.pid else {}
        self.domain=self.cfg.get('domain','')
        self.pages={i:r for i,r in self.rows.items() if not r[2].get('arch') and
                    (not self.domain or seo3host(r[2]['c']['url'])==self.domain)}
        self.offer=self.cfg.get('offer','')
        self.audit=self.offer=='auditoria'
        self.plan=SEO_PUBLIC_2612['planos'].get(self.offer,{})
        self.geo=self.plan.get('geo_aeo',False)
        self.day=self.today
        self.jobs={i:r for i,r in self.items.items() if r[2]['kind'] in ('tarefa','conteudo') and not r[2].get('arch')}
        self.manual=[(dt,i,v) for i,r in self.pages.items() for dt,v in r[2].get('series',{}).items() if dt[:7]==self.month]
        self.pending={i:r for i,r in {**self.pages,**self.jobs}.items() if r[2]['state'] in ('Em revisão','Aguardando aprovação','Ajustes','Bloqueado')}
        self.pageid=self.q.get('i','')
        self.item=self.q.get('item','')
        require((not self.pageid or self.pageid in self.rows or self.pageid in self.incomplete)
                and (not self.item or self.item in self.items))

    def listing(self,kind):
        return {i:r for i,r in self.items.items() if r[2]['kind']==kind and not r[2].get('arch')}

    def selection(self):
        return dict(site=self.cfg['site'],mode='auditoria' if self.audit else 'mensal',
                    plan='essencial' if self.audit else self.offer,extras=self.cfg.get('extras',{}))

    def link(self,tab,**args):
        return '?'+seo3encode(dict(t=tab,p=self.pid,**args))

    def record(self,db,scope,key,rev,event,data):
        save24(db,scope,key,rev,event,data)
        db.commit()

    @staticmethod
    def valid_page(d):
        return (isinstance(d,dict) and isinstance(d.get('c'),dict)
                and all(isinstance(d['c'].get(k),str) and d['c'][k].strip()
                        for k in ('name','url','key','headline','description','h1','copy')))

    def page_version(self,db,i,version):
        require(re.fullmatch(r'[1-9][0-9]{0,8}',version))
        row=db.execute('select data from changes where org=? and who=? and app=? and id=? and v=?',
                       (*self.scope,i,int(version))).fetchone()
        require(row)
        d=json.loads(row[0])
        check24(self.valid_page(d),'Esta versão antiga está incompleta. Consulte a versão mais recente.')
        return d['c']

    def page_change(self,db):
        b=self.b
        op=b['op']
        require(op in {'edit','review','ok','fix','stats','archive','restore'})
        page=self.rows.get(b.get('i'))
        incomplete=self.incomplete.get(b.get('i'))
        require(page or ((not b.get('i') or incomplete) and op=='edit'))
        if op=='archive' and page and page[2].get('arch'):
            domain=seo3host(page[2]['c']['url'])
            if any(cfg['domain']==domain and cfg.get('one') for _,_,cfg in self.projects.values()):
                check24(not any(not d.get('arch') and seo3host(d['c']['url'])==domain for _,_,d in self.rows.values()),
                        'O projeto de página única já tem uma página ativa.')
        if op in ('edit','restore'):
            # O cadastro de SEO fica isolado dos validadores homônimos dos outros produtos.
            # A leitura e a validação da unicidade já estão sob BEGIN IMMEDIATE.
            i=b['i']
            rev,_,d=page or incomplete or (0,'',{})
            check24(str(rev)==b['v'],'Esta página mudou. Atualize a tela e confira a última versão.')
            require(not d.get('arch'))
            if not i:
                check24(len(self.rows)+len(self.incomplete)<120,'Limite de páginas do ambiente Dev atingido.')
                i=secrets.token_hex(8)
            raw=self.page_version(db,i,b['rev']) if op=='restore' else b
            limits={'url':450,'key':130,'headline':130,'description':900,'h1':130,'copy':6000,'name':130}
            c={k:text24(raw,k,n) for k,n in limits.items()}
            check24(clean24(c['key']),'Informe um termo com letras ou números.')
            host,url=seo3url(c['url'])
            prev=d.get('c') or {}
            if not page or c['url']!=prev['url']:
                check24(not self.domain or host==self.domain,'A URL precisa pertencer ao domínio selecionado.')
                if self.cfg.get('one'):
                    check24(url==self.cfg['url'],'Use a URL cadastrada no projeto de página única.')
                c['url']=url
            if d.get('series'):
                check24(all(prev.get(k)==c[k] for k in ('url','key')),'Preserve a URL e o termo que possuem medições.')
            if not page or c['url']!=prev['url'] or c['key']!=prev['key']:
                for k,r in self.rows.items():
                    if k==i or r[2].get('arch'):continue
                    prior=r[2]['c']['url']
                    if seo3host(prior)==host:
                        check24(seo3url(prior)[1]!=url or (not self.cfg.get('one') and
                                clean24(r[2]['c']['key'])!=clean24(c['key'])),
                                'Esta página já existe. Use a edição, o histórico ou a área de temas.')
                        check24(not (self.cfg.get('one') and host==self.domain),'Projeto de página única. Trabalhe novas seções na URL existente.')
            d.update(c=c,state='Rascunho',rev=d.get('rev',0)+1)
            d.pop('decision',None)
            require(self.valid_page(d))
            self.record(db,self.scope,i,rev,'Versão '+str(d['rev']),d)
            return self.link('paginas',i=i)
        if op=='ok':
            check24(b.get('confirm')=='sim','Confirme a revisão editorial antes de aprovar a página.')
        key=change24(db,self.scope,b)
        return self.link('paginas',i=key)

    def project_change(self,db):
        b=self.b
        op=b['op']
        key=b.get('id','')
        v=b.get('v')
        check24(v==str(self.version),'O projeto mudou. Reabra a trilha antes de continuar.')
        if op=='novo':
            domain,url=seo3url(text24(b,'url',450))
            check24(len(self.projects)<25,'O limite de projetos deste ambiente foi atingido.')
            check24(all(x[2]['domain']!=domain for x in self.projects.values()),'Este domínio já existe. Selecione o projeto na lista.')
            cfg=dict(domain=domain,url=url,site=b['site'],one=b.get('one')=='sim',offer='',extras={},start=self.today)
            require(cfg['site'] in ('imagine','externo'))
            if cfg['one']:
                check24(len({r[2]['c']['url'] for r in self.rows.values() if not r[2].get('arch') and seo3host(r[2]['c']['url'])==domain})<=1,
                        'Este domínio possui mais de uma página ativa.')
            self.pid=secrets.token_hex(8)
            rev=0
        else:
            require(self.pid and key==self.pid)
            cfg=self.cfg.copy()
            rev=self.version
        if op in ('novo','objetivo'):
            cfg.update(goal=text24(b,'goal',210,True),region=text24(b,'region',100,True))
            event='Projeto configurado'
            dest='plano' if op=='novo' else 'projeto'
        elif op=='plano':
            offer=b['offer']
            require(offer in (*SEO_PUBLIC_2612['planos'],'auditoria'))
            self.offer=offer
            self.audit=offer=='auditoria'
            extras={}
            for name in SEO_PUBLIC_2612['adicionais']:
                if b.get(name):
                    n=val24(b[name])
                    check24(n<=999,'Confira a quantidade do adicional.')
                    if n:extras[name]=n
            cfg.update(offer=offer,extras=extras)
            self.cfg=cfg
            seoEstimateDev(self.selection())
            event='Referência comercial revisada'
            dest='plano'
        elif op=='manual':
            cfg['manual']=True
            event='Acompanhamento manual escolhido'
            dest='inicio'
        else:raise PermissionError
        self.record(db,self.profiles,self.pid,rev,event,cfg)
        return self.link(dest)

    def item_change(self,db):
        b=self.b
        require(self.pid)
        key=b.get('id','')
        op=b['op']
        require(key in self.items or (not key and op=='salvar'))
        rev,_,old=self.items.get(key,(0,'',{}))
        check24(str(rev)==b['v'],'Esta versão já mudou. Reabra o item antes de continuar.')
        kind=old.get('kind') or b['kind']
        require(kind in self.types and kind!='sinais')
        d=old.copy()
        isjob=kind in ('tarefa','conteudo')
        if not key:
            check24(len(self.items)<400,'Limite de registros da trilha atingido no Dev.')
            key=secrets.token_hex(8)
            d.update(kind=kind,created=self.today,cycle=self.month,state='Rascunho',source='Cliente')
        if op=='salvar':
            require(not d.get('arch') and (not isjob or d['state'] in ('Rascunho','Ajustes')))
            d.update(name=text24(b,'name',135),note=text24(b,'note',5500 if isjob else 650,kind in ('tema','concorrente')))
            if kind=='concorrente':
                d['name']=seo3url(d['name'])[0]
                check24(d['name']!=self.domain,'Indique um domínio diferente do seu.')
            if kind in ('tema','concorrente'):
                check24(all(i==key or d['name'].casefold()!=r[2]['name'].casefold() for i,r in self.listing(kind).items()),
                        'Este item já está na sua lista.')
            if kind=='tema':
                require(b['intent'] in ('Conhecer','Comparar','Comprar','Busca local'))
                d['intent']=b['intent']
            if kind=='observacao':
                require(self.geo and b['mention'] in ('Citado','Sem citação'))
                d.update(day=day24(b['day']),mention=b['mention'],engine=text24(b,'engine',80))
                check24(d['day']<=self.today,'Use uma data até hoje.')
            if isjob:
                require(b['priority'] in ('Alta','Normal','Baixa'))
                page=b.get('page','')
                require(not page or page in self.pages)
                d.update(priority=b['priority'],page=page,url=self.pages[page][2]['c']['url'] if page else self.cfg['url'],
                         state='Rascunho',revision=d.get('revision',0)+1)
                for stale in ('reason','check','approved','reviewed','received'):d.pop(stale,None)
            event='Dados revisados' if rev else 'Registro criado'
        elif op=='guardar':
            require(rev and not isjob)
            d['arch']=not d.get('arch')
            event='Arquivado' if d['arch'] else 'Reativado'
            if not d['arch'] and kind in ('tema','concorrente'):
                check24(not any(r[2]['name'].casefold()==d['name'].casefold() for r in self.listing(kind).values()),'Já há outro item ativo com esse nome.')
        else:
            require(rev and isjob and not d.get('arch'))
            state=d['state']
            if op=='bloquear' and state in ('Rascunho','Em revisão','Ajustes','Aguardando aprovação'):
                d.update(back=state,state='Bloqueado',reason=text24(b,'reason',500))
            elif op=='retomar' and state=='Bloqueado':
                d['state']=d.pop('back')
                d.pop('reason',None)
            else:
                require(op in self.flow.get(state,{}))
                if op=='conferir':
                    check24(b.get('facts')=='sim' and b.get('quality')=='sim','Revise as fontes e a qualidade antes de avançar.')
                    d.update(check=text24(b,'check',380),reviewed=self.today)
                if op=='ajustar':d['reason']=text24(b,'reason',500)
                if op=='aprovar':
                    check24(bool(d.get('check')) and b.get('confirm')=='sim','Confirme a versão e a revisão editorial.')
                    d['approved']=self.today
                if op=='receber':d['received']=self.today
                d['state']=self.flow[state][op]
            event=d['state']
        d['updated']=self.today
        self.record(db,self.itemscope,key,rev,event,d)
        return self.link(self.types[kind],**({'item':key} if isjob else {}))

    def response(self):
        with closing(openPanel24()) as db:
            try:
                op=self.b['op'] if self.b is not None else None
                native=op in ('edit','review','ok','fix','stats','archive','restore')
                if op and (not native or op in ('edit','restore')):db.execute('begin immediate')
                self.load(db)
                if op:
                    if native:redirect=self.page_change(db)
                    elif op=='sinais':redirect=self.signal_change(db)
                    elif op in ('novo','objetivo','plano','manual'):redirect=self.project_change(db)
                    else:redirect=self.item_change(db)
                    return ROOT+'painel'+redirect,'redirect',None
                return self.screen(self.render(db))
            except (ValueError,Invalid80) as exc:
                db.rollback()
                return box24('seo','<p><a href="painel">Voltar à visão geral</a></p>',str(exc))

    def signal_change(self,db):
        b=self.b
        require(self.pid and self.pid==b['id'] and re.fullmatch('[01]{7}',b['bits']) and
                set(b)=={'op','proof','p','t','id','v','bits','url'})
        check24(str(self.version)==b['v'],'O projeto mudou. Confira novamente.')
        host,url=seo3url(text24(b,'url',450))
        check24(host==self.domain,'O HTML deve corresponder ao domínio deste projeto.')
        prior=self.listing('sinais')
        if self.cfg.get('one'):
            check24(url==self.cfg['url'],'Confira apenas a URL cadastrada no projeto de página única.')
        key=next((i for i,r in prior.items() if r[2]['url']==url),None)
        check24(key or (len(prior)<30 and len(self.items)<400),'A triagem deste ambiente cobre até 30 URLs distintas por projeto.')
        v=prior[key][0] if key else 0
        d=dict(kind='sinais',name=url,url=url,updated=self.today,bits=b['bits'],source='HTML local informado')
        self.record(db,self.itemscope,key or secrets.token_hex(8),v,'Triagem técnica',d)
        return self.link('diagnostico')

