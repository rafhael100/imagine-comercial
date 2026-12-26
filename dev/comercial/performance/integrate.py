"""Adapta o renderizador ativo do Comercial Dev. Não executa o serviço."""
import ast
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def once(src, old, new):
    if src.count(old) != 1:
        raise ValueError('Base do Comercial divergente em ' + old[:42])
    return src.replace(old, new)


def integrate(raw):
    src = raw.decode('utf-8')
    if 'PERF839 =' in src or 'SOCIAL838 =' not in src:
        raise ValueError('Exige a vitrine #838 sem a #839 aplicada')
    def read(path):
        return (HERE / path).read_text(encoding='utf-8')
    data = json.loads(read('catalog.json'))
    # Ambos os leitores públicos recebem uma projeção. O carrinho do Portal
    # continua consultando catalog80() e a versão do pedido original.
    for var in ('cat', 'c'):
        key = '    '+var+'=social_catalog838(catalog80())'
        src = once(src, key, '    '+var+'=perf_catalog839(social_catalog838(catalog80()))')
    for name, args, statement in (
        ('price81', 'k,cat', "return 'Gestão a partir de <strong>'+money81(PERF839['plans'][0]['floor'])+'</strong> / mês por plataforma'"),
        ('extras81', 'k,cat', "return perf_terms839()"),
        ('product81', 'k,cat', "return perf_page839()")
    ):
        key = f'def {name}({args}):'
        src = once(src, key, key+"\n    if k=='performance' and cat[k].get('perf_version'):"+statement)
    src = once(src, '        h+=f\'\'\'<a class="row" href="{path81(k)}">',
        """        if ad and p.get('perf_version'):
            upfront=money81(PERF839['activation'])+' por plataforma'
            after='A partir de '+money81(PERF839['plans'][0]['floor'])+' ou 20% da mídia, o maior por plataforma'
        h+=f\'\'\'<a class="row" href="{path81(k)}">""")
    src = once(src, "body=form81('performance',cat)+faq81(OFFERS81['performance']['qa'])",
               "body=perf_page839(True) if cat['performance'].get('perf_version') else form81('performance',cat)+faq81(OFFERS81['performance']['qa'])")
    src = once(src, "    script=JS81.replace('@@CAT@@',", """    is_perf839=cat['performance'].get('perf_version') and (product=='performance' or path=='calculadora-de-anuncios')
    shared839=JS81
    if cat['performance'].get('perf_version'):
        shared839=shared839.replace('Math.max(17000,Math.round(val[c]/5))','Math.max(product.floor,Math.round(val[c]/5))')
    script=shared839.replace('@@CAT@@',""")
    for lang in ('CSS', 'JS'):
        key = '{SOCIAL_'+lang+'838 if is_social838 else ""}'
        src = once(src,key,key+'{PERF_'+lang+'839 if is_perf839 else ""}')
    src = once(src, "{'Escolha como contratar.' if product", "{'Planeje sua campanha.' if is_perf839 else 'Escolha como contratar.' if product")
    src = once(src, "{a81('#planos','Ver planos e valores') if product", "{a81('/contato/','Falar com a Imagine') if is_perf839 else a81('#planos','Ver planos e valores') if product")
    line, = (s for s in src.splitlines() if s.startswith('SOCIAL_GUIDE838 = '))
    guide = ast.literal_eval(line.partition('=')[2])
    guide = once(guide, "key==='social'?'Ver planos e simular", "['social','performance'].includes(key)?'Ver planos e simular")
    guide = once(guide, "if(key==='pay'&&cat&&last==='social'){", """if(key==='pay'&&cat&&last==='performance'){
 title='O que pago no Imagine Performance?';
 answer=cat.performance.extra+' A gestão é apurada após o mês, com o gasto real comprovado. Produção à parte.';
 choices=[['Montar uma simulação',cat.performance.url+'#simulador'],more];
 }else if(key==='pay'&&cat&&last==='social'){""")
    guide = once(guide, "if(key==='start'&&here)key=here;",
                 "if(key==='start'&&document.querySelector('[data-performance]'))key='performance';else if(key==='start'&&here)key=here;")
    src = once(src, "    js=SOCIAL_GUIDE838.replace", "    js=PERF_GUIDE839.replace")
    injected = '\n'.join(['PERF839 = '+repr(data), 'PERF_CSS839 = '+repr(read('performance.css')),
                          'PERF_JS839 = '+repr('\n;'+read('performance.js')),
                          'PERF_GUIDE839 = '+repr(guide), read('view.py'), ''])
    src = once(src, 'def basepage89(path,nonce):', injected+'def basepage89(path,nonce):')
    compile(src, 'comercial-dev.py', 'exec')
    return src.encode('utf-8')
