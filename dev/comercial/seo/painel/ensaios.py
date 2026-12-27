"""Renderizações do produto e operações reais em arquivo SQLite temporário."""
def exercise(g):
    from pathlib import Path
    from types import SimpleNamespace
    from urllib.parse import urlencode, parse_qs
    from tempfile import TemporaryDirectory
    import re,base64,json
    docs={}
    with TemporaryDirectory() as folder:
        g.update(DB=Path(folder)/'qa.sqlite',O='empresa-teste-a',P='pessoa-teste-a',EMAIL='cliente@example.test')
        service=SimpleNamespace(headers={'Content-Type':'application/x-www-form-urlencoded'})
        cookie='h'*64
        proof=g['digest']('area24-seo'+cookie)
        base=g['ORIGIN']['seo']
        def call(q='',b=None,host=base):
            return g['area24'](service,'seo','painel',b is None,host,g['AUTH']+'='+cookie,
                               '' if b is None else urlencode(b),q)
        def get(name='',**q):
            h,n,c=call(urlencode(q))
            assert n and c is None and 'data-seo-client="3"' in h and 'Sair' in h
            assert 'cliente@example.test' in h and 'img alt="" src="data:image/webp' in h
            if name:docs[name]={'html':h,'nonce':n}
            return h
        def deny(fn):
            try:fn()
            except (PermissionError,KeyError):return
            raise AssertionError('Ação indevida aceita')
        def post(op,v=0,id='',allowed=True,**fields):
            h,mode,cc=call('',dict(proof=proof,op=op,v=v,id=id,**fields))
            if not allowed:
                assert mode!='redirect' and 'role="alert"' in h
                return
            assert mode=='redirect' and not cc
            return {k:x[0] for k,x in parse_qs(h.partition('?')[2]).items()}
        assert 'Vamos começar' in get('vazio')
        for t in g['SeoClienteDev'].names:get('base-'+t,t=t)
        deny(lambda:call('',dict(proof='bad',op='novo')))
        deny(lambda:call('',dict(proof=proof,op='novo'),'https://example.invalid'))
        for bad in ('https://127.0.0.1/','http://foo.example/','https://example.test/?key=x','localhost','a.internal','https://x@y.example/','https://a.test/%2E%2E/'):
            post('novo',url=bad,site='externo',allowed=False)
        pid=post('novo',url='https://loja.example.test',site='externo',goal='Atrair novos clientes',region='Fortaleza',one='sim')['p']
        get('novo',p=pid,t='plano')
        post('plano',1,pid,p=pid,offer='growth',paginas_duas=1,conteudo_um=1)
        assert '1.128,00' in get('plano',t='plano',p=pid)
        post('plano',1,pid,allowed=False,p=pid,offer='autoridade')
        post('manual',2,pid,p=pid)
        def signal(pid,url,rev,ok=True):
            post('sinais',rev,pid,p=pid,url=url,bits='0101010',t='diagnostico',allowed=ok)
        signal(pid,'https://loja.example.test/',3)
        signal(pid,'https://loja.example.test/x',3,False)
        signal(pid,'https://externo.test/',3,False)
        deny(lambda:post('sinais',3,pid,p=pid,url='loja.example.test',bits='0101001',t='diagnostico',html='privado'))
        deny(lambda:post('salvar',kind='sinais',p=pid,name='X'))
        for kind,name in (('tema','Consultoria para pequenas empresas'),('concorrente','referencia.example.test'),('observacao','Como escolher uma consultoria?')):
            post('salvar',kind=kind,name=name,p=pid,note='Amostra sintética hospedada localmente.',intent='Conhecer',
                 mention='Citado',day=g['now24']().date().isoformat(),engine='Teste de leitura')
        post('salvar',kind='tema',name='Consultoria para pequenas empresas',p=pid,intent='Conhecer',allowed=False)
        form=dict(name='Consultoria empresarial',url='https://loja.example.test/',key='consultoria',headline='Consultoria para empresas em Fortaleza',
                  h1='Consultoria para empresas',description='Conheça o serviço de consultoria para pequenos negócios e veja como planejar os próximos passos da sua empresa.',
                  copy='Consultoria por segmento. '*30,p=pid,i='')
        get('editor',t='paginas',edit='1',p=pid)
        key=post('edit',**form)['i']
        with g['closing'](g['openPanel24']()) as db:
            saved=g['all24'](db,(g['O'],g['P'],'seo'))[key][2]
            assert saved['c']['url']==form['url'] and saved['c']['copy']==form['copy'].strip()
        post('edit',allowed=False,**dict(form,url='https://loja.example.test/outra'))
        post('edit',allowed=False,**dict(form,url='https://outro.example.test/'))
        date=g['now24']().date()
        dt=date.isoformat()
        post('stats',1,p=pid,i=key,day=dt,hits='7',views=130,rank='7,60')
        post('stats',2,p=pid,i=key,day=dt,hits='9',views=8,rank='6',allowed=False)
        post('review',2,p=pid,i=key)
        get('revisao',p=pid,t='paginas',i=key)
        post('ok',3,p=pid,i=key,allowed=False)
        post('ok',3,p=pid,i=key,confirm='sim')
        post('ok',3,p=pid,i=key,confirm='sim',allowed=False)
        assert '8 critérios' in get('pagina',p=pid,t='paginas',i=key)
        get('hist',p=pid,i=key,rev='1')
        item=post('salvar',p=pid,name='Guia de planejamento para empresas',note='Material sintético de teste. <script>throw 1</script>',kind='conteudo',page=key,priority='Alta')['item']
        blocked=post('salvar',p=pid,name='Revisar a descrição',note='Ajustar o primeiro parágrafo.',kind='tarefa',page=key,priority='Normal')['item']
        post('bloquear',1,blocked,p=pid,reason='Confirmar o horário de atendimento')
        assert 'Confirmar o horário' in get('bloqueio',p=pid,t='paginas',item=blocked)
        deny(lambda:post('aprovar',1,item,p=pid,confirm='sim'))
        for action in ('publicar','editarCMS','contratar','aplicar','charge','ativar','remover','redirect'):
            deny(lambda:post(action,1,item,p=pid))
        post('enviar',1,item,p=pid)
        post('conferir',2,item,p=pid,allowed=False)
        post('ajustar',2,item,p=pid,reason='Remover a promessa de primeiro lugar.')
        post('salvar',3,item,p=pid,name='Guia de planejamento',note='Revisão de fonte. <script>throw 1</script>',page=key,priority='Normal')
        post('enviar',4,item,p=pid)
        post('conferir',5,item,p=pid,check='Origem conferida manualmente',facts='sim',quality='sim')
        post('aprovar',6,item,p=pid,allowed=False)
        assert '<script>throw 1' not in get('decisao',p=pid,t='conteudos',item=item)
        for t in g['SeoClienteDev'].names:get('ativo-'+t,t=t,p=pid)
        post('aprovar',6,item,p=pid,confirm='sim')
        post('receber',7,item,p=pid)
        post('retomar',2,blocked,p=pid)
        assert 'Recebido' in get('entrega',p=pid,t='conteudos',item=item)
        assert '7 cliques' in get('metricas',p=pid,t='desempenho')
        get('progresso',p=pid)
        assert '6 de 6' in docs['progresso']['html']
        for tab,ext in (('relatorios','pdf'),('exportar','json'),('exportar','csv')):
            body=get(t=tab,p=pid)
            binary=base64.b64decode(re.search(r'data-name="[^"]+\.'+ext+r'"[^>]*data-file="([^"]+)"',body)[1],validate=True)
            assert proof.encode() not in binary and b'cliente@example.test' not in binary
            if ext=='pdf':assert binary.startswith(b'%PDF') and b'%%EOF' in binary
            if ext=='json':assert json.loads(binary)['projeto']['domain']=='loja.example.test'
            if ext=='csv':assert b'130;7' in binary
        pid2=post('novo',3,p=pid,site='imagine',url='segundo.example.test')['p']
        post('plano',1,pid2,p=pid2,offer='auditoria',auditoria_urls_trinta='1')
        assert '680,00' in get('audit',t='plano',p=pid2)
        assert 'Guia de planejamento' not in get(p=pid2,t='relatorios')
        deny(lambda:get(t='conteudos',item=item,p=pid2))
        deny(lambda:post('salvar',p=pid2,kind='observacao',name='Não',note='Não'))
        for i in range(30):signal(pid2,'segundo.example.test/item-'+str(i),2)
        signal(pid2,'segundo.example.test/item-30',2,False)
        signal(pid2,'segundo.example.test/item-29',2)
        assert '30 de 30' in get('lote',t='diagnostico',p=pid2)
        previous='abcdeffedcba1234'
        with g['closing'](g['openPanel24']()) as db:
            g['save24'](db,(g['O'],g['P'],'seo'),previous,0,'Versão 1',dict(c=None,rev=1,state='Rascunho'))
            db.commit()
        assert 'Revisar cadastro incompleto' in get(t='paginas',p=pid2)
        assert 'Salvar nova versão' in get(t='paginas',p=pid2,i=previous)
        clean=dict(form,p=pid2,i=previous,url='https://segundo.example.test/guia')
        assert post('edit',1,**clean)['i']==previous
        post('restore',2,p=pid2,i=previous,rev='1',allowed=False)
        post('restore',2,p=pid2,i=previous,rev='2')
        assert '8 critérios' in get(p=pid2,i=previous)
        g.update(O='empresa-teste-b')
        assert 'loja.example.test' not in get(t='exportar')
        deny(lambda:get(t='relatorios',p=pid))
        deny(lambda:get(i=key))
        deny(lambda:post('archive',4,i=key))
        deny(lambda:post('aprovar',6,item,p=pid,confirm='sim'))
        g.update(O='empresa-teste-a',P='pessoa-teste-b')
        deny(lambda:get(t='exportar',p=pid))
        assert 'loja.example.test' not in get(t='paginas')
    return docs
