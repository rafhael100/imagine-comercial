# Imagine Social — Integração LinkedIn e Perfil da Empresa no Google

**Versão:** 1.0 — orientação para implementação pelo Work  
**Data:** 23/12/2026  
**Situação:** especificação; integrações, credenciais e liberações ainda precisam ser diagnosticadas e implementadas.  
**Objetivo:** permitir que clientes autorizem a Imagine a publicar conteúdos previamente aprovados em suas páginas empresariais do LinkedIn e unidades do Perfil da Empresa no Google, pelo mesmo fluxo de gestão utilizado para Facebook e Instagram.

## 1. Decisões de produto e limites

A operação será online, conduzida pelos sistemas e agentes da Imagine, sem reuniões. O cliente conecta seus canais, acompanha pendências, aprova conteúdos e consulta resultados no Portal. O Faísca orienta essa jornada; decisões que exigem consentimento permanecem com o cliente.

Esta expansão contempla **LinkedIn Company Pages** e **Perfil da Empresa no Google — Google Business Profile, ou GBP**. Perfil pessoal do LinkedIn, anúncios, mensagens privadas, comentários, respostas a avaliações, gestão de reputação e alterações cadastrais no Google ficam em escopos próprios.

Os preços, quantidades, revisões e condições da [definição comercial v1.0](https://github.com/rafhael100/imagine-comercial/blob/main/docs/social/Imagine-Social-Definicao-Comercial-v1.0.md) permanecem como referência aprovada. Este documento **não inclui automaticamente os novos canais nos planos vigentes**, cujo escopo aprovado contempla Facebook e Instagram. A aplicação do adicional de distribuição já previsto na v1.0 aos novos canais, a quantidade de páginas/unidades e eventuais condições de pacote precisam de definição específica antes da venda.

Um conteúdo-base poderá originar versões para até quatro canais contratados, conectados e compatíveis. Essas versões serão apresentadas antes da aprovação. Preservar a separação da v1.0: uma mesma criação continua sendo um conteúdo original; as publicações são contadas separadamente por canal e destino. Essa contagem não inclui automaticamente distribuição extra no preço do contrato. Conteúdo-base, variante e entrega por página/unidade são entidades técnicas distintas; o número de jobs ou destinos não recalcula automaticamente o consumo de criações do plano.

## 2. Três aprovações independentes

| Camada | Quem autoriza | O que permite |
|---|---|---|
| Aplicativo e API | LinkedIn ou Google | Uso dos produtos, escopos e capacidade liberados para o aplicativo da Imagine. |
| Conexão do cliente | Pessoa com acesso adequado ao recurso | Acesso OAuth e vínculo das páginas/unidades escolhidas à empresa e marca corretas. |
| Conteúdo | Aprovador autorizado, com registro no Social/Portal | Publicação da versão, mídia, legenda, destino e agendamento apresentados. |

Conectar uma conta não aprova conteúdos futuros. Aprovar uma peça no Facebook não autoriza sua publicação no LinkedIn ou Google. O sistema deverá verificar as três camadas aplicáveis antes de cada envio e apresentar claramente qual delas está pendente.

## 3. Responsabilidades dos componentes

Os nomes abaixo representam responsabilidades; o Work deverá localizar seus responsáveis reais no código antes de escolher arquivos, serviços ou migrações.

| Componente | Responsabilidade proposta |
|---|---|
| Imagine Conta | Identidade, sessão e participação do usuário nas empresas. |
| Imagine Portal/Social | Conexão dos canais, seleção de destinos, calendário, versões, aprovações e resultados. |
| Backend de integrações | OAuth, credenciais, descoberta de recursos, permissões e comunicação com provedores. |
| Fila e workers | Agendamento, validação anterior ao envio, execução, conciliação e registro por destino. |
| Faísca | Explicações e encaminhamento de pendências por ações autenticadas e autorizadas. |

Faísca não receberá senhas, códigos de autorização, tokens nem segredos. Uma solicitação em conversa não deverá ignorar permissões ou substituir o registro explícito da aprovação exigida.

## 4. Jornada de conexão do cliente

1. O cliente entra na Imagine Conta e seleciona a empresa e a marca que administra.
2. Em **Canais conectados**, escolhe conectar LinkedIn ou Perfil da Empresa no Google. A tela informa finalidade, acesso solicitado e responsável pelo vínculo.
3. O backend inicia o fluxo OAuth para aquela sessão, empresa, marca e provedor. Autenticação e consentimento ocorrem no domínio oficial da plataforma.
4. No retorno, o backend valida o contexto, troca o código por credenciais e verifica os escopos efetivamente concedidos.
5. O sistema lista páginas ou contas/unidades elegíveis. O cliente escolhe explicitamente quais recursos vincular à empresa indicada no Portal.
6. O backend confirma o acesso ao recurso escolhido e as capacidades necessárias. Somente então registra o vínculo como apto às operações verificadas.
7. O Portal mostra nome, destino, estado, pendências e ações de reconectar ou desconectar. A conexão não dispara publicação de teste em uma página real.

Administrar várias empresas na mesma conta externa não autoriza misturar seus recursos. O servidor deverá recusar identificadores manipulados ou incompatíveis com o vínculo escolhido, inclusive quando enviados fora da interface.

A reconexão deverá ser transacional: validar a nova credencial e revalidar o acesso aos destinos antes de promovê-la. Autorizar com outra conta externa não poderá substituir ou reatribuir silenciosamente vínculos existentes. Cancelamento ou falha durante uma nova conexão não poderá apagar silenciosamente uma conexão anterior válida. O cliente receberá uma orientação objetiva, como escolher outra conta, obter a função necessária ou reconectar.

## 5. LinkedIn: acesso, recursos e renovação

O Work deverá verificar aplicativo, titularidade, produto **Community Management API**, permissões aprovadas e nível de acesso. Planejar **Development** para homologação dentro de seus limites e solicitar **Standard** para a operação pretendida, conforme critérios vigentes. Testes e preparação não equivalem à liberação comercial em escala. A aprovação do provedor não é garantida. Login pelo LinkedIn, isoladamente, não habilita publicação empresarial. [S1], [S2]

Para publicar como organização, a referência de Posts utiliza `w_organization_social`. O autorizador precisa de função compatível na página. O Work deverá confirmar os endpoints de descoberta e verificação de capacidade e justificar escopos administrativos ou de leitura adicionais. Não solicitar permissões de anúncios apenas por conveniência. [S2], [S3]

Os nomes de funções podem variar entre respostas de descoberta e tabelas de publicação. Não codificar equivalências apenas pelo nome exibido: confirmar a capacidade efetiva de criar publicação orgânica na organização, conforme API e acesso disponíveis.

A descoberta de organizações utiliza `GET /rest/organizationAcls?q=roleAssignee`, com paginação e vínculos `state=APPROVED`. Confirmar a capacidade de publicação orgânica, por exemplo pela ação `ORGANIC_SHARE_CREATE` em `/rest/organizationAuthorizations`, conforme acesso disponível. A documentação de ACL menciona escopos administrativos de leitura e escrita, mas sua disponibilidade depende do produto: Community Management normalmente requer `rw_organization_admin` para essas operações. Confirmar o conjunto concedido; não prometer `r_organization_admin` para qualquer aplicativo. [S14], [S15], [S2]

Perfis pessoais e `w_member_social` não substituem este escopo empresarial. Definir formatos suportados a partir da Posts API e registrar a versão adotada e a data de revisão; documentos, múltiplas imagens e outros formatos precisam de mapeamento próprio. [S3]

A renovação programática depende da habilitação do aplicativo. Não presumir que toda integração recebe refresh token. Quando não houver renovação disponível, ou a credencial for revogada, solicitar nova autorização pelo Portal. Não prometer conexão permanente. [S4]

## 6. Google: aprovação, amplitude do acesso e unidades

O Work deverá verificar o projeto Google Cloud, a aprovação de acesso às Business Profile APIs e os requisitos do cliente OAuth. A análise de acesso à API e a eventual verificação de marca/escopos do OAuth são processos distintos; a classificação dos escopos e exigências aplicáveis deverá ser confirmada no Console. Acesso ao Google Ads não substitui esse acesso. [S5], [S6]

A candidatura à API exige que o solicitante administre um Perfil da Empresa verificado e ativo há pelo menos 60 dias, próprio ou de cliente, com website associado. **Esse requisito de candidatura da Imagine não estabelece uma espera de 60 dias para cada futuro cliente.** [S5]

Cada negócio precisa atender às regras de elegibilidade do Perfil da Empresa. Negócios exclusivamente online não são, em geral, elegíveis; verificar regras e exceções aplicáveis. A operação online da Imagine não impede gerenciar clientes elegíveis com autorização adequada. [S7]

O escopo `https://www.googleapis.com/auth/business.manage` concede acesso amplo à gestão de perfis; não é uma permissão limitada a publicar posts. A escolha de uma unidade no Portal **não reduz nativamente o alcance do token OAuth**. A interface deverá explicar essa amplitude, e o backend limitará ações aos recursos selecionados, à empresa correta e à funcionalidade contratada. [S8]

Na descoberta, distinguir contas, unidades e identificadores de publicação. Não presumir que todas as APIs usam o mesmo host, versão ou representação de recurso. O Work deverá documentar o mapeamento atual e verificar os campos obrigatórios de cada operação.

O cliente autorizará a plataforma Imagine; este projeto não deve exigir que cada cliente crie seu próprio projeto Cloud nem oferecer um proxy genérico da API para programas de terceiros. A automação deverá respeitar consentimento prévio e específico, documentado no fluxo de aprovação. [S9]

Começar pelos formatos de postagem efetivamente suportados, como atualização, evento ou oferta, conforme o caso. Não transportar automaticamente Stories, Reels, carrosséis ou posts de produto para uma função supostamente equivalente. Validar mídia, campos e chamada para ação antes de apresentar a versão ao cliente. [S10]

### Operações de referência para os conectores

| Operação | Endpoint de referência e cuidado |
|---|---|
| LinkedIn — descobrir páginas | `GET https://api.linkedin.com/rest/organizationAcls?q=roleAssignee`; paginar e validar o vínculo aprovado. |
| LinkedIn — confirmar capacidade | `GET https://api.linkedin.com/rest/organizationAuthorizations`; montar a consulta oficial para a organização, membro e ação orgânica. |
| LinkedIn — publicar | `POST https://api.linkedin.com/rest/posts`; autor deve ser a organização selecionada. |
| Google — descobrir contas | `GET https://mybusinessaccountmanagement.googleapis.com/v1/accounts`; seguir a paginação. |
| Google — descobrir unidades | `GET https://mybusinessbusinessinformation.googleapis.com/v1/accounts/{accountId}/locations`; fornecer `readMask` e paginar. |
| Google — publicar | `POST https://mybusiness.googleapis.com/v4/accounts/{accountId}/locations/{locationId}/localPosts`; confirmar o vínculo entre conta e unidade. |

Os caminhos são referências para implementar adaptadores, não chamadas prontas com credenciais. A descoberta do Google usa produtos v1 distintos da publicação v4. No LinkedIn, configurar uma versão ainda suportada no cabeçalho `LinkedIn-Version` e o protocolo `X-Restli-Protocol-Version: 2.0.0`, sem fixar indefinidamente a versão de um exemplo. [S3], [S14], [S15], [S16], [S17], [S18]

## 7. Requisitos de OAuth e proteção de credenciais

Adotar bibliotecas estabelecidas e os fluxos oficiais dos provedores. O Work deverá aplicar os controles abaixo como requisitos da implementação, adaptados à arquitetura encontrada. [S8], [S11]

- Cadastrar callbacks HTTPS exatos por ambiente. App IDs, domínios e URLs reais serão levantados; exemplos não poderão virar configuração de produção.
- Gerar `state` único, com expiração e uso único, associado no servidor à sessão, usuário, empresa, marca, provedor e retorno esperado. Rejeitar ausência, divergência e reutilização.
- Confirmar a autorização do usuário na empresa tanto no início quanto no retorno. Nunca confiar apenas em `tenant_id` ou destino recebido do navegador ou de um agente.
- Trocar o código no servidor. Aplicar PKCE quando suportado e indicado pelo fluxo oficial adotado.
- Guardar segredos e tokens em armazenamento seguro do servidor, protegido em repouso e em trânsito, com acesso restrito e isolamento entre empresas.
- Não expor tokens ou segredos em URLs, navegador, prompts, repositórios, telemetria ou logs. O código OAuth pode chegar na query do callback; mascarar esse código e a URL completa nos registros.
- Registrar escopos concedidos e validar permissões reais. Consentimento parcial não pode ser tratado como autorização integral.
- Usar referências internas de credencial nos demais serviços; evitar copiar o segredo para cada job.
- Definir retenção, revogação e descarte dos dados necessários. Auditoria deverá conter identificadores e resultados, sem credenciais ou coleta desnecessária.

Falta de aprovação de API não autoriza contornar o processo por coleta de senha, automação de login ou compartilhamento de credenciais do cliente.

## 8. Dados mínimos e estados

Os nomes de entidades são ilustrativos. Reutilizar contratos existentes quando compatíveis; documentar migração e reversão quando houver alteração estrutural.

| Registro | Conteúdo mínimo |
|---|---|
| Conexão | Empresa, marca, provedor, autorizador, referência da credencial, escopos, vencimentos, estado, datas e última verificação. |
| Destino autorizado | Conexão, empresa, marca, ID externo da página/unidade, conta superior quando necessária, nome e capacidades confirmadas. |
| Conteúdo e variante | Empresa, marca, conteúdo-base, canal, destino, versão imutável, mídias, legenda, links e campos específicos. |
| Aprovação | Empresa, marca, aprovador, origem do aceite, momento, versão, arquivos, legenda, destino, canal, data/hora/fuso e alcance da autorização. |
| Publicação | Variante aprovada, job, controle de duplicidade, tentativas, estado, ID/link remoto e erros sanitizados. |

Manter o estado do aplicativo separado do estado da conexão do cliente. Para a conexão, distinguir: não conectada; autorização em andamento; seleção pendente; conectada; permissão insuficiente; reconexão necessária; desconectada.

Um selo “conectado” não deverá ocultar incapacidade de publicar. A interface exibirá a função disponível e a pendência correspondente. Datas técnicas serão armazenadas de forma consistente; o agendamento mostrará o fuso configurado para o cliente.

## 9. Renovação, perda de acesso e desconexão

Renovar credenciais somente quando o provedor e a habilitação permitirem. No Google, solicitar acesso offline conforme o fluxo oficial quando necessário para trabalhos autorizados sem o usuário presente. Tratar vencimento, revogação e necessidade de novo consentimento como eventos normais. [S8], [S12]

Sincronizar renovações concorrentes, preservar credenciais válidas diante de falhas e atualizar com segurança o refresh token quando houver substituição. Não sobrescrever um segredo válido com resposta incompleta.

Revogação, perda de função ou recurso indisponível suspendem os envios afetados. Faísca informa a ação necessária pelo sistema. Reconectar não autoriza publicar automaticamente conteúdos cujo horário já passou: aplicar a política de tolerância explicitamente aprovada ou solicitar novo agendamento.

Desconectar impede novos envios daquele vínculo e cancela ou bloqueia jobs pendentes. Tentativas já em trânsito exigem conciliação. Publicações anteriores não são removidas automaticamente.

Se uma credencial externa servir a vários vínculos, distinguir desconexão de um recurso e revogação global. Os efeitos sobre outras empresas deverão ser deliberados e visíveis; nunca revogar silenciosamente todas as conexões de uma conta ao remover apenas uma unidade.

## 10. Conteúdo-base, adaptações e aprovação

O fluxo editorial será: conteúdo-base, adaptação por canal, validação técnica, apresentação das versões e aprovação explícita. Exemplo: uma campanha pode usar composição visual semelhante nos quatro canais, mas legenda profissional no LinkedIn e resumo com chamada adequada no Google.

Para a primeira entrega, priorizar imagem e texto no LinkedIn e publicação `STANDARD` no Google. A matriz abaixo orienta as adaptações; formatos adicionais só ficam disponíveis depois de implementados e homologados.

| Material de origem | LinkedIn empresarial | Perfil da Empresa no Google |
|---|---|---|
| Arte estática e legenda | Imagem com texto adaptado; fazer upload e usar a URN de mídia retornada. | Imagem, resumo e CTA compatível com a unidade. |
| Carrossel | Avaliar documento ou `MultiImage`; são estruturas próprias. O tipo `Carousel` da Posts API é patrocinado. | Preparar uma versão específica; não existe equivalência automática de carrossel. |
| Reel ou Story | Vídeo ou outra adaptação somente quando suportada e exibida antes do aceite. | Preparar atualização compatível; não anunciar publicação de Reel ou Story nativo. |
| Evento ou oferta | Tratar conforme o formato e conteúdo implementados. | Usar o tipo correspondente somente com datas, condições e campos validados antes do aceite. |

Para mídia em `LocalPost`, a referência admite `sourceUrl`; o arquivo deve estar acessível ao provedor pelo período necessário, sem expor credenciais de API. `CALL` não recebe URL de CTA; `callToAction` é ignorado em `OFFER`. Validar esses casos no adaptador para que a prévia represente o resultado possível. [S3], [S13]

O cliente verá um cartão com prévias por canal/destino e poderá aprovar todas as versões apresentadas ou somente algumas. O aceite em lote deverá registrar individualmente cada variante, seu arquivo, legenda, destino, canal, data e horário. Se houver várias unidades, todas deverão estar identificadas.

O Portal/Social mantém o registro central da aprovação. Se o fluxo vigente permitir aceite pelo WhatsApp, preservar a origem e vincular a ação ao aprovador autorizado, à empresa/marca e às versões exatas apresentadas. Uma mensagem sem contexto suficiente não deverá liberar um lote por inferência.

Uma variante não aprovada permanecerá bloqueada sem impedir os demais destinos aprovados. Ausência de resposta não será aprovação. Uma nova variante para outro canal exigirá seu próprio aceite, ainda que derivada de material já aprovado.

O job publicará a versão imutável aprovada. Alterações posteriores em conteúdo, arquivo, legenda, destino ou agendamento exigirão nova aprovação, salvo condição específica previamente autorizada e registrada que cubra aquela mudança. O editor não poderá substituir silenciosamente o material já aprovado.

Limitações de formato deverão aparecer antes do aceite. Não cortar texto, trocar mídia, gerar resumo ou alterar chamada para ação depois da aprovação para contornar erro do provedor.

## 11. Agendamento, execução e resultado por destino

Para o MVP, manter a agenda e a fila no servidor Imagine como fonte de verdade, operando com o navegador fechado. Não criar simultaneamente um agendamento nativo para o mesmo conteúdo e destino. Essa é uma escolha de arquitetura: a referência atual do Google contém `scheduledTime`; seu uso futuro exigirá decisão explícita sobre confirmação, cancelamento e sincronização. Não afirmar ausência universal de agendamento nas APIs. [S13]

Antes de enviar, o worker verifica vínculo, permissões, versão aprovada, destino, horário, mídia e ausência de sucesso anterior. Controle de concorrência deve impedir dois workers de executar simultaneamente o mesmo job. Uma chave interna de deduplicação não garante, sozinha, execução única no provedor.

Cada canal/unidade terá resultado próprio: agendado, enviando, em processamento quando observável, publicado confirmado, falha, resultado incerto ou cancelado. Sucesso no LinkedIn não confirma Google, nem justifica republicar LinkedIn quando apenas Google falhar.

Repetir apenas falhas recuperáveis conhecidas, com limite e espera compatíveis com o provedor. Expiração, falta de permissão, rejeição de conteúdo e erro de configuração exigem tratamento específico.

**Timeout após envio pode significar publicação realizada sem resposta recebida.** Colocar a tentativa em conciliação, consultar identificadores/resultados disponíveis e impedir retry cego. Nova tentativa depende de evidência de ausência de publicação, idempotência realmente suportada ou resolução explícita do caso. Se permanecer incerto, exibir essa condição.

No Google, distinguir `PROCESSING`, `LIVE` e `REJECTED`; `LIVE` é o estado documentado de publicação visível. `SCHEDULED` e `RECURRING`, se encontrados na conciliação, não devem ser confundidos com publicação imediata concluída. [S13]

No LinkedIn, guardar o resultado de criação e o identificador retornado pela Posts API, inclusive `x-restli-id` quando fornecido. Separar evidência de criação de eventual verificação posterior de estado/visibilidade. Consultar o post para conciliação exige o escopo de leitura e a capacidade efetivamente concedidos na versão adotada; `w_organization_social` não prova autorização de leitura. Se a API não permitir confirmar o resultado, manter a limitação explícita. [S3]

Guardar ID e link remoto quando retornados. Diferenciar requisição aceita, processamento e publicação confirmada quando o provedor oferecer essa informação; não apresentar sucesso apenas porque uma chamada foi iniciada.

## 12. Sequência de implementação pelo Work

1. **Diagnóstico:** localizar código, autenticação, empresas, banco, fila, armazenamento, observabilidade e integração Meta. Inventariar aplicativos, permissões, ambientes e proprietários, sem registrar segredos.
2. **Liberações:** verificar requisitos de LinkedIn e Google; preparar configurações, políticas e demonstrações exigidas. Registrar pendências externas sem declarar a integração pronta.
3. **Fundação:** implementar contratos, vínculos, estados, armazenamento seguro, callback, renovação e isolamento.
4. **Experiência do cliente:** conexão, seleção de recursos, mensagens de erro, reconexão e desconexão; integrar Faísca às ações autorizadas.
5. **Editorial e publicação:** variantes, prévias, aprovação em lote/parcial, validação, fila, resultados e conciliação.
6. **Homologação:** executar os critérios abaixo com recursos autorizados de teste e dados de duas empresas; verificar regressão de Facebook/Instagram.
7. **Liberação controlada:** disponibilizar os canais conforme acesso aprovado, contrato, critérios de aceite e procedimento de reversão. Registrar limitações conhecidas.

Não criar publicações reais apenas para testar disponibilidade sem autorização correspondente. Se faltar credencial, titularidade ou aprovação externa, concluir o que puder ser validado e registrar exatamente o impedimento.

## 13. Critérios de aceite

| ID | Cenário e resultado esperado |
|---|---|
| A01 | As três aprovações possuem evidência própria; nenhuma isoladamente permite envio. |
| A02 | `state` ausente, divergente, expirado ou repetido é rejeitado sem alterar conexão válida. |
| A03 | Troca de sessão, usuário, empresa, marca ou provedor no callback não conclui o vínculo. |
| A04 | Descoberta pagina os recursos e usa os campos obrigatórios. Uma conta com vários recursos exige seleção explícita; destino de outra empresa/marca é recusado também no backend. |
| A05 | Google informa a amplitude de `business.manage`; chamadas manipuladas para unidades não vinculadas são bloqueadas. |
| A06 | Login com escopo insuficiente ou função incompatível apresenta pendência e não marca publicação como disponível. |
| A07 | Cancelamento e erro OAuth preservam dados válidos anteriores; nenhum segredo aparece nos logs ou respostas. |
| A08 | LinkedIn sem renovação habilitada segue reconexão; Google sem refresh válido não entra em ciclo infinito. |
| A09 | Revogação, perda de função e desconexão interrompem envios pendentes; outros vínculos mantêm comportamento definido. |
| A10 | Aprovar apenas LinkedIn e Instagram não libera Google ou Facebook. Lote registra todos os destinos e versões. |
| A11 | Mudança fora de autorização prévia específica invalida o aceite afetado. O worker usa a versão autorizada; tolerância de execução não autoriza editar conteúdo ou agendamento. |
| A12 | Formato incompatível é barrado antes do aceite; não existe adaptação silenciosa após aprovação. |
| A13 | Agendamento funciona com navegador fechado, no fuso correto, respeitando cancelamento e concorrência. |
| A14 | Reinício do worker não duplica uma publicação confirmada; controles locais e limitações remotas ficam demonstrados. |
| A15 | Timeout com envio possivelmente recebido gera resultado incerto e conciliação, sem reenvio automático cego. |
| A16 | Sucesso em um destino e falha em outro geram resultados independentes, sem repetir o sucesso. |
| A17 | Reconexão após horário vencido não publica fora das condições de agendamento autorizadas. |
| A18 | Auditoria recupera conteúdo, aprovador, destino e resultado sem expor credenciais; Facebook/Instagram preservam o fluxo vigente. |

## 14. Entrega e decisões pendentes

O Work entregará alterações revisáveis, migrações quando necessárias, instruções de configuração sem segredos, evidências dos critérios, lista de escopos utilizados, versões das APIs e procedimento de operação/reconexão. Documentará o que foi implementado, homologado e efetivamente liberado.

Antes da oferta comercial, definir quantidade de páginas/unidades por contrato e aplicação do adicional existente ou de outras condições aprovadas para a expansão, preservando a separação entre criações e distribuições. Antes da produção, confirmar aplicativos, titularidade, domínios, callbacks, ambientes, retenção e tolerância de atraso. Esses itens não deverão ser inventados para completar a configuração.

## 15. Referências oficiais

Referências verificadas para esta documentação em 23/12/2026. Revalidar requisitos e versões durante a implementação.

- [S1 — LinkedIn: Community Management API][S1]
- [S2 — LinkedIn: acesso e permissões][S2]
- [S3 — LinkedIn: Posts API][S3]
- [S4 — LinkedIn: renovação programática][S4]
- [S5 — Google: pré-requisitos de acesso][S5]
- [S6 — Google: verificação de escopos OAuth][S6]
- [S7 — Google: elegibilidade do Perfil da Empresa][S7]
- [S8 — Google Business Profile: OAuth][S8]
- [S9 — Google Business Profile: políticas da API][S9]
- [S10 — Google Business Profile: publicação de posts][S10]
- [S11 — LinkedIn: authorization code flow][S11]
- [S12 — Google: OAuth para aplicações web][S12]
- [S13 — Google: referência de LocalPost][S13]
- [S14 — LinkedIn: acesso a organizações por função][S14]
- [S15 — LinkedIn: autorização por capacidade][S15]
- [S16 — Google: listar contas][S16]
- [S17 — Google: listar unidades][S17]
- [S18 — Google: criar publicação local][S18]

[S1]: https://learn.microsoft.com/en-us/linkedin/marketing/community-management/community-management-overview
[S2]: https://learn.microsoft.com/en-us/linkedin/marketing/increasing-access
[S3]: https://learn.microsoft.com/en-us/linkedin/marketing/community-management/shares/posts-api
[S4]: https://learn.microsoft.com/en-us/linkedin/shared/authentication/programmatic-refresh-tokens
[S5]: https://developers.google.com/my-business/content/prereqs
[S6]: https://developers.google.com/identity/protocols/oauth2/production-readiness/sensitive-scope-verification
[S7]: https://support.google.com/business/answer/13763036?hl=pt-BR
[S8]: https://developers.google.com/my-business/content/implement-oauth
[S9]: https://developers.google.com/my-business/content/policies
[S10]: https://developers.google.com/my-business/content/posts-data
[S11]: https://learn.microsoft.com/en-us/linkedin/shared/authentication/authorization-code-flow
[S12]: https://developers.google.com/identity/protocols/oauth2/web-server
[S13]: https://developers.google.com/my-business/reference/rest/v4/accounts.locations.localPosts

[S14]: https://learn.microsoft.com/en-us/linkedin/marketing/community-management/organizations/organization-access-control-by-role
[S15]: https://learn.microsoft.com/en-us/linkedin/marketing/community-management/organizations/organization-authorizations/organization-authorizations
[S16]: https://developers.google.com/my-business/reference/accountmanagement/rest/v1/accounts/list
[S17]: https://developers.google.com/my-business/reference/businessinformation/rest/v1/accounts.locations/list
[S18]: https://developers.google.com/my-business/reference/rest/v4/accounts.locations.localPosts/create
