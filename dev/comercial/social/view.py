"""Componentes do produto Social no renderizador Comercial Dev (R81 + R89)."""


def social_catalog838(base):
    if PROD56 or ENV56 != 'dev':
        return base
    offer = dict(base['social'], social_version=SOCIAL838['version'],
                 choices={p['id']: [p['name'], p['fee']] for p in SOCIAL838['plans']})
    return dict(base, social=offer)


def social_follow838(p):
    if 'fortnightly_campaign_review_and_content_recommendations' in p['follow']:
        return 'Análise mensal e revisão quinzenal das campanhas'
    if 'monthly_results_analysis_and_recommendations' in p['follow']:
        return 'Análise mensal com recomendações'
    return 'Resumo mensal de entregas e indicadores'


def social_planning838(p):
    return 'Planejamento mensal com campanhas temáticas' if p['campaign'] else 'Calendário editorial mensal'


def social_plan838(p):
    tag = f'<span class="is-badge">{p["badge"]}</span>' if p['badge'] else ''
    caption = {
        'presenca': 'Para manter a marca presente com regularidade.',
        'crescimento': 'Para apresentar serviços e ofertas em mais formatos.',
        'autoridade': 'Para aprofundar temas e acompanhar campanhas.',
    }[p['id']]
    benefits = [
        f'{p["static_posts"]} artes estáticas e {p["carousels"]} carrosséis',
        f'{p["reels"]} Reels' if p['reels'] else 'Sem Reels no plano',
        social_planning838(p),
        f'{p["rounds"]} rodadas de ajustes por peça' if p['rounds'] > 1 else '1 rodada de ajustes por peça',
        social_follow838(p),
        'Faísca e aprovação pelo painel',
    ]
    items = ''.join(f'<li>{ico81("ok") if not x.startswith("Sem ") else "<span>–</span>"}{x}</li>' for x in benefits)
    return f'''<article class="is-plan is-box {"is-featured" if tag else ""}">
        {tag}<h3>{p['name']}</h3><p>{caption}</p>
        <div class="is-price">{money81(p["fee"])} <small>/mês</small></div>
        <div class="is-counts"><div><b>{p["original"]}</b><small>originais no feed/mês</small></div>
        <div><b>{p['stories']}</b><small>telas de Stories/mês</small></div></div>
        <strong>Composição mensal</strong><ul>{items}</ul>
        <a class="cta {'' if tag else 'outline'}" data-select="{p['id']}" href="#simulador">Simular {p['name']}{ico81("next")}</a>
    </article>'''


