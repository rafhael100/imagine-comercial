"""Consultas de homologação no endpoint do Portal. Sem persistência de pedido."""
import threading as seo_thread
import time as seo_clock

def seoEstimateDev(data):
    need80(type(data) is dict and set(data)=={'mode','plan','site','extras'})
    mode,plan,site,extras=(data[x] for x in ('mode','plan','site','extras'))
    need80(mode in ('mensal','auditoria') and site in ('externo','imagine'))
    cat=SEO_PUBLIC_2612
    need80(type(plan) is str and plan in cat['planos'] and type(extras) is dict)
    monthly=mode=='mensal'
    p=cat['planos'][plan]
    audit=cat['auditoria_avulsa']
    fee=p['mensalidade_centavos'] if monthly else 0
    single=0 if monthly else audit['preco_unico_centavos']
    title='Imagine SEO '+p['nome'] if monthly else 'Auditoria SEO Avulsa'
    lines=[dict(name=title,units=1,price=fee or single,monthly=monthly)]
    quotes=[]
    need80(set(extras)<=set(cat['adicionais']))
    for key,item in cat['adicionais'].items():
        n=extras.get(key,0)
        counter=key in ('conteudo_um','auditoria_urls_trinta')
        need80(type(n) is int and 0<=n<=(9007199254740991 if counter else 1))
        if not n:continue
        if item.get('tipo'):
            quotes.append('Outro domínio requer plano e contrato próprios.' if key=='dominio_adicional' else 'Projeto complexo depende de orçamento e aceite.')
            continue
        need80(monthly!=(key=='auditoria_urls_trinta'),'O adicional não pertence a esta modalidade.')
        value=n*item['preco_centavos']
        is_month=item['recorrencia']=='mensal'
        if is_month:fee+=value
        else:single+=value
        need80(fee+single<=9007199254740991,'Revise a quantidade.')
        lines.append(dict(name=item['nome'],units=n,price=value,monthly=is_month))
    rule=('A auditoria não altera nenhum site. Entrega em PDF com diagnóstico e recomendações.' if not monthly
          else 'Acesso nativo sujeito a vínculo, autorização e verificação. Mudanças sensíveis e publicações exigem aprovação expressa. Escolher o tipo de site não concede permissão.' if site=='imagine'
          else 'Sua equipe implementa as recomendações. A Imagine não edita páginas ou código, não instala plugins, não escreve em CMS nem publica em sites de terceiros.')
    limits=(f"1 domínio · {p['temas']+10*extras.get('temas_dez',0)} temas · {p['paginas_mes']+2*extras.get('paginas_duas',0)} páginas/mês · {p['conteudos_mes']} conteúdos/mês"
            if monthly else f"1 domínio · até {audit['urls']+30*extras.get('auditoria_urls_trinta',0)} URLs · {audit['temas']} temas · {audit['concorrentes']} concorrentes")
    if monthly:
        num=p['concorrentes']
        more=extras.get('concorrentes_dois',0)*2
        limits+=' · '+('até '+str(num+more)+' concorrentes' if type(num) is int else 'concorrência básica'+(' + 2 concorrentes' if more else ''))
        if extras.get('conteudo_um'):limits+=f" · {extras['conteudo_um']} conteúdo(s) avulso(s)"
    return dict(version=cat['versao_comercial'],name=title,items=lines,limits=limits,
                fee=fee,single=single,total=fee+single,custom=quotes,rule=rule,
                site='Site Imagine' if site=='imagine' else 'Site de terceiros',
                status='simulacao',canPurchase=False)

# A saída inclui somente nomes fixos de verificações. A API nunca recebe HTML ou URLs.
SEO_CHECKS_2612=(
  ('Título', 'Defina um título claro e específico para a página.'),
  ('Descrição', 'Revise a descrição no cabeçalho e evite duplicatas.'),
  ('Título principal', 'Confira se o conteúdo tem um único H1 relevante.'),
  ('Idioma', 'Declare o idioma principal do documento.'),
  ('Tela de celular', 'Confira a configuração da área de visualização no celular.'),
  ('URL canônica', 'Avalie se o endereço canônico deve apontar para a própria página.'),
  ('Diretivas de indexação', 'Revise as restrições no HTML. Em homologação, mantenha a proteção contra indexação.'),
)
def seoPreviewPDFDev(payload):
    need80(type(payload) is dict and set(payload)=={'source','checks'})
    source=payload['source'];checks=payload['checks']
    need80(source in ('dev','arquivo') and type(checks) is list and len(checks)==len(SEO_CHECKS_2612))
    need80(all(type(ok) is bool for ok in checks))
    parts=[('Como interpretar', ('Página pública do Comercial Dev.' if source=='dev' else 'Arquivo local escolhido no navegador.')+
           ' Resultado preliminar informado pelo navegador. Sem envio de HTML, domínio ou conteúdo ao gerador de PDF. Não equivale à auditoria contratada.')]
    for (title,note),ok in zip(SEO_CHECKS_2612,checks):
        parts.append((title+'  /  '+('Conferido' if ok else 'Revisar'),
                      ('Sem bloqueio explícito detectado no HTML.' if title=='Diretivas de indexação' else 'Sinal encontrado no HTML.') if ok else note))
    parts.append(('Alcance','Verificações do HTML estático. Sem métricas do Google, validação de cabeçalhos HTTP ou alteração do site. Não há garantia de indexação ou posição.'))
    return dict(document=blob82(pdf82('Pré-avaliação gratuita de SEO',day74(),parts)),status='preliminar')

# Janela curta em memória. Sem banco, identificadores de domínio ou registros de cliente.
SEO_THROTTLE_2612={}
SEO_LOCK_2612=seo_thread.Lock()
def seoReadDev(app,b,ip):
    need80(not PROD56 and ENV56=='dev' and app in ('comercial','portal'), 'Indisponível.',404)
    op=b['op']
    need80(type(op) is str and op in ('seoReportDev','seoEstimateDev'))
    report=op=='seoReportDev'
    need80(app==('comercial' if report else 'portal'),'Confira a origem da solicitação.',403)
    need80(set(b)=={'op','input'})
    with SEO_LOCK_2612:
        now=int(seo_clock.monotonic()//60)
        if SEO_THROTTLE_2612.get('window')!=now:
            SEO_THROTTLE_2612.clear()
            SEO_THROTTLE_2612['window']=now
        key=(op,ip)
        n=SEO_THROTTLE_2612.get(key,0)
        need80(n<(12 if report else 60) and (key in SEO_THROTTLE_2612 or len(SEO_THROTTLE_2612)<2048),'Aguarde um minuto antes de repetir.',429)
        SEO_THROTTLE_2612[key]=n+1
    return (seoPreviewPDFDev(b['input']) if report else seoEstimateDev(b['input'])),None
