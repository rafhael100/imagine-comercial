# Imagine SEO v1.0 no Comercial Dev

[Endereço de homologação](https://comercial-dev.imaginecomunica.com.br/servicos/seo/) · 26/12/2026

## Atualização da vitrine

A revisão [5417692](https://github.com/rafhael100/imagine-comercial/commit/5417692e0f71fa14073bdc7cc4610f0c90b1ba28) foi instalada no Dev. Consulte [pré-avaliação, PDF, revisão no Portal e reversão atual](validacao/README.md). O registro abaixo descreve a primeira instalação, anterior à extensão. Para reverter apenas a extensão, use o procedimento de validacao.

## Diagnóstico

A rota ativa usava a oferta antiga de R$ 240, formulário de pedido e o guia comum. A vitrine Dev é composta por site81, product81 e basepage89 no serviço compartilhado da Conta. O conteúdo de main por si só não instala essa aplicação. A referência gráfica é Imagine_SEO_Pagina_Comercial_v01.html, com as decisões do pacote oficial v1.0. Este diretório contém uma extensão dos componentes já implantados.

## Componentes

- integrate.py acrescenta a composição apenas em Dev. Mantém navegação global, idiomas, carrinho, rodapé, Portal, login e nonce. A projeção pública do catálogo inclui o novo preço na página inicial, no comparativo e no guia. O catálogo de cobrança catalog80 e os contratos anteriores permanecem intactos.
- view.py compõe banner.html, beneficios.html, escopo.html, simulador.html e perguntas.html. seo.css usa a identidade Imagine e reserva espaço para o acionador existente do Faísca. Não há documento HTML independente.
- catalog.json traz apenas dados comerciais públicos em centavos. seo.js separa recorrência, serviços avulsos e propostas. A seleção inicial apresenta Growth e site externo, sem extras. Trocar a modalidade limpa todos os adicionais. Copiar o resumo exige ação do visitante. A revisão do escopo não grava pedidos.
- guide.js estende o Faísca R89 na mesma janela. O visitante pode escolher um objetivo e levar o plano sugerido ao simulador. O endereço de pré-avaliação só passa por uma verificação de formato no navegador. O guia recebe a etapa, sem a URL. O painel é ilustrativo.

## Rastreabilidade das 31 decisões

| Decisões | Cobertura na vitrine e limites da entrega |
| --- | --- |
| 01 a 05 | Duas modalidades. Essencial R$ 399, Growth R$ 899 e Autoridade R$ 1.590 por mês. Um domínio. Sem taxa obrigatória nem desconto permanente para Sites. |
| 06 a 10 | Regras de renovação e cancelamento, ferramentas incluídas, relatórios, auditoria de R$ 490 e adicionais com aceite. Execução financeira reservada ao Portal. |
| 11 a 15 | Prazos, revisão, pendências, mudança de plano, adaptação à capacidade do site e ausência de promessa de posição. |
| 16 a 20 | Google opcional em leitura, frequências comparadas, triagem ilustrativa, exportação e ausência de crédito da auditoria. Ainda sem OAuth, rastreamento ou exportação operacional. |
| 21 a 25 | Responsabilidade por pendências, distinção entre recomendação e aplicação, escopo do Sites, qualidade e privacidade. Nenhum conector de escrita, publicação ou instalação. A auditoria nunca altera sites. |
| 26 a 29 | Papéis do Comercial, Conta, Portal, SEO, Sites e Agentes preservados. Rotinas dos agentes, ciclo de vida, supervisão e custos administrativos ficam fora do cliente e pendem de validação operacional. |
| 30 e 31 | Página contínua, catálogo, testes e etapas de liberação. A entrega da vitrine não homologa os serviços conectados. |

## Publicação no Dev em 26/12/2026

A [revisão eb3342a](https://github.com/rafhael100/imagine-comercial/commit/eb3342a49c0f59f57bb7c96e73ee92d2e006669c) foi instalada na [vitrine SEO do Dev](https://comercial-dev.imaginecomunica.com.br/servicos/seo/) após validação da base ativa, do manifesto e do candidato renderizado na VPS. A operação conferiu o backup antes da troca. O serviço compartilhado da Conta Dev ficou ativo. A verificação seguinte encontrou a mesma versão e preservou os arquivos.

- HTTPS passou na página de SEO, início, comparação, WhatsApp, CRM, Social e Performance. No navegador, início e comparação exibiram R$ 399/mês como preço de entrada. Nenhuma das três páginas verificadas visualmente conservou a oferta de R$ 240.
- Na VPS, 162 combinações de preço e oito testes Python passaram. O Chromium testou tanto o candidato quanto a resposta pública obtida por HTTPS após a instalação. Foram verificadas oito larguras, de 320 a 1440 px, com a rede adicional bloqueada. Não houve erros de JavaScript da página, envios operacionais ou rolagem horizontal do documento.
- Na sessão direta do navegador, o Faísca explicou a verificação local de formato e encaminhou a escolha ao Essencial. A revisão de um site de terceiros mostrou R$ 628 recorrentes e R$ 857 iniciais, com execução pela equipe do cliente. A auditoria com um bloco extra mostrou 60 URLs, R$ 680 uma única vez e mensalidade zero. Conferidos também o comparativo e a resposta do FAQ sobre posicionamento.
- O ensaio real da vitrine não executa auditoria de domínio, escrita em sites, OAuth, agente de operação, contratação ou pagamento. Esses fluxos permanecem pendentes de homologação independente.

Para reproduzir ou reverter a instalação, usar a revisão de código acima. O registro posterior é apenas documental. A volta foi testada em simulação, sem retirar a página instalada do ar.

## Ensaios antes da instalação

Na reconstituição local dos componentes do Comercial foram usados dados sintéticos. O ensaio da versão exata que está na VPS é uma verificação adicional obrigatória do instalador.

| Procedimento | Resultado local |
| --- | --- |
| node test_costs.cjs | 162 combinações, preços, quantidades, formato de URL e escopo passaram. Essencial com duas páginas extras soma R$ 628/mês. Um conteúdo avulso leva a referência inicial a R$ 857. Auditoria mais 30 URLs soma R$ 680. |
| python3 -B -m unittest test_dev test_release | Oito testes passaram, incluindo composição, integridade, conflito de versão, instalação e reversão simuladas. |
| test_browser.cjs com HTML público via stdin | Chromium em 1440, 1365, 1095, 1024, 768, 390, 375 e 320 px. Passaram 10 âncoras, 15 linhas de comparação, 16 perguntas, simulador, revisão, Faísca, teclado, rótulos e contraste de texto em fundos sólidos. Sem rolagem horizontal do documento, erros JS ou requisições operacionais detectadas. Carrinho sintético preservado. |
| Isolamento do Dev | Oito rotas em três configurações fora do Dev ativo tiveram respostas idênticas antes e depois na base local. Catálogo transacional preservado. |

A verificação automatizada de acessibilidade é parcial. Não substitui testes com leitores de tela. Os testes da vitrine não comprovam a política de autorização de um backend de SEO futuro.

## Publicação manual e reversão

1. Confirmar a VPS Dev, a revisão imutável da branch e o SHA-256 de qa.py. Preparar os arquivos com python3 -IB qa.py REVISAO, sem privilégios, na pasta privada de QA com Chromium e Playwright já instalados. O script confere o manifesto e executa os testes locais.
2. Instalar uma cópia dos componentes verificados e de release.py em pasta privada de operação seo-REVISAO10, do administrador. Conferir o hash do instalador. Executar python3 -IB release.py plan PASTA_QA_DA_REVISAO. A base, os pontos de integração, as rotas e a renderização candidata são verificados antes da troca. O navegador é executado sem privilégios e recebe só HTML público.
3. Para a publicação autorizada usar python3 -IB release.py apply PASTA_QA_DA_REVISAO. O comando repete a validação, cria e confere a cópia privada seo-v1.before e substitui apenas o arquivo de aplicação. Reinicia o serviço compartilhado da Conta Dev e confere saúde e HTTPS. Sessões Dev podem expirar.
4. Conferir com python3 -IB release.py verify e, sem privilégios, python3 -IB qa.py REVISAO live. O segundo comando obtém a resposta HTTPS publicada e a exercita em Chromium com requisições adicionais bloqueadas. Complementar com inspeção do navegador conectado ao Dev.
5. Em caso de falha após a troca, a transição tenta restaurar a base, reiniciar e conferir as rotas. Para retorno manual usar python3 -IB release.py back na mesma pasta privada. O comando recusa uma alteração concorrente. Se houver uma versão posterior, revisar a diferença antes de qualquer restauração.

Sem liberação de produção ou alteração em DNS, Meta, credenciais, dados de clientes, contratos, faturamento ou integrações operacionais. Permanecem pendentes os testes de elegibilidade e auditoria reais, Google em leitura, execução nativa autorizada, relatórios, agentes, termos e aceite central, validação econômica e operacional.
