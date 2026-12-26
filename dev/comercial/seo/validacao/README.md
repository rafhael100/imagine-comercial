# Imagine SEO · pré-avaliação e revisão da seleção no Dev

Etapa incremental da [vitrine v1](../README.md), sobre o código instalado em eb3342a. Mantém a versão comercial 1.0. Esta pasta não hospeda outra aplicação. O Comercial e o Portal Dev compartilham a composição da Conta e o tratamento HTTP de /contratar/api.

## Versão em uso no Comercial Dev em 26/12/2026

A revisão [5417692](https://github.com/rafhael100/imagine-comercial/commit/5417692e0f71fa14073bdc7cc4610f0c90b1ba28) foi instalada e verificada na [rota do Imagine SEO](https://comercial-dev.imaginecomunica.com.br/servicos/seo/). O ensaio sobre a base integral da Conta e a conferência da cópia anterior passaram. O serviço foi reiniciado e os testes de saúde da Conta e dos sete produtos com login único passaram.

- O ensaio do servidor cobriu 306 combinações antes da troca. Após a troca, o teste HTTPS confirmou sete páginas do Comercial, a revisão do Portal, quatro consultas anônimas de simulação e o PDF preliminar.
- Com as respostas HTTPS publicadas, o Chromium repetiu a regressão em oito larguras e o fluxo adicional em quatro. Sem erro JavaScript da aplicação ou rolagem horizontal nos tamanhos testados. O teste de navegação usa respostas reproduzidas e um visitante sintético.
- Em sessão direta do navegador, o exame do HTML de /servicos/seo/ conferiu seis sinais e apontou a URL canônica para revisão. O PDF baixado refletiu o resultado. A escolha pelo Faísca abriu o Essencial. Duas páginas extras e um conteúdo avulso resultaram em R$ 628/mês e R$ 857 iniciais. A auditoria de 60 URLs em site Imagine resultou em R$ 680 uma única vez. A conferência do Portal preservou a política de escopo em ambos os casos.
- A cópia de retorno desta etapa é seo-validacao-v2.before. O comando back do instalador desta revisão restaura a vitrine anterior, com os preços novos. A reversão foi ensaiada em memória. Não foi necessário reverter o Dev.

Sites externos continuam sem leitura remota pela vitrine. A análise de HTML local não autentica o domínio. Auditoria completa, Google, execução nativa, operação de agentes e compra efetiva permanecem fora da homologação desta entrega. Nenhuma liberação de produção.

## O que muda

- integrar.py aplica a extensão somente à base conferida. Usa o catálogo público da vitrine e os pontos de extensão de site81, do guia, da página de revisão do Portal e de respond80. Se algum encaixe mudar, interrompe a montagem. Os ícones decorativos do produto passam a usar SVG em linha.
- analise.html, analise.css e analise.js leem HTML estático em memória. A leitura por URL é restrita a oito caminhos públicos fixos da mesma origem Dev, sem credenciais, redirecionamento ou parâmetros. Arquivos locais devem ser HTML UTF-8 de até 512 KiB. Não há execução do documento, DOM de terceiros, coleta de imagens ou conexão com o domínio externo digitado.
- A composição usa o analisador léxico do [Imagine SEO Engine](https://github.com/rafhael100/imagine-seo-engine/blob/3ff04c5e11823e46b1594b085c3b0512cd0a1bc3/src/head-metadata-attributes.mjs). O preparo baixa o código em revisão imutável e verifica SHA-256. Não há carregamento remoto de código no navegador.
- O resultado mostra título, descrição, quantidade de H1, idioma declarado, configuração de viewport, endereço canônico e sinais de restrição de indexação no HTML. É uma triagem de presença e estrutura. Não avalia relevância, cabeçalhos HTTP, resultados do Google ou posicionamento. O Faísca existente recebe a quantidade de pontos a revisar, sem título, texto, URL ou nome do arquivo.
- portal.py usa o gerador pdf82 da Conta para o resumo solicitado pelo visitante. O corpo da consulta contém apenas origem categórica e sete respostas booleanas. O PDF descreve o resultado informado pelo navegador, sem certificação, coleta de conteúdo ou emissão da auditoria paga.
- resumo.js e resumo.css usam o Portal Dev e o Faísca existentes. O visitante escolhe abrir a simulação em nova aba. A seleção via fragmento inclui modalidade, plano, tipo de site e adicionais. A consulta anônima recalcula os valores em centavos e rejeita preços e propriedades desconhecidas, inclusive permissões de escrita. O retorno explicita que a contratação está bloqueada. A revisão não atualiza o armazenamento do carrinho nem usa o código antigo de compra de SEO.

## Evidências locais de 26/12/2026

Ensaios de engenharia com dados sintéticos em Chromium. O ensaio local recompõe a vitrine e o modelo de Portal disponível para teste. A etapa plan repetiu os testes no código integral da VPS antes da troca.

| Teste | Resultado observado |
| --- | --- |
| Catálogo e política da vitrine | 162 combinações, preços e limites conferidos |
| ensaios.py | 306 combinações do servidor, rejeição de parâmetros indevidos, origens de produto e modo de produção, PDF em memória |
| test_browser.cjs | 1440, 768, 390 e 320 px, HTML com script e imagem externa inertes, falha de leitura, PDF baixado, Faísca, revisão no Portal e carrinho preservado |
| Regressão de ../test_browser.cjs | Oito larguras, 320 a 1440 px. Planos, adicionais, ajuda, âncoras, FAQ, teclado, contraste parcial e largura da página |
| Testes Python | Oito verificações da v1 e quatro de integridade e reversão simulada da extensão |

## Limites do aceite

| Casos do roteiro oficial | Alcance |
| --- | --- |
| T02, T03, T22 | Preços, limites e apresentação cobertos na interface. Condições financeiras verificadas somente em simulação. |
| T04, T06, T08, T10, T11, T12, T17, T23 | Cobertura parcial. Adicionais por escolha, Google opcional, caminhos públicos fixos, sem ação de escrita ou publicação, sem inventar métricas. A validação ponta a ponta dos serviços continua pendente. |
| T01, T05, T07, T09, T13 a T16, T18 a T21, T24, T25 | Auditoria paga, autorização por organização, execução nativa, Google, aceite e pagamento, agentes, capacidade de entrega e demais condições operacionais ainda sem homologação nesta etapa. |

Nenhum teste usa contas Google, credenciais de clientes, pagamento ou criação de pedido. Não há liberação de produção. A ausência de um canal de escrita na vitrine não certifica as permissões dos demais serviços.

## Procedimento manual

1. Verificar o SHA-256 de qa.py e executar `python3 -IB qa.py REVISAO` com o usuário de QA. O diretório seo2-REVISAO10 recebe os componentes por revisão e valida os hashes. Reutiliza Chromium e Playwright da homologação.
2. Na VPS Dev, copiar release.py e os arquivos listados em FILES do instalador para pasta administrativa privada de mesmo nome. Conferir o hash de release.py. Usar `python3 -IB release.py plan PASTA_QA`. A aplicação instalada deve coincidir com a composição v1 e a cópia anterior. A etapa de navegador roda sem privilégios.
3. Na publicação autorizada, `python3 -IB release.py apply PASTA_QA` refaz os ensaios, cria o backup privado seo-validacao-v2.before e reinicia apenas a Conta Dev. Saúde, vitrines e consultas anônimas são verificadas após a troca. Falhas nessas verificações acionam reversão.
4. Conferir `python3 -IB release.py verify` e `python3 -IB qa.py REVISAO live` com o segundo comando sob o usuário de QA. verificar.py lê as respostas HTTPS públicas, emite apenas quatro consultas de simulação e o pedido de PDF sintético. O teste de navegador reproduz as respostas com rede isolada.
5. Para retornar à v1, usar `python3 -IB release.py back` na mesma pasta administrativa. A operação recusa divergências da cópia ou versão ativa, restaura o arquivo anterior e confere o serviço. Não reverte a primeira publicação de SEO, não altera DNS ou dados.

A instalação depende do resultado da conferência do ambiente e de acesso operacional. Um commit desta pasta por si só não atualiza a VPS.
