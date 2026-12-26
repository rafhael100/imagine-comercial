"""Fragmento HTML do produto. O catálogo já foi validado pelo adaptador."""
from html import escape


def n(value):
    return f'{value:,}'.replace(',', '.')


def money(value):
    return 'R$ ' + n(value // 100)


SECTIONS = [('recursos','Recursos'),('como-funciona','Como funciona'),('planos','Planos'),
            ('jornadas','Automações'),('adicionais','Adicionais'),('simulador','Simulador'),
            ('integracoes','Integrações'),('duvidas','Dúvidas')]

FEATURES = [
    ('Atendimento em equipe','Reúna as conversas por departamento. Quem assume o atendimento vê o histórico e as etiquetas.'),
    ('Chatbot visual','Pergunte o motivo do contato e direcione cada conversa com menus e regras.'),
    ('Memória local automática','Reutilize respostas aprovadas, sem gastar créditos de IA generativa.'),
    ('Campanhas pelo WhatsApp','Planeje envios para públicos autorizados e acompanhe o resultado da entrega.'),
    ('Agenda e tarefas','Organize contatos com etiquetas. Tarefas com responsável estão em avaliação.'),
    ('Satisfação e distribuição','Pesquisas e distribuição automática por equipe estão em avaliação no Profissional e no Escala.'),
    ('Retornos programados','Agendamentos de mensagens e lembretes para a equipe são propostas em homologação.'),
    ('Integrações Imagine','Associe conversas a oportunidades no CRM e conecte agentes de IA com assinaturas compatíveis.'),
]
STEPS = [
    ('Escolha o plano','Confira a capacidade mensal e os usuários antes de contratar. A simulação não cria pedidos.'),
    ('Conecte seu número','Autorize as permissões da Meta para um número comercial elegível.'),
    ('Prepare a equipe','Defina departamentos, acesso, fluxos e respostas que sua equipe pode usar.'),
    ('Acompanhe o atendimento','Revise as conversas, as automações e os resultados de entrega confirmados.'),
]
JOURNEYS = [
    ('Receber','A conversa encontra a equipe certa.','Uma pessoa pede um orçamento. O chatbot identifica o assunto e oferece o setor de vendas conforme o fluxo configurado.','Menos perguntas repetidas na triagem.'),
    ('Acompanhar','O retorno ganha um responsável.','Depois da proposta, uma tarefa lembra o atendente de conferir a resposta. Tarefas e agendamentos ainda dependem de homologação.','Menos oportunidades esquecidas.'),
    ('Comunicar','A campanha respeita as preferências.','Para anunciar uma novidade, filtre quem autorizou o contato, exclua descadastros e confira a capacidade e o modelo exigido pela Meta.','Menos tentativas para números inelegíveis.'),
]
FAQ = [
    ('Como a agenda difere das pessoas com mensagens?', 'Uma ficha salva ocupa a agenda. Uma pessoa com mensagem válida recebida ou entregue conta uma vez no ciclo, mesmo com várias conversas. O limite mensal reinicia no novo ciclo. As fichas seguem a retenção contratada.'),
    ('O chatbot e a memória local consomem créditos de IA?', 'O chatbot segue regras e a memória usa respostas aprovadas. Ambos funcionam sem créditos de IA generativa. Para criar respostas com IA, contrate um agente no Imagine Agentes de IA. A conexão nativa não duplica a licença.'),
    ('Qual é a diferença entre voz, ligações e áudio?', 'O Operador de Voz atende chamadas recebidas no WhatsApp. Ligações com colaboradores habilitam a equipe por número. A transcrição converte mensagens de áudio em texto. Os minutos e a ativação de voz dependem de confirmação.'),
    ('Um número extra aumenta as franquias?', 'Cada plano inclui um número. Números adicionais não ampliam automaticamente pessoas, agenda, chatbot, memória ou automações. Ligações humanas só podem ser habilitadas em números contratados.'),
    ('O que limita uma campanha?', 'Campanhas simultâneas medem quantas podem ficar em andamento. Para enviar, respeite autorização, descadastro, pessoas disponíveis no ciclo, modelos aprovados quando exigidos e as regras e tarifas da Meta. Uma tentativa não comprova entrega.'),
    ('O que acontece se uma mensagem falhar?', 'Saúde dos Contatos está em homologação. A proposta distingue falhas temporárias de permanentes, confere o estado antes de repetir para evitar duplicidade e interrompe tentativas após descadastro ou falha definitiva. A retenção segue o contrato.'),
    ('Posso dividir os envios da API entre sistemas?', 'Cada sistema contratado tem até 10.000 envios próprios por mês. O saldo não se transfere entre sistemas. A API não aumenta os limites de pessoas, de agenda ou da Meta. Um conector gerenciado não soma automaticamente outra API.'),
    ('Quais valores ficam fora do cálculo?', 'Tarifas da Meta variam conforme o uso e ficam à parte. Serviços de terceiros, outras assinaturas e propostas exigem confirmação. Os opcionais de configuração só se aplicam a trabalho novo, com escopo e aceite, sem cobrar duas vezes pelo mesmo serviço.'),
]

ROWS = [
    ('Mensalidade','fee','Mensalidade do plano-base, sem adicionais ou custos da Meta.'),
    ('Números incluídos',1,'Um número por plano. Um número extra não multiplica as franquias.'),
    ('Usuários','users','Pessoas da sua equipe com acesso à central.'),
    ('Departamentos','teams','Setores da operação, como atendimento e vendas.'),
    ('Pessoas com mensagens/mês','people','Cada pessoa conta uma única vez por ciclo se enviar uma mensagem válida ou receber uma mensagem entregue. Dez conversas com a mesma pessoa contam como uma pessoa.'),
    ('Cadastros na agenda','contacts','Fichas armazenadas, mesmo sem mensagens. No Profissional, guardar 20.000 fichas permite movimentar até 2.000 pessoas no ciclo. A agenda de compromissos pertence ao CRM.'),
    ('Fluxos ativos de chatbot','flows','Cada fluxo reúne regras, menus e respostas. Um fluxo pode ser usado em várias conversas.'),
    ('Respostas na memória local','answers','Textos aprovados pela equipe para responder sem gerar conteúdo novo.'),
    ('Automações por ciclo','runs','Execuções internas, como classificar uma solicitação ou encaminhar uma conversa. A franquia não libera disparos.'),
    ('Campanhas simultâneas','campaigns','Campanhas que podem ficar em andamento ao mesmo tempo, respeitando consentimento, modelos e limites da Meta.'),
    ('Central, etiquetas e agenda','Incluídas','Atenda em equipe e organize conversas por assunto.'),
    ('Tarefas e agendamentos','Proposta','Lembretes e retornos estão em avaliação para os três planos.'),
    ('Pesquisa de satisfação','advanced','Proposta em avaliação para Profissional e Escala.'),
    ('Distribuição automática por equipe','advanced','A alocação automática entre atendentes ainda depende de homologação.'),
    ('Integrações Imagine','Sem taxa de conexão','CRM e Agentes exigem assinaturas compatíveis e permissão.'),
]


def info(title, detail):
    return f'<button type="button" class="w-info" aria-label="Entenda {escape(title)}" aria-haspopup="dialog" data-w-title="{escape(title)}" data-w-info="{escape(detail)}">i</button>'


def card(i, p):
    metric = ''.join(f'<div><b>{n(p[key])}</b><span>{title} {info(title,detail)}</span></div>'
                     for title,key,detail in ROWS[4:6])
    c = p['campaigns']
    badge = '<span class="w-badge">Para equipes</span>' if i==2 else ''
    more = ' Pesquisa de satisfação e distribuição automática por equipe em avaliação.' if i>1 else ''
    return f'''<article class="w-card w-plan{' w-pop' if i==2 else ''}">
    <small class="w-over">0{i} / {p['tag']}</small>
    <h3>{p['name']}{badge}</h3><p>{p['lead']}</p>
    <div class="w-price"><span>R$</span> {n(p['fee']//100)} <small>/mês<sup>*</sup></small></div>
    <div class="w-metrics">{metric}</div>
    <ul><li><b>Central em equipe</b> · 1 número</li>
    <li>{p['users']} usuários e {p['teams']} departamentos</li>
    <li>Agenda de contatos e etiquetas</li>
    <li><b>Chatbot visual</b> · {p['flows']} fluxos ativos</li>
    <li><b>Memória local</b> · {n(p['answers'])} respostas</li>
    <li>Automações para organizar a triagem</li>
    <li>{c} {'campanhas simultâneas' if c>1 else 'campanha simultânea'}</li>
    <li>Integrações Imagine sem taxa de conexão</li></ul>
    <p class="w-prop"><b>Em avaliação</b> · Tarefas, agendamento de mensagens e retornos.{more}</p>
    <a class="w-btn" href="#simulador" data-w-plan="{p['id']}">Simular {p['name']} ↗</a></article>'''


def compare(plans):
    def value(key,p):
        if key=='fee':
            return money(p['fee'])
        if key=='advanced':
            return 'Não prevista' if p['id']=='essencial' else 'Proposta'
        return n(p[key]) if key in p else str(key)
    head = ''.join(f'<th scope="col">{p["name"]}</th>' for p in plans)
    rows = ''
    for title,key,detail in ROWS:
        cols = ''.join(f'<td data-name="{p["name"]}">{value(key,p)}</td>' for p in plans)
        rows += f'<tr><th scope="row">{title} {info(title,detail)}</th>{cols}</tr>'
    return f'''<details class="w-compare"><summary>Comparar todos os recursos e limites</summary>
    <table aria-label="Capacidades dos planos"><thead><tr><th scope="col">Recurso</th>{head}</tr></thead>
    <tbody>{rows}</tbody></table></details>'''


def extra(item):
    cost = money(item['price']) if item['price'] else 'Assinatura separada'
    return f'''<article class="w-card w-extra"><small class="w-over">Opcional · {'Preço definido' if item['price'] else 'Outro produto'}</small>
    <h3>{item['name']} {info(item['name'], item['detail'])}</h3>
    <p>{item['lead']}</p><div><strong>{cost}</strong> <small>{item['unit']}</small></div>
    <a class="w-link" href="#simulador" data-w-add="{item['id']}">Incluir na simulação ↗</a></article>'''


def controls(data):
    options = ''.join(f'<option value="{p["id"]}" {"selected" if i==1 else ""}>{p["name"]} · {money(p["fee"])}/mês</option>' for i,p in enumerate(data['plans']))
    rows = ''
    for x in sorted(data['extras'],key=lambda e:e['id']!='number'):
        key=x['id']
        price=money(x['price'])+x['unit'] if x['price'] else x['unit']+' · à parte'
        label=f'<span>{x["name"]}<small>{price}</small></span>'
        if key in ('number','calls','api'):
            control=f'<input type="number" id="w-{key}" min="0" max="999" step="1" value="0" inputmode="numeric">'
        else:
            control=f'<input type="checkbox" id="w-{key}">'
        rows+=f'<label class="w-field">{label}{control}</label>'
    services = ''
    for opt in data['once']:
        cost=money(opt['price'])+' · proposta' if opt['price'] else 'Sob consulta'
        note={'voice':'Requer Operador de Voz','number':'Requer número extra','api':'Requer API'}.get(opt.get('requires'))
        if note:
            cost+=' · '+note
        services+=f'<label class="w-field"><span>{opt["name"]}<small>{cost}</small></span><input type="checkbox" id="w-{opt["id"]}"></label>'
    return f'''<div class="w-card w-controls"><label for="w-plan">Plano mensal</label><select id="w-plan">{options}</select>
    <h3>Adicionais recorrentes</h3>{rows}<p id="w-limit" role="status"></p>
    <details><summary>Serviços e ativações pontuais</summary><p>Propostas opcionais, sujeitas a escopo e aceite. A quantidade segue os números extras ou sistemas escolhidos.</p>{services}</details>
    <button type="button" class="w-link" id="w-reset">Restaurar simulação</button></div>
    <aside class="w-card w-bill"><h3>Resumo do investimento</h3>
    <div id="w-summary" aria-live="polite" aria-atomic="true"></div>
    <button type="button" id="w-review" class="w-btn">Ver resumo para copiar</button>
    <small>Estimativa parcial. Nada será enviado, ativado ou contratado.</small></aside>'''
