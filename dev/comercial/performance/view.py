"""Componentes do Imagine Performance dentro de site81. Valores em centavos."""
def perf_catalog839(base):
    if PROD56 or ENV56 != 'dev':
        return base
    offer = dict(base['performance'], perf_version=PERF839['version'], floor=PERF839['plans'][0]['floor'],
                 description='Escolha Meta Ads, Google Ads ou ambos. Simule a gestão sem contratar.',
                 choices={str(i): [p['name'], p['floor']] for i, p in enumerate(PERF839['plans'])})
    return dict(base, performance=offer)


def perf_terms839():
    return ('Ativação única de '+money81(PERF839['activation'])+' por plataforma. Vale o maior entre o mínimo '
            'do pacote e '+str(PERF839['percent'])+'% do gasto real em cada plataforma. Mídia paga diretamente à Meta ou ao Google.')


PERF_LIMITS839 = (
    ('Campanhas', 'Uma campanha reúne um objetivo e sua estratégia. Duas campanhas de captação e uma de divulgação já exigem três vagas.'),
    ('Grupos ou conjuntos', 'Reúnem anúncios por público, região ou tema. Some todos os grupos de todas as campanhas da plataforma.'),
    ('Anúncios', 'Cada anúncio é uma mensagem sob gestão. Uma arte pode aparecer em vários anúncios. A produção de novas artes é orçada à parte.'),
    ('Ofertas simultâneas', 'Cada produto, serviço ou promoção diferente mantido ao mesmo tempo conta como uma oferta.'),
    ('Pedidos comerciais por mês', 'Uma nova condição de uma oferta é um pedido consolidado por plataforma afetada. Mensagens de um mesmo ajuste não contam em dobro.'),
)
PERF_FEES839 = (
    ('Gestão mensal', 'Em um mês integral, vale o maior entre o mínimo contratado e 20% do gasto real comprovado em cada plataforma. Com R$ 1.500 no Básico, a gestão fica em R$ 300.'),
    ('Verba de mídia', 'É o dinheiro dos anúncios, pago à própria plataforma. A previsão serve para simular. Só o gasto real confirmado permite apurar a gestão.'),
    ('Ativação', 'Cobrada uma vez por plataforma na contratação. Ampliar apenas a capacidade do pacote não gera outra ativação.'),
)


def perf_help839(item):
    name, text = item
    return f'<button type="button" class="pf-info" aria-label="Entenda {name.lower()}" data-topic="{name}" data-tip="{text}" aria-haspopup="dialog">i</button>'


def perf_head839(tag, title, detail=''):
    return '<div class="pf-head">'+head81(tag, title, detail)+'</div>'


