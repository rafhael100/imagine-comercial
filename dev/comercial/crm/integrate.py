"""Adaptação exclusiva da rota do CRM no renderizador compartilhado da Conta Dev."""
import json
from pathlib import Path
from html import escape as esc

HERE = Path(__file__).resolve().parent
SECTIONS = {
    'inicio': 'Imagine CRM', 'recursos': 'Recursos', 'origem-leads': 'Origem',
    'agentes-ia': 'Agentes de IA', 'automacoes': 'Jornadas', 'como-funciona': 'Como funciona',
    'planos': 'Planos', 'adicionais': 'Adicionais', 'simulador': 'Simulador',
    'integracoes': 'Integrações', 'duvidas': 'Dúvidas',
}


def card(i, p):
    focus = i == 2
    label = '<span class="pill">Recomendado</span>' if focus else ''
    facts = ''.join(f'<span><i aria-hidden="true">✓</i> {esc(f)}</span>' for f in p['benefits'])
    return f"""<article class="plan{' featured' if focus else ''}" data-plan-card="{i}">
    {label}<h3>{esc(p['name'])}</h3><p class="about">{esc(p['about'])}</p>
    <div class="price">R$ {p['price']} <small>/mês</small></div>
    <div class="price-under">{p['users']} {'usuário incluído' if not i else 'usuários incluídos'}</div>
    <hr><div class="facts">{facts}</div><div class="actions-bottom">
    <button class="btn {'primary' if focus else 'outline'}" data-choose="{i}" type="button">Simular {esc(p['name'])} ↗</button>
    <a class="ci-jump" href="#automacoes">Explorar jornadas ↗</a></div></article>"""


def row(f):
    title = esc(f['title'])
    cols = ''.join(f'<td>{esc(v)}</td>' for v in f['values'])
    return f"""<tr class="compare-feature" data-group="{f['group']}" data-label="{title.lower()}">
    <th scope="row"><span class="feature-name">{title}<button aria-label="Explicar {title}" class="help-info"
    data-help="{esc(f['key'])}" type="button">!</button></span></th>{cols}</tr>"""


def components():
    data = json.loads((HERE/'catalog.json').read_text())
    features = data.pop('features')
    if len(features) != 51 or {f['key'] for f in features} != set(data['details']):
        raise ValueError('Compare as explicações com a matriz comercial')
    links = ''.join(f'<a href="#{key}">{label}</a>' for key, label in SECTIONS.items())
    page = '<div id="crm677" data-crm="crm-677-v06"><nav aria-label="Seções do Imagine CRM" class="ci-nav">'+links+'</nav>'
    for key in SECTIONS:
        if key in ('recursos', 'duvidas'):
            page += '<span id="'+('entrega' if key=='recursos' else 'perguntas')+'"></span>'
        page += (HERE/(key+'.html')).read_text()
    page = page.replace('@@cards@@', ''.join(card(i, p) for i,p in enumerate(data['plans'])))
    for i in range(7):
        page = page.replace(f'@@group{i}@@', ''.join(row(f) for f in features if f['group']==str(i)))
    page += '</div>'
    js = (HERE/'crm.js').read_text().replace('/*CATALOGO*/null', json.dumps(data, ensure_ascii=False).replace('<','\\u003c'))
    css = (HERE/'crm.css').read_text()
    if any(x in page for x in ('@@','<script','<html','<style','<form')) or '</script' in js or '</style' in css:
        raise ValueError('Fragmento inválido')
    return page, js, css


def integrate(raw):
    src = raw.decode('utf-8')
    if 'CRM677_PAGE =' in src or 'PERF839 =' not in src:
        raise ValueError('Exige Performance #839 sem esta revisão')
    page, js, css = components()
    def once(old,new):
        nonlocal src
        if src.count(old)!=1:
            raise ValueError('Base divergente em '+old[:34])
        src=src.replace(old,new)
    key = 'def product81(k,cat):'
    once(key, key+"""
    if k=='crm' and not PROD56 and ENV56=='dev':
        legacy=form81(k,cat).replace('id="planos"','id="condicoes-atuais"')
        return CRM677_PAGE+'<details class="shell ci-legacy"><summary>Consultar o catálogo vigente de homologação</summary><p>O pedido de teste abaixo usa as condições anteriores. Os planos e adicionais simulados acima não são transferidos para o carrinho.</p>'+legacy+'</details>'
""")
    for kind,content in [('CSS',css),('JS','\n;'+js)]:
        key='{PERF_'+kind+'839 if is_perf839 else ""}'
        once(key,key+'{CRM677_'+kind+' if product=="crm" and ENV56=="dev" and not PROD56 else ""}')
    key='def basepage89(path,nonce):'
    once(key,'CRM677_PAGE = '+repr(page)+'\nCRM677_CSS = '+repr(css)+'\nCRM677_JS = '+repr('\n;'+js)+'\n'+key)
    compile(src,'crm-dev.py','exec')
    return src.encode()
