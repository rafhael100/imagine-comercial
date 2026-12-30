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
        proof=g['digest']('area24-sites'+cookie)
        base=g['ORIGIN']['sites']
        def call(q='',b=None,host=base):
            return g['area24'](service,'sites','painel',b is None,host,g['AUTH']+'='+cookie,
                               '' if b is None else urlencode(b),q)
        def get(name='',**q):
            h,n,c=call(urlencode(q))
            assert n and c is None and 'data-sites-client="4"' in h and 'Sair' in h
            assert 'cliente@example.test' in h and 'img alt="" src="data:image/webp' in h
            if name:docs[name]={'html':h,'nonce':n}
            return h
        def deny(fn):
            try:fn()
            except (PermissionError,KeyError):return
            raise AssertionError('Ação indevida aceita')
        def post(op,v=0,id='',allowed=True,**fields):
            h,mode,cc=call('',dict(proof=proof,op=op,v=v,id=id,p=id,**fields))
            if not allowed:
                assert mode!='redirect' and 'role="alert"' in h
                return
            assert mode=='redirect' and not cc
            return {k:x[0] for k,x in parse_qs(h.partition('?')[2]).items()}
        assert 'Como será' in get('vazio')
        for t in g['SitesClienteDev'].names:get('base-'+t,t=t)
        deny(lambda:call('',dict(proof='bad',op='novo')))
        deny(lambda:call('',dict(proof=proof,op='novo'),'https://example.invalid'))
        deny(lambda:call('t=paginas&t=marca'))
        brief=dict(kind='Site completo',name='Ateliê Ipê',goal='Receber orçamentos',offer='Móveis sob medida',
                   region='Fortaleza',brief='Pessoas reformando a casa',domain='atelie.example.test',
                   priv_owner='Ateliê Ipê',priv_email='dados@atelie.example.test',priv_use='Leitura sem coleta',
                   priv_keep='Não armazena dados',priv_share='Sem compartilhamento',priv_mode='essenciais')
        for val in ('http://teste.example','https://x@y.test','::','localhost','a.test/caminho'):
            post('novo',allowed=False,**{**brief,'domain':val})
        pid=post('novo',**brief)['p']
        get('novo',p=pid,t='marca')
        deny(lambda:post('ok',1,pid,confirm='sim'))
        deny(lambda:post('publicar',1,pid))
        deny(lambda:post('dns',1,pid))
        post('review',1,pid,allowed=False,preview='sim')
        brand=dict(brand='Ateliê Ipê',tone='Direto e acolhedor',color='#C47534')
        post('marca',1,pid,**brand)
        post('marca',1,pid,allowed=False,**brand)
        post('material',2,pid,allowed=False,asset='Marca',url='https://static.example.test/logo.png')
        post('material',2,pid,rights='sim',asset='Marca',url='https://static.example.test/logo.png')
        page=dict(title='Início',headline='Sua casa com a sua identidade',copy='Projetamos móveis sob medida para ambientes que fazem parte da sua rotina.',
                  benefits='Madeira de origem controlada\nProjeto em 3D\nMontagem no local',cta='Agendar uma conversa',url='https://atelie.example.test/contato')
        for url in ('http://x.test','javascript:alert(1)','https://u:pass@x.test','https://127.0.0.1'):
            post('pagina',3,pid,pos=0,allowed=False,**{**page,'url':url})
        post('pagina',3,pid,pos=0,**page)
        search=dict(term='Móveis sob medida',meta='Móveis sob medida em Fortaleza | Ateliê Ipê',description='Conheça projetos de móveis sob medida. Veja como planejar cada ambiente da sua casa com o Ateliê Ipê.')
        post('busca',4,pid,pos=0,**search)
        post('pagina',5,pid,pos=1,**{**page,'title':'Cozinhas','slug':'cozinhas'})
        post('pagina',6,pid,pos=2,allowed=False,slug='cozinhas',**page)
        post('pagina',6,pid,pos=2,slug='salas',**{**page,'title':'Salas'})
        post('mover',7,pid,pos=2,dir=-1)
        h=get('mapa',t='paginas',page=1)
        assert h.index('Salas')<h.index('Cozinhas')
        post('remover',8,pid,pos=2,confirm='sim')
        post('busca',9,pid,pos=1,**search)
        get('andamento',t='inicio')
        post('review',10,pid,preview='sim')
        assert 'Baixar página 1 em HTML' not in get(t='arquivos')
        post('ok',11,pid,allowed=False)
        get('revisao',t='revisao')
        post('fix',11,pid,reason='Destacar a montagem no local')
        get('ajuste',t='inicio')
        deny(lambda:post('review',12,pid,preview='sim'))
        post('pagina',12,pid,pos=0,**{**page,'extra':'Montagem no local. <script>alert(0)</script>'})
        assert 'Montagem no local. &lt;script&gt;' in get('comparar',t='versoes',rev=10)
        get('limpa',t='previa',page=1)
        post('review',13,pid,preview='sim')
        post('ok',14,pid,confirm='sim')
        for t in g['SitesClienteDev'].names:get('ativo-'+t,t=t)
        h=get(t='arquivos')
        blobs=[base64.b64decode(x) for x in re.findall('data-file="([^"]+)"',h)]
        assert len(blobs)==4 and blobs[0].startswith(b'%PDF-') and json.loads(blobs[1])['versao']==11
        for f in blobs[2:]:
            assert 'Política de Privacidade'.encode() in f and 'Preferências de cookies'.encode() in f
            assert all(b not in f for b in (b'<script',b'<form',b'<style',b'cliente@example',proof.encode()))
        post('check',15,pid,allowed=False,domain_ok='sim')
        post('check',15,pid,domain_ok='sim',content_ok='sim',privacy_ok='sim')
        assert '7 de 7' in get('pronto',t='inicio')
        post('ticket',16,pid,topic='Horários',detail='Revisar o rodapé')
        get('pedidos',t='manutencao')
        post('fechar',17,pid,pos=0)
        post('reabrir',18,pid,pos=0)
        assert '7 de 7' in get(t='inicio')
        post('restore',19,pid,rev=10,confirm='sim')
        assert 'Rascunho' in get(t='inicio') and 'Baixar página 1 em HTML' not in get(t='arquivos')
        post('archive',20,pid)
        deny(lambda:post('ticket',21,pid,topic='x',detail='y'))
        get('arquivo',t='projetos',archive=1)
        post('archive',21,pid)
        for field in ('O','P'):
            old=g[field]
            g[field]='outra-pessoa'
            assert 'Ateliê' not in get(t='inicio')
            deny(lambda:get(t='versoes',p=pid,rev=1))
            deny(lambda:post('archive',22,pid))
            g[field]=old
        for kind in ('Onepage','Landing page'):
            x=post('novo',**{**brief,'kind':kind,'name':'Teste '+kind})['p']
            post('marca',1,x,**brand)
            post('pagina',2,x,pos=0,**page)
            post('pagina',3,x,pos=1,allowed=False,slug='x',**page)
            post('busca',3,x,pos=0,form='Nome,Email',**search)
            assert ('Formulário ilustrativo' in get('previa-'+kind,p=x,t='previa'))==(kind=='Landing page')
        legacy='abcdef1234567890'
        with g['openPanel24']() as db:
            g['save24'](db,(g['O'],g['P'],'sites'),legacy,0,'Legado',dict(state='Aprovado',rev=1,c=dict(**page,kind='Onepage',name='Antigo',color='#333333',brief='Teste')))
        assert 'Sua casa' in get('legado',i=legacy)
        assert 'Baixar página 1 em HTML' not in get(t='arquivos',p=legacy)
        assert 'Privacidade pendente' in get(t='entrega',p=legacy)
        assert 'Antigo' in get(i=legacy,edit='1')
        assert 'data-seo-client="3"' in g['area24'](service,'seo','painel',True,g['ORIGIN']['seo'],g['AUTH']+'='+cookie,'','')[0]
    return docs