def perf_intro839():
    links = [('recursos','Benefícios'),('funcionamento','Como funciona'),('plataformas','Plataformas'),
             ('planos','Planos'),('jornadas','Acompanhamento'),('oportunidades','Oportunidades'),
             ('adicionais','Produção'),('simulador','Simulador'),('integracoes','Integrações'),('duvidas','Dúvidas')]
    menu = ''.join(f'<a href="#{k}">{v}</a>' for k,v in links)
    return f'''<nav class="pf-nav" aria-label="Nesta página"><div class="shell"><button type="button" class="pf-toggle" aria-expanded="false" aria-controls="pf-links">Nesta página <span aria-hidden="true">+</span></button><div id="pf-links">{menu}</div></div></nav>
    <div class="shell pf-banner" id="entrega"><div>
      {label81('Imagine Performance · Anúncios patrocinados')}
      <h1>Seus anúncios em movimento. <em>Suas decisões com mais clareza.</em></h1>
      <p>Planeje campanhas no Google, no Facebook e no Instagram. Os agentes de IA acompanham o investimento e o Faísca explica os resultados e mostra o que precisa do seu aval.</p>
      <div class="pf-actions">{a81('#planos','Conhecer os planos')}{a81('#simulador','Simular meu investimento','cta outline','')}</div>
      <div class="pf-trust"><span>Gestão a partir de {money81(PERF839['plans'][0]['floor'])}/mês por plataforma</span><span>Otimização incluída</span></div>
    </div>
    <aside class="pf-dash" aria-label="Painel ilustrativo com dados fictícios">
      <div class="pf-bar"><span aria-hidden="true">● <i>● ●</i></span><b>Imagine Performance</b><span>Exemplo</span></div>
      <div class="pf-pad">
        <div class="pf-between"><strong>Visão de campanhas</strong><span class="pf-badge">Simulação</span></div>
        <small>Dados fictícios · Últimos 30 dias</small>
        <div class="pf-kpis"><div>Mídia prevista<b>R$ 2,5 mil</b><span>Google + Meta</span></div><div>Campanhas<b>04</b><span>Em análise</span></div><div>Próximos passos<b>02</b><span>Revisões sugeridas</span></div></div>
        <div class="pf-figure"><div><b>Interações por semana</b>
          <svg viewBox="0 0 260 112" role="img" aria-label="Exemplo de quatro semanas com 18, 35, 31 e 52 interações">
            <defs><linearGradient id="pf-fill" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#F9941D" stop-opacity=".36"/><stop offset="1" stop-color="#F9941D" stop-opacity=".02"/></linearGradient></defs>
            <path stroke="#eeede9" stroke-dasharray="4 4" d="M4 15H256M4 52H256M4 89H256"/>
            <path d="M5 79L87 45L171 53L255 11V104H5Z" fill="url(#pf-fill)"/><path d="M5 79L87 45L171 53L255 11" stroke="#ed8000" fill="none" stroke-width="3.5"/>
            <g fill="#fff" stroke="#cb6800" stroke-width="2.5"><circle cx="5" cy="79" r="4"/><circle cx="87" cy="45" r="4"/><circle cx="171" cy="53" r="4"/><circle cx="255" cy="11" r="4"/></g>
          </svg><div class="pf-axis" aria-hidden="true"><span>1ª</span><span>2ª</span><span>3ª</span><span>4ª</span></div>
        </div><div><b>Plataformas</b><div class="pf-channel"><i>M</i><div>Meta Ads<small>R$ 1.000 em mídia</small></div></div><div class="pf-channel"><i>G</i><div>Google Ads<small>R$ 1.500 em mídia</small></div></div></div></div>
      </div><a class="pf-bar" href="#oportunidades">Ver oportunidades de exemplo <span aria-hidden="true">↗</span></a>
    </aside></div>'''


def perf_features839():
    features = [
        ('M12 2v5m0 10v5M2 12h5m10 0h5M20 12a8 8 0 1 1-16 0 8 8 0 1 1 16 0M11 12h2','Planejamento','Defina o produto, a região e o que conta como resultado, de um pedido de orçamento a uma compra.'),
        ('M3 5h18l-7 8v6l-4 2v-8Z','Segmentação','Escolha com os agentes os públicos e termos de busca que combinam com sua oferta.'),
        ('M4 4v16h16M7 15l4-5 4 2 5-7M15 5h5v5','Acompanhamento','Compare a verba consumida com o limite autorizado e acompanhe o custo por contato.'),
        ('M3 7h6m4 0h8M3 17h10m4 0h4M9 4h4v6H9zM13 14h4v6h-4z','Otimização incluída','Os agentes podem rever públicos, termos e distribuição dentro da estratégia e das permissões aprovadas.'),
        ('M5 3h14v18H5zM9 8h6M9 12h6M9 16h4','Relatórios por canal','Veja mídia, gestão e resultados medidos separadamente. Quando faltam dados, a análise fica pendente.'),
        ('M3 4h18v13H9l-5 4v-4H3zM7 9h10M7 13h6','Orientação do Faísca','Entenda o que mudou, quais acessos faltam e por que uma sugestão precisa da sua autorização.'),
    ]
    cards = ''.join(f'<article><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg><h3>{t}</h3><p>{s}</p></article>' for d,t,s in features)
    flow = [
        ('Defina a meta','Escolha as plataformas, a capacidade e a verba. Informe o público e a oferta no briefing online.'),
        ('Conecte suas contas','Conceda os acessos necessários às suas contas. Os agentes preparam as configurações e a medição.'),
        ('Aprove a campanha','Revise escopo, destino, anúncios, materiais e orçamento. A veiculação depende do seu aceite e da plataforma.'),
        ('Acompanhe e decida','Receba relatórios e revise oportunidades. O Faísca orienta cada etapa pelo sistema, sem reuniões de rotina.')]
    steps = ''.join(f'<li><b>0{i}</b><h3>{t}</h3><p>{s}</p></li>' for i,(t,s) in enumerate(flow,1))
    ads = [('Meta Ads','Facebook e Instagram juntos. Uma plataforma, uma ativação e um conjunto de limites.'),
           ('Google Ads','Pesquisa, Display e YouTube contam como uma plataforma. Os formatos dependem do escopo.'),
           ('LinkedIn Ads','Possibilidade de alcançar públicos profissionais. Acesso e condições ainda em análise.'),
           ('ChatGPT Ads','Possibilidade de anúncio em conversas. Depende de validação técnica e comercial.')]
    channels = ''.join(f'<article><span class="pf-badge{" pf-wait" if i>1 else ""}">{"Em avaliação" if i>1 else "Disponível para simular"}</span><h3>{t}</h3><p>{s}</p></article>' for i,(t,s) in enumerate(ads))
    return f'''<section class="pf-soft" id="recursos"><div class="section shell">{perf_head839('Benefícios','O que a gestão acompanha no dia a dia')}<div class="pf-grid">{cards}</div></div></section>
      <section class="section shell" id="funcionamento">{perf_head839('Como funciona','Do briefing à análise dos resultados')}<ol class="pf-grid pf-four">{steps}</ol></section>
      <section id="plataformas" class="pf-soft"><div class="section shell">{perf_head839('Plataformas','Onde sua empresa pode aparecer','Escolha um canal ou combine os dois. Sua empresa paga a verba de mídia diretamente a cada plataforma.')}<div class="pf-grid pf-four">{channels}</div></div></section>'''

