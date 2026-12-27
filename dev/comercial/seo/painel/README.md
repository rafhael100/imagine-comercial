# Imagine SEO · painel do cliente Dev

Este módulo evolui a rota autenticada do produto em `/via-conta/painel`. Ele depende da Conta Dev, da vitrine com a revisão de valores no Portal, do motor de HTML já incorporado à vitrine e do gerador de PDF do Portal. Não possui servidor, login, carrinho ou cobrança próprios.

## Fluxo

1. Abra a visão geral e cadastre o domínio. A origem do site é declaratória. A indicação de um site nativo não cria vínculo nem dá permissão de escrita.
2. Compare os planos ou a auditoria. A referência comercial e os adicionais salvos são simulações. Revise no Portal pelos valores recalculados no servidor.
3. Registre os temas, concorrentes e páginas. É possível conferir sete sinais do HTML estático por arquivo, até 30 URLs distintas de um domínio. O arquivo é processado no navegador. O formulário persiste somente a URL declarada e os indicadores. A conferência não certifica a origem do arquivo.
4. Abra uma página para os oito critérios editoriais, métricas, versões, arquivo e restauração. As tarefas e pautas passam por rascunho, revisão humana de fontes, decisão e confirmação do recebimento. Um bloqueio afeta somente a atividade indicada.
5. Registre as leituras manuais ou prossiga sem Google. O acompanhamento manual de GEO/AEO é mostrado para Growth e Autoridade. Não há coleta de terceiros.
6. Confira o resumo do período, baixe o diagnóstico e o resumo em PDF ou exporte os registros em JSON, as medições em CSV e os materiais aprovados em TXT.

## Teste e operação

A suíte de operações usa um banco descartável no processo de homologação. O ensaio de navegador recebe apenas renderizações de dados sintéticos. Não há gravação de pedido, criação de contrato, processamento de cobrança, conexão Google ou publicação em site.

- `integrar.py` valida a assinatura de entrada e o código da base antes de instalar o desvio exclusivo para SEO no Dev.
- `projeto.py` usa o histórico versionado da Conta. Novos registros usam espaços próprios no mesmo armazenamento por empresa e usuário. A escolha do domínio não substitui a identidade autenticada.
- `painel.py`, `painel.css` e `painel.js` compõem a interface, os relatórios e os downloads.
- `ensaios.py`, `test_browser.cjs` e `test_release.py` verificam as operações, o navegador e a reversão. O ensaio local com componentes R24, Portal e Comercial passou em 40 estados e cinco larguras de 320 a 1440 px. A prova na base da VPS é separada.
- `qa.py` confere o conteúdo de uma revisão fixa sem privilégios. O instalador manual `release.py` exige ambiente Dev, versão anterior conhecida e arquivos verificados. O modo `plan` ensaia a integração e o navegador. O modo `apply` repete os ensaios, confere o backup, troca apenas o código do serviço da Conta e verifica saúde e rotas. `verify` repete a conferência do código instalado e os ensaios em isolamento. A sessão compartilhada pode expirar.
- Para reverter, execute `python3 -IB release.py back` na pasta privada da versão instalada no Dev. A operação só prossegue se o código e o backup corresponderem às versões previstas. O painel anterior continua lendo suas páginas e ignora os registros adicionais. Não apague históricos. A transição restaura a versão anterior se a saúde ou as verificações HTTP falharem na instalação.

## Limites da homologação

O cadastro Dev não habilita uma assinatura. O plano salvo não provisiona entregas, usuários ou direitos de uso. Ainda faltam o ciclo integrado com eventos validados do Portal, o encerramento com sua janela de exportação, as conexões OAuth, as operações nativas autorizadas, as rotinas dos agentes, a conferência automatizada da qualidade, as entregas de auditoria contratada e a gestão interna de custos. Os estados do painel não simulam a execução dessas operações. A ajuda usa o material do Faísca e regras locais por etapa. Não envia texto a um modelo de IA.
