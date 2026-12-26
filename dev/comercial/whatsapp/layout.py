"""Composição da página contínua, inserida no main do Comercial Dev."""
from view import SECTIONS, FEATURES, STEPS, JOURNEYS, FAQ, card, compare, money, controls, extra


def render(data, mock):
    links=''.join(f'<a href="#{key}">{text}</a>' for key,text in SECTIONS)
    panels=''.join(f'<article class="w-card"><span class="w-symbol" aria-hidden="true">✦</span><h3>{h}</h3><p>{p}</p></article>' for h,p in FEATURES)
    steps=''.join(f'<article><b>0{i}</b><h3>{h}</h3><p>{p}</p></article>' for i,(h,p) in enumerate(STEPS,1))
    plans=''.join(card(i,p) for i,p in enumerate(data['plans'],1))
    journeys=''.join(f'<article class="w-card"><small class="w-over">0{i} · {k}</small><h3>{h}</h3><p>{p}</p><strong>{result}</strong></article>' for i,(k,h,p,result) in enumerate(JOURNEYS,1))
    extras=''.join(extra(item) for item in data['extras'])
    proposals=''.join(f'<li><span>{a["name"]}</span> <b>{money(a["fee"])}/mês</b></li>' for a in data['proposals'])
    faq=''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQ)
    return f'''<div id="wa837" data-whatsapp="{data['version']}">
<nav class="shell crumb" aria-label="Caminho"><a href="/">Início</a> / <a href="/#solucoes">Soluções</a> / Imagine WhatsApp</nav>
<nav class="w-nav" aria-label="Nesta página"><div class="shell">{links}</div></nav>
<div class="shell w-hero" id="inicio">
<div><div class="w-over">Imagine WhatsApp · A sua operação mais conectada</div>
<h1>Atenda melhor.<br>Organize mais.<br><em>Cresça com controle.</em></h1>
<p>Centralize as conversas da sua empresa. Distribua o atendimento entre equipes, organize retornos e planeje campanhas em um só lugar.</p>
<div class="w-actions"><a class="w-btn" href="#planos">Conhecer planos ↗</a><a class="w-btn w-outline" href="#como-funciona">Descobrir como funciona</a></div>
<div class="w-trust"><span>Atendimento em equipe</span><span>Automações e campanhas</span><span>Integrações Imagine</span></div>
</div>{mock}</div>
<section id="recursos" tabindex="-1"><div class="shell" id="entrega"><div class="w-over">Mais organização para cada conversa</div>
<h2>Tudo o que sua equipe precisa para atender com clareza.</h2>
<div class="w-grid w-four">{panels}</div></div></section>
<section id="como-funciona" tabindex="-1"><div class="shell"><div class="w-over">Como funciona</div>
<h2>Seu WhatsApp comercial em quatro passos.</h2>
<div class="w-grid w-four w-steps">{steps}</div></div></section>
<section id="planos" tabindex="-1"><div class="shell"><div class="w-over">Planos Imagine WhatsApp</div>
<h2>Escolha como sua empresa vai crescer.</h2>
<p>Todos os planos incluem uma central compartilhada. Compare a capacidade mensal e o espaço para guardar seus contatos.</p>
<div class="w-grid">{plans}</div>
<p class="w-note">* <b>Implementação única de {money(data['implementation'])}</b>, cobrada à parte da mensalidade. Tarifas da Meta não incluídas.</p>
{compare(data['plans'])}</div></section>
<section id="jornadas" tabindex="-1"><div class="shell"><div class="w-over">Jornadas e automações</div>
<h2>Enquanto a equipe conversa, os próximos passos ficam organizados.</h2>
<div class="w-grid w-journeys">{journeys}</div>
<p class="w-note">Escolha o objetivo, configure as regras permitidas e teste o fluxo antes de ativar. Os exemplos dependem dos recursos habilitados.</p></div></section>
<section id="adicionais" tabindex="-1"><div class="shell"><div class="w-over">Adicionais</div>
<h2>Acrescente só o que fizer sentido.</h2>
<p>Os preços mensais abaixo estão definidos. Minutos, excedentes e ativações específicas seguem em avaliação. Consulte os detalhes em cada opção.</p>
<div class="w-grid">{extras}</div>
<details><summary>Mais capacidade e serviços em avaliação</summary>
<p>Referências mensais propostas, fora dos totais. Mais fichas na agenda não aumentam a quantidade de pessoas com mensagens por mês.</p>
<ul class="w-list">{proposals}</ul></details></div></section>
<section id="simulador" tabindex="-1"><div class="shell"><div class="w-over">Simulador</div>
<h2>Monte seu plano.</h2><p>Altere as quantidades e veja a mensalidade e o primeiro ciclo. Os adicionais permanecem ao trocar de plano.</p>
<div class="w-sim">{controls(data)}</div></div></section>
<section id="integracoes" tabindex="-1"><div class="shell"><div class="w-over">Ecossistema Imagine</div>
<h2>Conectado aos seus processos.</h2>
<div class="w-grid"><article class="w-card"><small class="w-over">Conexão nativa</small><h3>Imagine CRM</h3>
<p>Acompanhe oportunidades e compromissos. A conexão é sem taxa e a assinatura do CRM é separada.</p><a class="w-link" href="@@CRM@@">Conhecer o CRM ↗</a></article>
<article class="w-card"><small class="w-over">Conexão nativa</small><h3>Imagine Agentes de IA</h3>
<p>Contrate agentes de mensagens no produto Agentes. Conecte um agente compatível sem pagar uma segunda licença pelo vínculo.</p>
<a class="w-link" href="@@AGENTS@@">Conhecer os agentes ↗</a></article>
<article class="w-card"><small class="w-over">API opcional</small><h3>Seu ERP ou loja virtual</h3>
<p>Conecte o sistema próprio por {money(next(x['price'] for x in data['extras'] if x['id']=='api'))}/mês por sistema, com até 10.000 envios exclusivos de cada um por mês.</p>
<a class="w-link" href="#adicionais">Ver adicionais ↗</a></article></div>
<p class="w-note">Conexões exigem autorização e compatibilidade. Outros conectores dependem de homologação por fluxo. Esta página não conecta sistemas.</p></div></section>
<section id="duvidas" tabindex="-1"><div class="shell w-faq" id="perguntas"><div class="w-over">Perguntas frequentes</div><h2>Tudo claro antes de escolher.</h2>{faq}</div></section>
<dialog id="w-dialog" aria-labelledby="w-title" aria-describedby="w-detail"><h3 id="w-title"></h3><p id="w-detail"></p>
<textarea readonly hidden rows="11" aria-label="Resumo da simulação"></textarea><p role="status"></p>
<div class="w-actions"><button type="button" class="w-btn" id="w-close">Fechar</button>
<button type="button" class="w-btn w-outline" id="w-copy" hidden>Copiar resumo</button></div></dialog></div>'''