def perf_plans839():
    plans = PERF839['plans']
    cards = rows = ''
    for i, p in enumerate(plans):
        amounts = ''.join(f'<li>{name} <b>{amount}</b></li>' for (name,_), amount in zip(PERF_LIMITS839,p['limits']))
        cards += f'''<article class="pf-tier"><h3>{p["name"]}</h3><p>{p["purpose"]}</p>
          <small>Gestão mensal a partir de</small><strong>{money81(p['floor'])}</strong><small>por plataforma</small>
          <ul>{amounts}</ul>{a81('#simulador','Simular '+p['name'],'cta' if i==1 else 'cta outline','').replace('<a ',f'<a data-plan="{i}" ')}</article>'''
    for item, values in ([(limit,[p['limits'][i] for p in plans]) for i,limit in enumerate(PERF_LIMITS839)] +
                         [(PERF_FEES839[0],[money81(p['floor'])+' mín.' for p in plans]),
                          (PERF_FEES839[1],['Paga à plataforma']*3),
                          (PERF_FEES839[2],[money81(PERF839['activation'])]*3)]):
        rows += '<tr><th scope="row">'+item[0]+' '+perf_help839(item)+'</th>'+''.join(f'<td>{n}</td>' for n in values)+'</tr>'
    for text, value in [('Revisão e otimização da estratégia','Incluídas'),('Relatórios e orientação do Faísca','Incluídos'),('Criação de artes e vídeos','À parte')]:
        rows += '<tr><th scope="row">'+text+'</th>'+f'<td>{value}</td>'*3+'</tr>'
    return f'''<section class="shell section" id="planos">
      {perf_head839('Pacotes por plataforma','Três níveis de gestão. Uma regra transparente.','Em cada plataforma, vale o maior valor entre 20% do gasto real comprovado e o mínimo do pacote. Aumentar a verba não amplia a capacidade automaticamente.')}
      <div class="pf-grid">{cards}</div>
      <div class="pf-note"><strong>Ativação única de {money81(PERF839['activation'])} por plataforma.</strong> Meta e Google juntos custam {money81(2*PERF839['activation'])} na ativação. Ampliar apenas a capacidade não repete essa cobrança.</div>
      <div id="comparacao"><h3>Compare os benefícios e limites</h3><p>Os quatro primeiros limites valem ao mesmo tempo por plataforma, inclusive para estruturas pausadas ainda sob gestão. Os pedidos são mensais. Use os ícones para ver exemplos.</p>
      <table><caption class="pf-sr">Capacidade e condições por plataforma</caption><thead><tr><th scope="col">O que comparar</th>{''.join('<th scope="col">'+p['name']+'</th>' for p in plans)}</tr></thead><tbody>{rows}</tbody></table>
      <p>O percentual de 20% substitui o mínimo quando for maior. A gestão de 18 anúncios, por exemplo, não inclui 18 artes novas. Formatos especiais, catálogos e integrações avançadas exigem avaliação.</p></div>
    </section>'''