def social_comparison838():
    plans = SOCIAL838['plans']
    rows = [
        ('Mensalidade', lambda p: money81(p['fee']), 'O pagamento é antecipado a cada ciclo da marca.'),
        ('Conteúdos originais do feed', lambda p: p['original'], 'Uma peça publicada no Instagram e no Facebook conta como uma criação. A distribuição gera um resultado em cada rede.'),
        ('Artes estáticas', lambda p: p['static_posts'], 'Cada imagem com legenda já faz parte do total de originais do feed.'),
        ('Carrosséis', lambda p: p['carousels'], 'Cada carrossel conta como um original e tem até cinco telas, incluindo a capa.'),
        ('Reels', lambda p: p['reels'] or 'Sem Reels', 'Até 45 segundos finais, com roteiro simples, orientação de gravação, cortes, legendas e capa. Envie até cinco minutos de material organizado por vídeo. Sem filmagem presencial.'),
        ('Stories derivados', lambda p: str(p['stories'])+' telas', 'Cada tela adapta uma criação do mês e conta à parte do feed. Uma sequência de três telas usa três unidades.'),
        ('Planejamento editorial', social_planning838, 'As pautas seguem os objetivos da marca. O planejamento inicial de 90 dias tem revisão mensal e não cria fidelidade de 90 dias.'),
        ('Rodadas de ajustes por peça', lambda p: p['rounds'], 'Reúna suas observações sobre a peça em uma rodada, dentro do briefing. Correções de erros da Imagine não consomem rodada.'),
        ('Aprovação antes de publicar', 'Obrigatória', 'Você aprova expressamente versão, arquivos, legenda, destinos e programação. Mudanças fora desse aceite exigem nova aprovação. O silêncio mantém a peça pendente.'),
        ('Acompanhamento', social_follow838, 'Os relatórios separam entregas e indicadores por rede. Um dado indisponível fica pendente. Não há garantia de alcance, seguidores ou vendas.'),
        ('Faísca e agentes de IA', 'Incluídos', 'O briefing, a criação, a revisão independente e o acompanhamento pelo sistema já incluem os agentes necessários.'),
        ('Reuniões humanas', 'Sem reuniões', 'A implantação e o atendimento dos planos acontecem pelo sistema. Você pode pausar e retomar o briefing.'),
        ('Marcas incluídas', '1', 'Cada assinatura atende uma marca com a mesma estratégia editorial. Outra marca ou linha editorial precisa de escopo próprio.'),
        ('Instagram e Facebook', '1 perfil e 1 página', 'A distribuição usa os canais autorizados e formatos compatíveis. Envie apenas imagens, vídeos e marcas que você tenha direito de usar.'),
        ('LinkedIn e Perfil da Empresa no Google', 'Em planejamento', 'Expansões futuras, fora da oferta atual. Dependem de permissões, formatos, homologação técnica e definição comercial.'),
        ('Implantação única', money81(SOCIAL838['setup']), 'Uma vez por marca, antes da produção. Inclui diagnóstico, briefing, acessos, perfis, linha editorial, modelos visuais e primeiro calendário.'),
        ('Confirmação por rede', 'Por destino', 'Aprovação e agendamento são etapas anteriores à publicação. A conferência exige confirmação da rede e comprovante. Uma falha em um canal não apaga o sucesso em outro.'),
        ('Anúncios patrocinados', 'À parte', 'A gestão de mídia paga pertence ao Imagine Performance. A verba de anúncios também fica fora do Social.'),
    ]
    heading = ''.join('<th scope="col">'+p['name']+'</th>' for p in plans)
    body = ''
    for i, (label, value, help_text) in enumerate(rows):
        if i in (0, 6, 12):
            group = ('Composição e formatos', 'Planejamento e acompanhamento', 'Escopo e conexões')[i//6]
            body += f'<tr class="is-group"><th colspan="4">{group}</th></tr>'
        cells = ''.join(f'<td><b>{p["name"]}</b>{value(p) if callable(value) else value}</td>' for p in plans)
        body += f'''<tr><th scope="row"><button type="button" data-help="{esc81(help_text)}"
            aria-haspopup="dialog" aria-label="Entenda {esc81(label)}">{label}<span aria-hidden="true">!</span></button></th>{cells}</tr>'''
    return f'''<details id="comparacao" class="is-compare"><summary>Comparar os planos em detalhe</summary>
        <p>Selecione o nome de um recurso ou o sinal de exclamação para entender o que ele inclui.</p>
        <table aria-label="Comparação dos planos"><thead><tr><th scope="col">Recurso</th>{heading}</tr></thead><tbody>{body}</tbody></table>
        </details>'''


def social_extra838(a):
    desc, unit = {
        'extra_static_post': ('Uma arte original para o feed, com legenda.', 'por peça'),
        'extra_carousel': ('Até cinco telas, incluindo a capa.', 'por carrossel'),
        'extra_reel': ('Até 45 segundos finais, a partir de até cinco minutos de material organizado. Sem filmagem presencial.', 'por vídeo'),
        'extra_derivative_stories': ('Quatro telas adaptadas de conteúdos do mês.', 'por pacote de 4 telas'),
        'additional_profile_distribution': ('Distribuição da mesma linha editorial em outro perfil da marca, após validação do canal.', 'por perfil/mês'),
        'public_comment_management': ('Agentes fazem uma verificação por dia útil e até 100 respostas públicas por mês no escopo de referência. Sem plantão, mensagens privadas, SAC ou gestão de crise.', 'por mês'),
    }[a['id']]
    proposal = a['price'] is None
    cost = 'A partir de '+money81(a['floor']) if proposal else money81(a['price'])
    return f'''<article class="is-box is-extra" data-category="{'scope' if proposal else 'fixed'}">
        <small>{'Proposta mensal' if proposal else 'Avulso'}</small><h3>{a["name"]}</h3><p>{desc}</p>
        <strong>{cost}</strong><small>{unit}</small>
        <a class="text" href="#simulador" data-extra="{a['id']}">{'Solicitar proposta' if proposal else 'Incluir na simulação'}{ico81("next")}</a></article>'''


def social_sim838():
    options, quantities, proposals = '', '', ''
    for p in SOCIAL838['plans']:
        options += f'''<label><input type="radio" name="is-plan" value="{p['id']}" data-fee="{p['fee']}" {'checked' if p['badge'] else ''}>
            <span><strong>{p["name"]}</strong><small>{money81(p["fee"])}/mês</small></span></label>'''
    for a in SOCIAL838['extras']:
        key, name = a['id'], a['name']
        if a['price'] is None:
            proposals += f'''<label><input type="checkbox" id="{key}" value="{name}"><span>{name}
                <small>A partir de {money81(a["floor"])}/mês</small></span></label>'''
        else:
            if key == 'extra_derivative_stories':
                name = 'Pacote de 4 telas de Stories'
            quantities += f'''<div class="is-quantity"><label for="{key}">{name}<small>{money81(a['price'])} por {'pacote' if key=='extra_derivative_stories' else 'unidade'}</small></label>
                <div><button type="button" data-step="-1" aria-label="Diminuir {name}">−</button>
                <input id="{key}" type="number" min="0" step="1" value="0" required inputmode="numeric"
                  data-unit="{a['price']}" data-label="{name}" aria-describedby="is-error">
                <button type="button" data-step="1" aria-label="Aumentar {name}">+</button></div></div>'''
    return f'''<section class="shell section" id="simulador" tabindex="-1" data-setup="{SOCIAL838['setup']}">
        <div class="is-head">{head81('Simulador','Monte seu plano e veja o investimento.', 'Simule o primeiro pagamento e os ciclos seguintes. Nenhuma seleção gera pedido, cobrança ou publicação.')}</div>
        <noscript>Ative o JavaScript para personalizar os valores. Consulte os preços na tabela de planos.</noscript>
        <div class="is-layout"><div class="is-box">
        <fieldset><legend>1. Escolha o plano da marca</legend><div class="is-options">{options}</div></fieldset>
        <fieldset><legend>2. Escolha os extras avulsos</legend>{quantities}</fieldset>
        <p id="is-error" role="alert"></p>
        <fieldset class="is-scope"><legend>3. Solicite uma proposta específica</legend>
        <p>O valor final depende do escopo e de seu aceite. Estes itens ficam fora dos totais.</p>{proposals}</fieldset>
        <button type="button" id="is-reset">Reiniciar simulação</button></div>
        <aside class="is-box is-bill"><div aria-live="polite" aria-atomic="true">{label81("Resumo do investimento")}
        <h3 id="is-selected">Imagine Social</h3>
        <dl><div><dt>Primeira mensalidade</dt><dd id="is-fee">—</dd></div>
        <div><dt>Implantação única</dt><dd>{money81(SOCIAL838['setup'])}</dd></div>
        <div><dt>Extras avulsos</dt><dd id="is-extras">—</dd></div>
        <div class="is-total"><dt>Entrada estimada</dt><dd id="is-total">—</dd></div>
        <div><dt>Próximos ciclos</dt><dd id="is-recurring">—</dd></div></dl>
        <p id="is-request"></p></div>
        <button class="cta" type="button" id="is-proposal">Preparar pedido de proposta {ico81("arrow")}</button>
        <small>Você revisa o resumo antes de falar com a Imagine. Os próximos ciclos são antecipados e não repetem os extras avulsos.</small></aside></div></section>'''


def social_hero838():
    nav = ''.join(f'<a href="#{anchor}">{label}</a>' for anchor, label in [
        ('recursos','Recursos'), ('como-funciona','Como funciona'), ('planos','Planos'),
        ('adicionais','Adicionais'), ('simulador','Simulador'), ('integracoes','Integrações'), ('perguntas','Dúvidas')])
    cards = ''.join(f'''<article><div class="is-art">{title}</div><div class="is-post">
                        <strong>{day}</strong><small>{subject}</small><span>{state}</span></div></article>'''
                    for title, day, subject, state in [
        ('Ideias para<br>crescer.', 'Seg · Arte', 'Dica prática', 'Aprovado'),
        ('A marca<br>ganha voz.', 'Qua · Carrossel', 'Nossa história', 'Em revisão'),
        ('Por trás<br>da ideia.', 'Sex · Reel', 'Bastidores', 'Planejado')])
    return f'''<section class="hero" id="inicio"><div class="shell">
        <nav class="crumb" aria-label="Caminho"><a href="/">Início</a> / <a href="/#solucoes">Soluções</a> / Imagine Social</nav>
        <div class="hero-grid"><div class="hero-copy">
        {label81("Gestão de redes sociais com IA")}
        <h1><span class="is-screen">Gestão de redes sociais com IA. </span>Sua marca presente.<br>Suas redes <em>em movimento.</em></h1>
        <p class="lead">Os agentes de IA da Imagine planejam, criam e revisam o conteúdo. Você acompanha o calendário e aprova cada versão antes da publicação.</p>
        <div class="actions">{a81('#planos','Conhecer os planos','cta','next')}{a81('#como-funciona','Como funciona','cta outline','down')}</div>
        <div class="is-trust"><span>{ico81("ok")} Briefing online com o Faísca</span><span>{ico81("ok")} Instagram e Facebook</span></div></div>
        <figure class="is-calendar"><figcaption><strong>Calendário editorial</strong><small>Imagine Social · Exemplo fictício</small></figcaption>
        <div class="is-week"><b>Esta semana</b><small>3 conteúdos</small></div><div class="is-posts">{cards}</div>
        <a href="#entrega">{ico81('agents')}<span>Faísca acompanha a produção<small>Veja como a aprovação funciona</small></span>{ico81('next')}</a>
        </figure></div></div></section>
        <nav aria-label="Nesta página" class="is-nav"><div class="shell">{nav}</div></nav>'''


def social_flow838():
    points = [
        ('site','Estratégia e calendário','O planejamento inicial de 90 dias orienta as pautas. Todo mês, você pode indicar novas prioridades.'),
        ('social','Produção de conteúdo','A sua identidade guia as artes, os carrosséis, os vídeos e as adaptações para Stories.'),
        ('ok','Você aprova primeiro','Confira os arquivos, a legenda, os canais e as datas de cada versão. Peça ajustes direto na peça.'),
        ('agents','Agentes de IA incluídos','O Faísca orienta você no sistema. Toda a operação é online, inclusive a implantação, sem reuniões humanas.'),
        ('crm','Publicação por rede','Uma criação distribuída em duas redes continua sendo um original. Cada destino tem seu próprio resultado.'),
        ('performance','Relatórios e próximos passos','Veja o que foi entregue e os indicadores disponíveis. Os agentes preparam a análise e as recomendações previstas no plano.')]
    steps = [
        ('Briefing com o Faísca','Conte sobre a marca, o público e os objetivos. Envie referências e materiais autorizados.'),
        ('Pauta e calendário','O agente de estratégia organiza temas, formatos e datas de acordo com seu plano.'),
        ('Criação','Os agentes produzem as peças e as legendas para cada canal.'),
        ('Revisão independente','Outro agente confere textos, imagens, dados, links e identidade da marca.'),
        ('Sua decisão','Você aprova expressamente cada versão ou pede ajustes. Sem resposta, a peça continua pendente.'),
        ('Agendamento','Só entram na agenda os arquivos, a legenda, os destinos e os horários aprovados.'),
        ('Conferência por rede','A Imagine confere o retorno de cada canal e guarda o comprovante. Se faltar confirmação, verifica o que ocorreu antes de tentar de novo.'),
        ('Resultados','Os agentes organizam os dados por rede e preparam o relatório do ciclo. Dados ausentes ficam pendentes.')]
    benefits = ''.join(f'<article>{ico81(icon)}<h3>{h}</h3><p>{text}</p></article>' for icon,h,text in points)
    flow = ''.join(f'<li><b>{i:02}</b><h3>{h}</h3><p>{text}</p></li>' for i,(h,text) in enumerate(steps,1))
    return f'''<div id="entrega"><section id="recursos" class="shell section">
        <div class="is-head">{head81('Imagine Social','O que a Imagine faz pela sua marca')}</div>
        <div class="grid is-benefits">{benefits}</div></section></div>
        <section class="section is-muted" id="como-funciona"><div class="shell">
        <div class="is-head">{head81('Do briefing à publicação','Como uma ideia chega ao seu público')}</div>
        <ol class="is-flow">{flow}</ol>
        <aside class="is-note"><strong>Você tem a palavra final.</strong> A referência para responder é de dois dias úteis.
        Se precisar de mais tempo, a data pode mudar. Qualquer mudança fora da autorização original exige nova aprovação.</aside>
        </div></section>'''


def social_channels838():
    channels = [
        ('Instagram','Uma publicação para o Instagram','Mostre o resultado do seu trabalho em um carrossel. Use a primeira tela para chamar a atenção e as outras para explicar o processo.'),
        ('Facebook','Uma publicação para o Facebook','Apresente o mesmo trabalho com uma legenda que conte o desafio do cliente, a solução e o próximo passo para pedir um orçamento.'),
        ('LinkedIn empresarial','Exemplo futuro para a página empresarial','Conte como a equipe resolveu o desafio. Destaque a experiência e o aprendizado, em formato compatível com a página da empresa.'),
        ('Perfil da Empresa no Google','Exemplo futuro para a unidade local','Apresente o serviço e explique como consultar a disponibilidade na unidade. A adaptação depende dos formatos autorizados.')]
    buttons = ''.join(f'''<button type="button" aria-pressed="{str(i==0).lower()}" data-channel-example
        data-title="{title}" data-description="{text}"><small>{'Incluído' if i<2 else 'Expansão planejada'}</small>{name}</button>'''
        for i,(name,title,text) in enumerate(channels))
    links = ''.join(f'<a href="{path81(key)}">{ico81(key)}<span><strong>{name}</strong><small>{note}</small></span>{ico81("next")}</a>'
                    for key,name,note in [('performance','Imagine Performance','Campanhas e mídia paga'),
                                          ('crm','Imagine CRM','Oportunidades e vendas'),
                                          ('whatsapp','Imagine WhatsApp','Atendimento em conversas privadas'),
                                          ('agents','Imagine Agentes de IA','Agentes para outros processos da empresa')])
    return f'''<section class="is-muted section" id="integracoes"><div class="shell">
        <div class="is-head">{head81('Redes e integrações','Uma pauta, formatos diferentes.', 'Instagram e Facebook fazem parte do plano. LinkedIn empresarial e Perfil da Empresa no Google são expansões planejadas, sujeitas a permissões, formatos compatíveis, homologação técnica e definição comercial.')}</div>
        <div class="is-channels" role="group" aria-label="Exemplos de adaptação por canal">{buttons}</div>
        <article class="is-note" aria-live="polite"><small>Exemplo ilustrativo</small><h3 id="is-variant">{channels[0][1]}</h3><p id="is-example">{channels[0][2]}</p></article>
        <div class="is-family"><div><h3>Outros produtos Imagine</h3>
        <p>O Social cuida do conteúdo orgânico. Os outros serviços têm contratos próprios. As integrações nativas autorizadas não geram licença em duplicidade.</p>
        <p>A Imagine Conta identifica você. No Portal, consulte seus pedidos e acesse os serviços contratados.</p></div>
        <div>{links}</div></div></div></section>'''


def social_page838(cat):
    faqs = [
        ('Uma peça nas duas redes conta duas vezes?', 'Conta como um conteúdo original e duas publicações, uma por rede. O plano atende uma marca, um perfil do Instagram e uma página do Facebook com a mesma linha editorial.'),
        ('Posso trocar artes por Reels?', 'A composição é fixa. Mudanças dependem de proposta prévia. O carrossel tem até cinco telas com a capa. Cada tela de Story deriva de uma peça do mês e fica fora da contagem do feed.'),
        ('Como funcionam os vídeos?', 'O Reel final tem até 45 segundos. Cada vídeo usa até cinco minutos de material organizado que você envia ou recursos autorizados. Inclui roteiro simples, orientação, cortes, legendas e capa. Não inclui filmagem presencial, locução profissional ou animações complexas.'),
        ('Quem autoriza a publicação?', 'Você aprova expressamente cada versão, com arquivos, legenda, canais e programação. Silêncio não é aceite. Alterações fora da autorização original exigem nova aprovação.'),
        ('O que acontece se uma rede falhar?', 'Cada destino tem seu próprio histórico. Agendar ou receber o pedido pela API não confirma a publicação. Uma falha no Facebook não apaga uma publicação confirmada no Instagram. Antes de repetir a tentativa, é preciso conferir a situação e o comprovante da rede.'),
        ('Como peço ajustes?', 'Consolide os comentários de cada rodada no painel. Corrigir um erro da Imagine não consome rodada. Se você mudar a direção após aprovar, apresentamos o novo escopo e eventual custo para sua autorização.'),
        ('Preciso de uma reunião ou de outra assinatura?', 'Não. O Faísca conduz a implantação e o briefing online. Os agentes necessários ao Social estão incluídos. Você acompanha o trabalho pelo sistema.'),
        ('Como funciona o pagamento?', 'A implantação por marca e a primeira mensalidade são antecipadas. Os ciclos seguintes também são pagos antecipadamente. O planejamento de 90 dias não cria fidelidade mínima. A simulação não altera contratos existentes.'),
        ('O serviço inclui anúncios ou atendimento?', 'O Social cuida das publicações orgânicas. Mídia paga, Performance, CRM, WhatsApp e outros agentes são independentes. A gestão de comentários públicos exige proposta e aceite.'),
        ('Há garantia de vendas?', 'Os relatórios mostram entregas e dados disponíveis por canal. Alcance, crescimento de seguidores e vendas dependem também do público e das plataformas.')]
    plans = ''.join(social_plan838(p) for p in SOCIAL838["plans"])
    extras = ''.join(social_extra838(a) for a in SOCIAL838["extras"])
    return f'''<div class="is838" data-social="{SOCIAL838["version"]}">
        {social_hero838()}{social_flow838()}
        <section id="planos" class="shell section"><div class="is-head">
        {head81('Planos Imagine Social','Um plano para cada momento da sua marca.', 'Cada assinatura atende uma marca, um perfil no Instagram e uma página no Facebook com a mesma linha editorial.')}</div>
        <div class="grid is-plans">{plans}</div>
        <aside class="is-note"><strong>Implantação única de {money81(SOCIAL838["setup"])} por marca.</strong>
        Inclui briefing, diagnóstico, organização dos acessos, conexão dos perfis, linha editorial, modelos com a identidade existente e o primeiro calendário.
        A implantação e a primeira mensalidade são antecipadas, antes da produção. O plano não inclui criação de logotipo.</aside>
        {social_comparison838()}</section>
        <section id="adicionais" class="section is-muted"><div class="shell"><div class="is-head">
        {head81('Adicionais','Personalize apenas o que precisar.', 'Escolha conteúdos avulsos ou solicite um orçamento mensal. Todo adicional exige seu aceite expresso.')}</div>
        <div class="filters" role="group" aria-label="Filtrar adicionais">
        <button data-kind="all" aria-pressed="true">Todos</button><button data-kind="fixed" aria-pressed="false">Conteúdo extra</button>
        <button data-kind="scope" aria-pressed="false">Canais e relacionamento</button></div>
        <div class="grid">{extras}</div></div></section>
        {social_sim838()}{social_channels838()}
        <div id="duvidas">{faq81(faqs)}</div>
        <dialog id="is-info" aria-labelledby="is-title" aria-describedby="is-detail"><h3 id="is-title"></h3>
        <p id="is-detail"></p><button type="button" class="cta" data-close>Entendi</button></dialog>
        <dialog id="is-copy" aria-labelledby="is-review"><h3 id="is-review">Revise sua solicitação</h3>
        <p>Copie este resumo e escolha um canal de contato. Nada foi enviado ou contratado.</p>
        <textarea id="is-text" rows="9" readonly aria-label="Resumo para solicitar proposta"></textarea>
        <small role="status" id="is-status"></small><div class="actions">
        <button type="button" class="cta" id="is-clipboard">Copiar resumo</button>
        {a81('/contato/','Falar com a Imagine','text','next')}
        <button type="button" class="cta outline" data-close>Voltar</button></div></dialog>
        </div>'''
