"""Leitura anônima e consultas sintéticas, incluindo o adaptador HTTP da Conta."""
import base64
import json
import subprocess

def public(local=False):
    sales='https://comercial-dev.imaginecomunica.com.br'
    portal='https://portal-dev.imaginecomunica.com.br'
    def fetch(host,path,op=None,model=None):
        assert host in (sales,portal)
        args=['curl','-qfsS','--max-time','12','--max-filesize','5000000','--noproxy','*']
        if local:args+=['--resolve',host[8:]+':443:127.0.0.1']
        if op:
            assert op in ('seoReportDev','seoEstimateDev') and path=='/contratar/api'
            args+=['-H','Content-Type: application/json','-H','Origin: '+host,
                   '--data-binary',json.dumps({'op':op,'input':model})]
        value=subprocess.check_output(args+[host+path],timeout=14)
        return json.loads(value) if op else value.decode()
    page=fetch(sales,'/servicos/seo/')
    template=fetch(portal,'/contratar/')
    if 'data-seo-checks="v2"' not in page or 'id="seo-review-dev"' not in template:
        raise RuntimeError('Conferir versões do Portal e Comercial')
    report=fetch(sales,'/contratar/api','seoReportDev',dict(source='arquivo',checks=[True]*7))
    pdf=base64.b64decode(report['document'],validate=True)
    if report['status']!='preliminar' or not pdf.startswith(b'%PDF-') or b'%%EOF' not in pdf[-24:]:
        raise RuntimeError('PDF incompleto')
    selection=dict(site='externo',mode='mensal',plan='growth',extras={})
    quotes=[]
    for sample,fee,single in (
        (selection,89900,0),
        (dict(selection,plan='essencial',extras={'conteudo_um':1,'paginas_duas':1,'dominio_adicional':1}),62800,22900),
        (dict(selection,plan='autoridade',site='imagine'),159000,0),
        (dict(selection,mode='auditoria',extras={'auditoria_urls_trinta':1}),0,68000)):
        z=fetch(portal,'/contratar/api','seoEstimateDev',sample)
        if (z['fee'],z['single'],z['total'])!=(fee,single,fee+single) or z['status']!='simulacao' or z['canPurchase'] is not False:
            raise RuntimeError('Consulta divergente')
        quotes.append([sample,z])
    return dict(page=page,portal=template,pdf=report,quotes=quotes)