def perf_decisions839():
    cases = [
      ('Pesquisa · Google Ads','Reduzir buscas fora da região','Dos 60 cliques na última semana, 16 vieram de pesquisas por cidades fora da área atendida.',
       'Excluir os termos de outras cidades por 14 dias e comparar os contatos qualificados.','Pode reduzir cliques sem intenção de compra local. Não há garantia de conversões.',
       'Mídia mantida em R$ 1.500. Gestão Básico estimada em R$ 300 se a verba for usada. Otimização incluída, sem consumir pedidos.',
       'A comparação considera a região informada no briefing. Antes de excluir um termo, a equipe verifica se a empresa atende aquela cidade.'),
      ('Criativo · Meta Ads','Testar outra chamada na mesma oferta','Em dois períodos de sete dias, os cliques caíram de 48 para 30 a cada 2.000 exibições.',
       'Comparar duas chamadas por sete dias com a arte já autorizada, dentro da capacidade contratada.','O teste pode mostrar qual texto desperta mais interesse. A taxa de cliques não garante vendas.',
       'Mídia mantida em R$ 1.000. Gestão Básico estimada em R$ 200 se a verba for usada. Sem produção adicional ou pedido comercial.',
       'O teste muda apenas a chamada. A versão final exige aprovação antes de ir ao ar. Se o rastreamento falhar, o resultado fica inconclusivo.')]
    html = ''
    for tag,title,data,change,gain,impact,detail in cases:
        parts = ''.join(f'<dt>{t}</dt><dd>{v}</dd>' for t,v in [('Por que revisar',data),('Ação proposta',change),('Benefício possível',gain),('Impacto previsto',impact)])
        controls = ''.join(f'<button type="button" data-decide="{k}" aria-pressed="false">{v}</button>' for k,v in [('yes','Aprovar'),('ask','Pedir esclarecimento'),('later','Adiar'),('no','Recusar')])
        html += f'''<article class="pf-case"><span class="pf-badge pf-wait">{tag} · v1</span><h3>{title}</h3>
        <dl>{parts}</dl><strong>Esta proposta precisa do seu aval.</strong>
        <div class="pf-actions" role="group" aria-label="Simular decisão sobre {title.lower()}">{controls}</div>
        <p class="pf-result" role="status">Simulação local · Nenhuma ação executada.</p>
        <p class="pf-explain" hidden>{detail}</p></article>'''
    return f'''<section class="pf-soft" id="jornadas"><div class="section shell pf-pair">
      <div>{perf_head839('Acompanhamento inteligente','“Minha campanha não está dando resultado.”','Peça uma revisão. A análise e os ajustes da estratégia contratada estão incluídos, mesmo quando envolvem as duas plataformas.')}<span class="pf-badge">0 pedidos comerciais consumidos</span></div>
      <div class="pf-review"><h3>O que os agentes verificam?</h3><p>Conferem o rastreamento, o público, o custo por contato e a página de destino. Sem dados confiáveis, a conclusão fica pendente. O Faísca explica o próximo teste.</p>
      <h3>Quando conta como novo pedido?</h3><p>Uma promoção independente pode exigir um pedido por oferta e plataforma. Você vê o escopo, a contagem e eventuais custos antes de aceitar. O diagnóstico continua incluído.</p>
      <p>Correções de erros da Imagine, explicações, reabertura de reclamação, pausa e redução de verba também não consomem pedidos.</p></div>
      </div></section>
      <section class="shell section" id="oportunidades">{perf_head839('Central de Oportunidades','Os agentes sugerem. Você decide.','Experimente duas recomendações com dados fictícios. A decisão vale só nesta tela. Nenhum anúncio, orçamento ou pedido será alterado.')}
      <div class="pf-pair">{html}</div>
      <p class="pf-note">Mudar a finalidade, abrir um canal, publicar anúncios, ampliar verba, contratar materiais ou aprovar pagamentos exige autorização específica. Uma nova versão fora do escopo exige novo aceite.</p></section>'''


