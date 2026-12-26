"""Validação da consulta e do PDF. Dados sintéticos, sem rede ou sessão."""
import base64
import itertools
from types import SimpleNamespace

def exercise(g,h):
    assert g['ENV56']=='dev' and not g['PROD56']
    assert g['ORIGINS56']['portal']=='https://portal-dev.imaginecomunica.com.br'
    assert 'data-seo-checks="v2"' in h and 'id="se-findings"' in h
    assert 'id="se-portal"' in h and 'id="seo-review-dev"' in g['PAGE80']
    def send(data,app='portal',op='seoEstimateDev'):
        result,cookie=g['respond80'](SimpleNamespace(headers={}),app,dict(op=op,input=data))
        assert cookie is None
        return result
    def reject(data,app='portal',op='seoEstimateDev',status=422):
        try:send(data,app,op)
        except g['Invalid80'] as exc:
            assert exc.status==status
            return
        raise AssertionError('Entrada incompatível passou')
    selection=dict(site='externo',mode='mensal',plan='growth',extras={})
    assert send(selection)['total']==89900
    n=0
    for site in ('imagine','externo'):
        for plan,price in (('essencial',39900),('growth',89900),('autoridade',159000)):
            for p,t,c,x,custom in itertools.product((0,1),(0,1),(0,1),(0,1,3),(0,1)):
                extras=dict(paginas_duas=p,temas_dez=t,concorrentes_dois=c,conteudo_um=x,dominio_adicional=custom,projetos_complexos=custom)
                q=g['seoEstimateDev'](dict(selection,site=site,plan=plan,extras=extras))
                fee=price+p*22900+t*6900+c*14900
                assert q['fee']==fee and q['single']==22900*x and q['total']==fee+22900*x
                assert len(q['custom'])==2*custom and q['status']=='simulacao' and q['canPurchase'] is False
                assert ('terceiros' if site=='externo' else 'não concede permissão') in q['rule']
                n+=1
            for packs in (0,1,3):
                q=g['seoEstimateDev'](dict(selection,site=site,mode='auditoria',plan=plan,extras=dict(auditoria_urls_trinta=packs)))
                assert q['fee']==0 and q['total']==q['single']==49000+19000*packs
                assert str(30+30*packs)+' URLs' in q['limits'] and 'não altera nenhum site' in q['rule']
                n+=1
    for wrong in (dict(price=40),dict(write=True),dict(site='cms'),dict(plan='organic'),dict(mode='buy'),
                  dict(approval=True),dict(url='https://example.org'),dict(extras=[])):
        reject(dict(selection,**wrong))
    for extras in (dict(paginas_duas=2),dict(temas_dez=True),dict(conteudo_um=-1),dict(conteudo_um=1.2),
                   dict(conteudo_um=2**53),dict(auditoria_urls_trinta=1),dict(autorizar=1)):
        reject(dict(selection,extras=extras))
    reject(dict(selection,mode='auditoria',extras={'concorrentes_dois':1}))
    reject(selection,'comercial',status=403)
    report=dict(source='arquivo',checks=[True]*7)
    reject(report,'portal','seoReportDev',403)
    for wrong in (dict(source='wordpress'),dict(html='fixture'),dict(checks=[0]*7),dict(checks=[True]*6),dict(url='https://example.org')):
        reject(dict(report,**wrong),'comercial','seoReportDev')
    pdf=send(report,'comercial','seoReportDev')
    doc=base64.b64decode(pdf['document'],validate=True)
    assert pdf['status']=='preliminar' and doc.startswith(b'%PDF-') and b'%%EOF' in doc[-24:]
    for flag,value in [('ENV56','qa'),('PROD56',True)]:
        orig=g[flag]
        try:
            g[flag]=value
            reject(selection,status=404)
            reject(report,'comercial','seoReportDev',404)
        finally:g[flag]=orig
    assert n==306
    examples=[]
    for sample in (selection,dict(selection,plan='essencial',extras={'conteudo_um':1,'paginas_duas':1,'dominio_adicional':1}),
                   dict(selection,plan='autoridade',site='imagine'),
                   dict(selection,mode='auditoria',extras={'auditoria_urls_trinta':1})):
        examples.append([sample,send(sample)])
    return dict(page=h,portal=g['PAGE80'].replace('@@N@@','check'),pdf=pdf,quotes=examples,combinations=n)
