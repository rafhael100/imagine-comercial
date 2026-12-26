"""Adaptação incremental ao renderizador R81/R89 da Conta Dev. Sem I/O de rede."""
import ast
import json
from pathlib import Path
from layout import render

HERE = Path(__file__).resolve().parent
ROUTE = '/servicos/imagine-whatsapp/'


def components():
    data = json.loads((HERE/'catalog.json').read_text())
    page = render(data, (HERE/'central.html').read_text())
    js = (HERE/'whatsapp.js').read_text()
    css = (HERE/'whatsapp.css').read_text()
    assert js.count('/*CATALOG837*/null') == 1
    js = js.replace('/*CATALOG837*/null', json.dumps(data, ensure_ascii=False).replace('<', '\\u003c'))
    if any(tag in page.lower() for tag in ('<script', '<style', '<form', '<html', '<iframe')) or '</script' in js or '</style' in css:
        raise ValueError('Formato inesperado para o produto')
    return page, css, '\n;'+js


def once(text, old, new):
    if text.count(old) != 1:
        raise ValueError('Conferir a base em '+old[:46])
    return text.replace(old, new)


def integrate(raw):
    src = raw.decode()
    if 'WA837_PAGE =' in src or 'CRM677_PAGE =' not in src:
        raise ValueError('Exige a instalação de CRM #677 sem WhatsApp #837')
    page, css, js = components()
    # Mesmo ponto de extensão do Social e Performance. Mantém JS81, a Conta,
    # o carrinho e catalog80 intactos. Simular não cria um pedido de R$ 199.
    key = 'def product81(k,cat):'
    src = once(src,key,key+"""
    if k=='whatsapp' and ENV56=='dev' and not PROD56:
        return WA837_PAGE.replace('@@CRM@@',path81('crm')).replace('@@AGENTS@@',path81('agents'))
""")
    for lang in ('CSS','JS'):
        key = '{CRM677_'+lang+' if product=="crm" and ENV56=="dev" and not PROD56 else ""}'
        src = once(src,key,key+key.replace('CRM677_', 'WA837_').replace('"crm"', '"whatsapp"'))
    # CTA inferior do Comercial. Mantém os demais produtos como estavam.
    test = 'product=="whatsapp" and ENV56=="dev" and not PROD56'
    for key,expr in [("{'Planeje sua campanha.' if is_perf839", "'Quer comparar as opções?'"),
                     ("{a81('/contato/','Falar com a Imagine') if is_perf839", "a81('#simulador','Montar meu plano')")]:
        src = once(src,key,'{'+expr+' if '+test+' else '+key[1:])
    # Somente a cópia pública do Faísca desta rota recebe os valores novos.
    line, = [l for l in src.splitlines() if l.startswith('PERF_GUIDE839 = ')]
    guide = ast.literal_eval(line.split('=',1)[1].strip())
    guide = once(guide, "['social','performance'].includes(key)", "['social','performance','whatsapp'].includes(key)")
    key = "if(key==='pay'&&cat&&last==='performance'){"
    guide = once(guide,key,"""if(key==='pay'&&cat&&last==='whatsapp'){
 title='Como funciona o primeiro pagamento?';
 answer=cat.whatsapp.extra+' O simulador separa mensalidade, implementação e serviços em avaliação.';
 choices=[['Montar uma simulação',cat.whatsapp.url+'#simulador'],more];
 }else """+key)
    key = "    js=PERF_GUIDE839.replace('@@PUBLIC@@',"
    src = once(src,key,"""    wa837 = path.strip('/')=='servicos/imagine-whatsapp' and ENV56=='dev' and not PROD56
    if wa837:
        cat['whatsapp'].update(price=WA837_PRICE, extra=WA837_TERMS, description='Central de atendimento em equipe, chatbot, memória local e campanhas.')
    js=(WA837_GUIDE if wa837 else PERF_GUIDE839).replace('@@PUBLIC@@',""")
    catalog = json.loads((HERE/'catalog.json').read_text())
    amounts = [money837(p['fee']) for p in catalog['plans']]
    terms = 'Planos de '+', '.join(amounts[:-1])+' e '+amounts[-1]+'/mês. Implementação única de '+money837(catalog['implementation'])+'. Tarifas da Meta à parte.'
    values = {'PAGE':page,'CSS':css,'JS':js,'GUIDE':guide,'PRICE':'A partir de '+amounts[0]+'/mês','TERMS':terms}
    key = 'def basepage89(path,nonce):'
    src = once(src,key, ''.join('WA837_'+k+' = '+repr(v)+'\n' for k,v in values.items())+key)
    compile(src,'comercial-dev.py','exec')
    return src.encode()


def money837(cents):
    return 'R$ '+f'{cents//100:,}'.replace(',','.')