def perf_production839():
    tiles = ''
    for k, product in PERF839['proposals'].items():
        amounts = ''.join(f'<li><span>{n} {product["name"].lower()}</span><b>{money81(v)}/mês</b></li>' for n,v in product['options'])
        tiles += f'<article><h3>{product["name"]}</h3><ul>{amounts}</ul></article>'
    return f'''<section class="pf-soft" id="adicionais"><div class="section shell">
      {perf_head839('Produção opcional · Em avaliação','Use seus materiais ou planeje novas peças','A criação é separada da gestão. Uma peça já paga no Imagine Social pode ser reutilizada quando for compatível e autorizada, sem cobrar pela mesma criação duas vezes.')}
      <div class="pf-pair pf-production">{tiles}</div>
      <p class="pf-note">Valores mensais propostos, ainda sem homologação. Você pode compará-los no simulador. Qualquer contratação exige uma proposta e seu aceite.</p></div></section>'''

def perf_channel839(key,name,media):
    plans = ''.join(f'<option value="{i}" data-floor="{p["floor"]}" data-limits="{",".join(map(str,p["limits"]))}">{p["name"]}</option>' for i,p in enumerate(PERF839['plans']))
    fields = ''.join(f'''<label>{label}<input type="text" inputmode="numeric" data-need="{i}" value="{n}" aria-label="{label} em {name}" aria-describedby="{key}-suggest"></label>''' for i,((label,_),n) in enumerate(zip(PERF_LIMITS839, PERF839['plans'][0]['limits'])))
    return f'''<article data-pf-channel="{key}" class="pf-choice">
      <h3><label><input id="{key}-on" type="checkbox" checked> {name}</label></h3>
      <fieldset><legend class="pf-sr">Simular {name}</legend>
        <div class="pf-fields"><label>Pacote<select id="{key}-plan" aria-label="Pacote de {name}">{plans}</select></label>
        <label>Mídia prevista (R$)<input id="{key}-budget" aria-describedby="{key}-calc" type="text" inputmode="decimal" aria-label="Mídia prevista em reais para {name}" value="{media}"></label></div>
        <p class="pf-calc" id="{key}-calc"></p>
        <details><summary>Que pacote atende à minha demanda?</summary>
        <p>Edite as quantidades desejadas em {name}. A recomendação não troca seu pacote.</p>
        <div class="pf-fields">{fields}</div></details>
        <p class="pf-suggest" id="{key}-suggest" aria-live="polite"></p>
      </fieldset></article>'''


def perf_sim839(standalone=False):
    choices = ''
    for k, item in PERF839['proposals'].items():
        opts = ''.join(f'<option value="{v}">{n} · {money81(v)}/mês</option>' for n,v in item['options'])
        choices += f'<label>{item["name"]}<select id="pf-{k}" data-pf-extra><option value="0">Sem produção</option>{opts}</select></label>'
    labels = [('media','Mídia paga às plataformas'), ('fee','Gestão mensal estimada'), ('activation','Ativação única'), ('total','Primeiro mês com ativação')]
    summary = ''.join(f'<div><dt>{label}</dt><dd id="pf-{key}">—</dd></div>' for key,label in labels)
    head = perf_head839('Simulador de investimento','Quanto vai para anúncios e quanto fica com a gestão?',
                         'Escolha o pacote e a verba de cada plataforma. A estimativa considera um mês integral ativo. Simular não contrata serviços nem movimenta dinheiro.')
    if standalone:
        head = head.replace('<h2>','<h1>').replace('</h2>','</h1>')+a81(path81('performance')+'#planos','Comparar pacotes','text','arrow')
    return f'''<section class="section shell" id="simulador" data-setup="{PERF839['activation']}" data-rate="{PERF839['percent']}">
    {head}
    <div class="pf-presets" hidden><b></b> Escolha onde simular esse pacote.
      <div class="pf-actions"><button type="button" data-apply="meta">Meta Ads</button><button type="button" data-apply="google">Google Ads</button><button type="button" data-apply="both">Ambos</button><button type="button" data-apply="clear">Cancelar</button></div>
    </div>
    <div class="pf-form">
      <div>{perf_channel839('meta','Meta Ads','1000')}{perf_channel839('google','Google Ads','1500')}
        <div class="pf-choice"><h3>Produção opcional</h3><p>Propostas em avaliação, fora do total.</p><div class="pf-fields">{choices}</div></div>
      </div>
      <aside class="pf-bill"><h3>Seu cenário</h3><p id="pf-status" role="status"></p>
        <dl>{summary}</dl>
        <p>Mídia e gestão do primeiro mês mais a ativação. São pagamentos separados, em momentos diferentes.</p>
        <div class="pf-extra">Produção em avaliação <b id="pf-extra">—</b><small>Fora do total e sem oferta de contratação.</small></div>
        <p><strong>Como será a apuração?</strong> Após o mês civil, o gasto real comprovado define a gestão por plataforma. Gasto confirmado de R$ 0 mantém o mínimo. Sem dados, a apuração fica pendente.</p>
        <div class="pf-actions"><button class="cta outline" type="button" id="pf-reset">Reiniciar</button>{a81('/contato/','Tirar dúvidas')}</div>
      </aside>
    </div>
    <p class="pf-note">Você pode testar verbas baixas. Mínimos de mídia e condições de períodos parciais, suspensão ou cancelamento dependem de confirmação comercial. A simulação não libera a contratação.</p>
    </section>'''


