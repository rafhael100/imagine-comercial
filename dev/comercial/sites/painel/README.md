# Imagine Sites • Área do cliente no Dev

Painel da Conta para [Sites Dev](https://sites-dev.imaginecomunica.com.br/via-conta/painel). Esta revisão depende da Conta Dev com a [PR #844](https://github.com/rafhael100/imagine-comercial/pull/844) na revisão a32c29e. O ponto de montagem é area24, após o acesso autenticado. Não há site estático alternativo, login novo ou migração do banco.

## Candidato de privacidade para homologação

Não executar os instaladores históricos sobre versões posteriores da Conta. Para integrar, reconciliar as bases do Comercial e do Portal. O modo de revisão é editorial. O Portal continua responsável pela contratação e pela entrega oficial.

O briefing guarda responsável, contato público, finalidade, retenção e compartilhamento. Pendências aparecem na prévia. Os recursos previstos ficam desativados por padrão. A opção de leitura produz uma demonstração separada que guarda a escolha por até 90 dias e só lembra os ajustes permitidos. Não há envio de informações. Outras integrações aguardam adaptadores e testes próprios. Nenhuma política é preenchida com dados da Imagine por padrão.

A aprovação e a conferência exigem o mesmo projeto, revisão, perfil e páginas. Um registro legado precisa ser atualizado para obter nova conferência. O HTML de leitura não executa scripts. A demonstração interativa nunca substitui a revisão da versão publicada.

Testes locais na pasta do painel com `python3 -m unittest test_release test_privacidade` e `node test_privacidade.cjs` com Playwright e Chromium. As respostas de navegação são locais.

## Fluxo

A visão geral orienta o cliente em sete etapas. O briefing define o formato e o domínio pretendido. O cliente descreve a marca, indica materiais autorizados por URL e organiza o conteúdo. Site completo admite páginas internas. One Page e Landing Page têm uma página. O formulário de campanha é ilustrativo.

A simulação de busca atualiza título e descrição. A prévia editorial tem visualização compacta, sem executar código do cliente. A conferência pode voltar para ajustes, com motivo. A aprovação é interna ao Dev e se refere à versão exibida. Editar o conteúdo ou restaurar uma versão exige nova revisão. Pedidos de manutenção têm registro próprio no projeto e podem ser encerrados e reabertos. A lista de entrega não altera DNS ou infraestrutura. O histórico conserva os registros anteriores. O HTML para leitura contém apenas o conteúdo aprovado.

## Limites e separação dos produtos

O Portal mantém os contratos, a confirmação oficial do briefing, o aceite, o atendimento e a entrega. Não há envio de pedido real, ativação, assinatura ou cobrança. O motor de produção da Imagine continua responsável pela implementação técnica. O painel não concede edição de código nem publicação. Não há captura de leads, upload remoto, acesso a CMS, verificação de domínio, integração ativa com o CRM ou dados de tráfego simulados como reais. O Faísca utiliza o recurso visual existente e orientação por etapa. Não há chamada a um agente externo.

## Implementação

- integrar.py verifica a assinatura da rota e adiciona uma condição exclusiva de Sites Dev.
- projeto.py usa o armazenamento versionado existente de projetos com escopo de organização e usuário, transação e prova de sessão. Lê projetos de formato anterior e mantém seu histórico.
- painel.py, painel.css e painel.js reutilizam a estrutura de navegação da Conta e a apresentação do painel do SEO. Nenhuma operação de SEO é herdada.
- ensaios.py cobre fluxos reais no banco temporário com duas empresas e duas identidades fictícias. test_browser.cjs isola o navegador e confere telas responsivas, CSP, controles, rótulos, contraste de texto no desktop, menu, ação de revisão, prévia e arquivos.
- qa.py verifica o pacote fixado, os testes do instalador e a sintaxe do JavaScript. release.py integra a revisão e executa o ensaio com o código da Conta no Dev.

## Ensaio, instalação e reversão

O instalador depende da infraestrutura privada já existente na VPS Dev. O ensaio usa o usuário do serviço e banco temporário. O navegador roda sem privilégios. O modo plan compara a base com a versão reconstruída do SEO, verifica as rotas protegidas e exercita o candidato antes da troca.

O modo apply confere a cópia privada sites-painel-v4.before, troca apenas o código da Conta Dev e verifica a saúde e o acesso anônimo. O reinício da Conta pode encerrar sessões. O modo verify repete os ensaios sobre o conteúdo instalado. Falhas na transição disparam reversão automática quando o arquivo ativo ainda corresponde ao candidato.

Para reversão manual, usar o mesmo release.py verificado com python3 -IB e a ação back na pasta privada da revisão. O instalador recusa arquivos divergentes. A reversão restaura o código anterior e não remove o histórico. Os campos exclusivos do painel novo exigem a versão nova para leitura completa. Não editar projetos novos pela interface antiga enquanto se decide sobre a recuperação.

## Testes locais

A base de ensaio reproduz em isolamento o adaptador instalado na Conta, com os componentes da revisão anterior e dados fictícios. Os cinco testes do instalador passaram. O Chromium avaliou 40 estados, com 211 renderizações em 320, 390, 768, 1.024 e 1.440 px. Não houve acesso externo, erro JavaScript ou rolagem horizontal no ensaio. A validação local não comprova instalação na VPS.
