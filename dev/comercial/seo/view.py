"""Componentes da vitrine. Apenas o catálogo público chega ao navegador."""
from html import escape
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
SECTIONS = [('recursos','Benefícios'),('como-funciona','Como funciona'),('modalidades','Modalidades'),
            ('planos','Planos'),('para-quem','Tipos de site'),('auditoria','Auditoria'),
            ('adicionais','Adicionais'),('simulador','Simulador'),('integracoes','Integrações'),('duvidas','Dúvidas')]


def amount(cents):
    assert type(cents) is int and cents >= 0 and cents % 100 == 0
    return 'R$ ' + format(cents//100, ',').replace(',', '.')


def plan(k, p):
    featured = k == 'growth'
    category, short = {
        'essencial': ('01 / Fundamentos de SEO','Para estruturar sua presença nas buscas.'),
        'growth': ('02 / Crescimento orgânico','Para ampliar as páginas e publicar com frequência.'),
        'autoridade': ('03 / Mais profundidade','Para mercados competitivos e conteúdo recorrente.'),
    }[k]
    price = amount(p['mensalidade_centavos'])[3:]
    n = p['conteudos_mes']
    benefits = ['1 domínio e auditoria técnica inicial', 'Monitoramento de indexação',
                f'{n} conteúdos SEO por mês' if n else 'Sem produção de novos artigos',
                'SEO local '+p['local'].lower()+' quando aplicável',
                f"Análise de até {p['concorrentes']} concorrentes" if n else 'Análise básica da concorrência',
                'GEO/AEO e visibilidade em IA '+p['ia'].lower() if n else 'Verificação técnica mensal',
                'Relatório mensal em PDF', 'Faísca, IA e ferramentas incluídos']
    badge = '<span class="se-pill">Plano em destaque</span>' if featured else ''
    return f"""
<article class="se-plan{' se-featured' if featured else ''}" aria-label="Imagine SEO {p['nome']}">
 <span class="se-number">{category.upper()}</span>
 <div class="se-plan-title"><h3>{p['nome']}</h3>{badge}</div><p class="se-desc">{short}</p>
 <div class="se-money"><span>R$ </span><b>{price}</b><small>/mês</small></div>
 <div class="se-plan-metrics"><div><b>{p['paginas_mes']}</b><span>páginas trabalhadas / mês</span></div>
 <div><b>{p['temas']}</b><span>temas monitorados</span></div></div>
 <span class="se-inc">O QUE VOCÊ RECEBE</span>
 <ul>{''.join('<li>'+b+'</li>' for b in benefits)}</ul>
 <button type="button" class="se-btn se-{'orange' if featured else 'outline'}" data-se-plan="{k}">Simular {p['nome']} ↗</button>
</article>"""


def comparison(plans):
    names = [p['nome'] for p in plans]
    rows = [('Mensalidade', lambda p:amount(p['mensalidade_centavos'])),
            ('Domínios', 'dominios'),('Temas monitorados','temas'),('Páginas por mês','paginas_mes'),
            ('Novos conteúdos por mês','conteudos_mes'),('Auditoria inicial',lambda p:'Primeiro ciclo'),
            ('SEO local','local'),('Concorrentes por mês',lambda p:'Análise básica' if p['concorrentes']=='basico' else 'Até '+str(p['concorrentes'])),
            ('GEO e AEO',lambda p:'Incluídos' if p['geo_aeo'] else 'Não incluídos'),
            ('Visibilidade em IA','ia'),('Verificação técnica e de temas','tecnica'),
            ('Indexação',lambda p:'Monitorada'),('Relatório PDF',lambda p:'Mensal'),
            ('Revisão por página ou conteúdo',lambda p:'1 rodada'),
            ('Otimização direta',lambda p:'Só Imagine integrado e autorizado')]
    s = '<thead><tr><th scope="col">Recurso</th>'+''.join(f'<th scope="col">{n}</th>' for n in names)+'</tr></thead><tbody>'
    for label,f in rows:
        s+=f'<tr><th scope="row">{label}</th>'
        for name,p in zip(names,plans):
            s+=f'<td data-label="{name}">{f(p) if callable(f) else p[f]}</td>'
        s+='</tr>\n'
    return s+'</tbody>'


def render(data):
    plans = data['planos']
    audit = data['auditoria_avulsa']
    addons = data['adicionais']
    cards, monthly = [], []
    detail = {
        'paginas_duas':'Trabalhe mais duas páginas por mês, conforme o tipo de site.',
        'conteudo_um':'Inclua um texto além da produção prevista no mês.',
        'temas_dez':'Monitore mais dez temas de pesquisa a cada mês.',
        'concorrentes_dois':'Acompanhe outras duas empresas do seu mercado.',
        'auditoria_urls_trinta':'Amplie o diagnóstico em 30 URLs no mesmo domínio, sem implementação.'}
    for key, desc in detail.items():
        a = addons[key]
        fee = amount(a['preco_centavos'])
        rec = a['recorrencia']=='mensal'
        unit = '/mês' if rec else 'por conteúdo' if key=='conteudo_um' else 'por bloco'
        label = 'Recorrente' if rec else 'Conteúdo avulso' if key=='conteudo_um' else 'Auditoria avulsa'
        cards.append(f"""<article class="se-add"><span class="se-tag">{label}</span>
<h3>{a['nome']}</h3><p>{desc}</p><div class="se-amount">{fee} <small>{unit}</small></div>
<button type="button" class="se-btn se-outline se-small" data-se-extra="{key}" aria-label="Adicionar à simulação · {a['nome']}">Adicionar à simulação ↗</button></article>""")
        if rec:
            monthly.append(f'<label class="se-checkline"><input type="checkbox" name="{key}">{a["nome"]}<strong>+ {fee}/mês</strong></label>')
    cards.append("""<article class="se-add"><span class="se-tag">Sob proposta</span>
<h3>Domínio ou projeto especial</h3><p>Outro domínio exige plano e contrato independentes. Projetos complexos, migrações e acessos restritos pedem avaliação individual.</p>
<div class="se-amount">Sob orçamento</div><button class="se-btn se-outline se-small" type="button" data-se-extra="projetos_complexos">Simular projeto especial ↗</button></article>""")
    links=''.join(f'<a href="#{id_}">{name}</a>' for id_,name in SECTIONS)
    start=f"""<div id="seo-v1" data-seo="comercial-v1">
<nav class="se-nav-wrap" aria-label="Nesta página do Imagine SEO">
<div class="se-container"><button type="button" id="se-menu" aria-expanded="false" aria-controls="se-links">Nesta página <span>☰</span></button>
<div class="se-nav-inner" id="se-links">{links}</div></div></nav>"""
    values=dict(plans=''.join(plan(k,p) for k,p in plans.items()),table=comparison(list(plans.values())),
        extras='\n'.join(cards),monthly='\n'.join(monthly),audit=amount(audit['preco_unico_centavos']),
        urls=audit['urls'],themes=audit['temas'],rivals=audit['concorrentes'],days=audit['prazo_dias_uteis'],
        block=amount(addons['auditoria_urls_trinta']['preco_centavos']),article=amount(addons['conteudo_um']['preco_centavos']),
        options=''.join(f"""<option value="{k}"{' selected' if k=='growth' else ''}>{p['nome']} · {amount(p['mensalidade_centavos'])}/mês</option>""" for k,p in plans.items()))
    body='\n'.join((ROOT/(part+'.html')).read_text() for part in ('banner','beneficios','escopo','simulador','perguntas'))
    body=re.sub(r'\{\{([a-z]+)\}\}',lambda m:str(values[m[1]]),body)
    if '{{' in body or re.search(r'<(script|style|html|form|iframe)\b|\son\w+=|\sstyle=',body,re.I):
        raise ValueError('Fragmento de produto inválido')
    return start+body+'</div>'