def perf_faq839():
    qa = [
        ('Facebook e Instagram exigem duas ativações?', 'Não. Ambos fazem parte da Meta Ads. Contratar também Google Ads leva a ativação única de R$ 490 para R$ 980.'),
        ('Como são calculados os 20%?', 'Com R$ 500 na Meta e R$ 3.000 no Google, ambos no Básico, os honorários são R$ 190 e R$ 600. O total da gestão é R$ 790. O investimento de um canal não compensa o mínimo do outro.'),
        ('Quando pago e para quem?', 'A ativação é cobrada na contratação. Você paga a mídia diretamente a cada plataforma. A Imagine apura a gestão depois do mês civil com o gasto comprovado.'),
        ('E se o gasto for zero ou o relatório estiver incompleto?', 'Gasto confirmado de zero em um mês integral ativo mantém o mínimo do pacote. Dado ausente fica pendente até a conferência.'),
        ('Preciso mudar de plano se aumentar a verba?', 'Não automaticamente. A capacidade depende dos cinco limites sob gestão. Se algum ultrapassar o Avançado, solicite uma proposta personalizada.'),
        ('Como funciona o pedido de revisão?', 'A análise da estratégia atual e a otimização estão incluídas nas duas plataformas. Uma nova oferta ou promoção é avaliada à parte antes do aceite.'),
        ('O pacote inclui novas artes e vídeos?', 'Não. Use material próprio ou compatível do Imagine Social. A produção adicional está em avaliação e precisa de proposta específica.'),
        ('Uma sugestão do Faísca já altera minha campanha?', 'Não. Você pode esclarecer, aprovar, adiar ou recusar cada proposta. Novas verbas, anúncios, objetivos e produções exigem autorização correspondente.'),
        ('Há garantia de vendas?', 'Não. Oferta, concorrência, orçamento e atendimento influenciam o resultado. O relatório diferencia resultados confirmados de dados inconclusivos.')]
    return f'''<section class="shell section pf-pair" id="duvidas"><div id="perguntas">{perf_head839('Perguntas frequentes','Antes de anunciar')}{a81('/contato/','Falar com a Imagine','text')}</div>{details81(qa)}</section>'''


def perf_page839(calculator=False):
    if calculator:
        body = perf_sim839(True)
    else:
        links = [
            ('crm','Acompanhe cada contato até a proposta e a venda com origem confirmada.'),
            ('site','Conecte a campanha à página certa e avalie o caminho até o formulário.'),
            ('whatsapp','Encaminhe os interessados ao atendimento e acompanhe as conversas autorizadas.'),
            ('agents','Organize a qualificação e os próximos passos com regras aprovadas.'),
            ('social','Reaproveite materiais compatíveis com a campanha.'),
            ('landing','Apresente uma oferta específica e facilite pedidos de orçamento.')]
        cards = ''.join(f'<a href="{path81(key)}"><h3>{OFFERS81[key]["title"]} ↗</h3><p>{detail}</p></a>' for key,detail in links)
        connections = f'''<section class="pf-soft" id="integracoes"><div class="shell section">{perf_head839('Integrações','Do anúncio ao atendimento','Integrações nativas não geram uma segunda licença pela conexão. O uso depende dos produtos contratados, dos acessos e da homologação de cada conector.')}<div class="pf-grid">{cards}</div></div></section>'''
        body = perf_intro839()+perf_features839()+perf_plans839()+perf_decisions839()+perf_production839()+perf_sim839()+connections
    return f'''<div class="pf839" data-performance="{PERF839['version']}">{body}{perf_faq839()}
    <dialog aria-labelledby="pf-topic" aria-describedby="pf-detail"><h2 id="pf-topic"></h2><p id="pf-detail"></p>
      <button type="button" class="cta">Entendi</button></dialog></div>'''
