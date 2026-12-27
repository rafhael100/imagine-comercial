"""Adapta somente os leitores públicos R81 e R89. catalog80 e o Portal permanecem intactos."""
import ast
import json
from view import ROOT, amount, render


def once(s, old, new):
    if s.count(old)!=1:
        raise ValueError('Revisar ponto de integração '+old[:46])
    return s.replace(old,new,1)


def components():
    data=json.loads((ROOT/'catalog.json').read_text())
    css=(ROOT/'seo.css').read_text()
    js=once((ROOT/'seo.js').read_text(),'/*SEO_DATA*/null',json.dumps(data,ensure_ascii=False).replace('<','\\u003c'))
    if '</style' in css.lower() or '</script' in js.lower() or 'orcamentos_internos' in js:
        raise ValueError('Recurso inadequado para a página')
    return data,render(data),css,'\n;'+js


def public(data):
    plans=data['planos']
    a=data['auditoria_avulsa']
    audit=amount(a['preco_unico_centavos'])
    help_={}
    for k,p in plans.items():
        rival=p['concorrentes']
        extra='Concorrência básica, sem artigos novos.' if rival=='basico' else (
            f"{p['conteudos_mes']} conteúdos mensais, até {rival} concorrentes e GEO/AEO com visibilidade em IA {p['ia'].lower()}.")
        help_[k]=[p['nome']+' · '+amount(p['mensalidade_centavos'])+'/mês',
                  f"Um domínio, {p['temas']} temas, {p['paginas_mes']} páginas por mês. {extra} Inclui auditoria inicial e relatório mensal em PDF."]
    help_['auditoria']=['Auditoria Avulsa · '+audit+' uma vez',
        f"Um domínio, até {a['urls']} URLs, {a['temas']} temas e {a['concorrentes']} concorrentes. PDF em até {a['prazo_dias_uteis']} dias úteis após pagamento e URL válida. Sem implementação em nenhum site."]
    extras=' '.join(v['nome']+' por '+amount(v['preco_centavos'])+('/mês.' if v['recorrencia']=='mensal' else ' por unidade.')
                    for v in data['adicionais'].values() if 'preco_centavos' in v)
    return dict(choices={k:[p['nome'],p['mensalidade_centavos']] for k,p in plans.items()},
                terms='Sem taxa obrigatória de implantação. Auditoria avulsa de '+audit+' em pagamento único, sem implementação.',
                description='Gestão para um domínio, com auditoria inicial, monitoramento e relatório mensal. Sites externos recebem orientações sem edição.',
                help=help_,addons=extras)


def extend(guide):
    block=(ROOT/'guide.js').read_text()
    if '</script' in block.lower():raise ValueError('Guia inválido')
    key=' story.replaceChildren();'
    guide=once(guide,key,' '+block+'\n'+key)
    key=' go(k)\n'
    guide=once(guide,key,r""" if(by('seo-v1')){
   if(/extern|terceir|wordpress|editar|alterar|instal|publicar|escrit|plugin|cms|permiss/.test(t)) k='seo-scope';
   else if(/google|conectar|analytics|search console/.test(t)) k='seo-google';
   else if(/adicion|extra|excedent/.test(t)) k='seo-extras';
   else if(/auditoria|avulsa|diagnostico/.test(t)) k='seo-auditoria';
   else if(/essencial|growth|autoridade/.test(t)) k='seo-'+t.match(/essencial|growth|autoridade/)[0];
   else if(/pre.avali|avaliar|url/.test(t)) k='seo-set-url';
   else if(/escolher|recomenda|qual plano/.test(t)) k='seo-choice';
   else if(/seo|planos|preco|valor|\bgeo\b|\baeo\b/.test(t)&&k!=='pay') k='seo';
 }
"""+key)
    return once(guide,'function close(){',"""if(by('seo-v1')){
 const label=by('launch84').querySelector('b');
 if(label)label.textContent='Faísca';
}
if(by('seo-v1'))document.addEventListener('seo:guide',e=>{
 if(['seo-choice','seo-check'].includes(e.detail)&&!chat.hidden)go(e.detail)
});
function close(){""")


def integrate(raw):
    src=raw.decode()
    if 'SEO_V1 =' in src or 'WA837_PAGE =' not in src:raise ValueError('Revisar a versão Dev')
    data,page,css,js=components()
    def sub(key,change):
        nonlocal src
        src=once(src,key,change)
    for var in ('cat','c'):
        key='    '+var+'=perf_catalog839(social_catalog838(catalog80()))'
        sub(key,key.replace('=perf','=seoCatalogV1(perf')+')')
    key='def extras81(k,cat):'
    sub(key,key+"""\n    if k=='seo' and cat[k].get('seo_v1'):return SEO_V1['terms']""")
    key='def product81(k,cat):'
    sub(key,key+"""\n    if k=='seo' and ENV56=='dev' and not PROD56:return SEO_PAGE_V1""")
    condition='product=="seo" and ENV56=="dev" and not PROD56'
    for name in ('CSS','JS'):
        key='{WA837_'+name+' if product=="whatsapp" and ENV56=="dev" and not PROD56 else ""}'
        sub(key,key+'{SEO_'+name+'_V1 if '+condition+' else ""}')
    for key,expr in [("{'Quer comparar as opções?' if product", "'Pronto para escolher seu plano de SEO?'"),
                     ("{a81('#simulador','Montar meu plano') if product","a81('#simulador','Simular contratação')")]:
        sub(key,'{'+expr+' if '+condition+' else '+key[1:])
    key="    js=(WA837_GUIDE if wa837 else PERF_GUIDE839).replace('@@PUBLIC@@',"
    sub(key,"""    if c['seo'].get('seo_v1'):
        cat['seo'].update(name='Imagine SEO',help=SEO_V1['help'],addons=SEO_V1['addons'],plans=[v[0] for v in SEO_V1['help'].values()][:3])
    js=(SEO_WA_V1 if wa837 else SEO_GUIDE_V1).replace('@@PUBLIC@@',""")
    def guide(name):
        line,=[l for l in src.splitlines() if l.startswith(name+' = ')]
        return extend(ast.literal_eval(line.partition('=')[2].strip()))
    assets={'SEO_V1':public(data),'SEO_PAGE_V1':page,'SEO_CSS_V1':css,'SEO_JS_V1':js,
            'SEO_GUIDE_V1':guide('PERF_GUIDE839'),'SEO_WA_V1':guide('WA837_GUIDE')}
    code=''.join(k+' = '+repr(v)+'\n' for k,v in assets.items())
    code+="""
def seoCatalogV1(base):
    if PROD56 or ENV56!='dev':return base
    p=dict(base['seo'],seo_v1=True,description=SEO_V1['description'],choices=SEO_V1['choices'])
    return dict(base,seo=p)
"""
    key='def basepage89(path,nonce):'
    sub(key,code+'\n'+key)
    compile(src,'comercial-seo-dev.py','exec')
    return src.encode()
