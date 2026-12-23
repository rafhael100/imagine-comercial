# Imagine — Guia mestre para implementação pelo Work

> **Publicação no GitHub — 23/12/2026.** Consolidação da versão 1.0. Referências por assunto: [Social](../social/Imagine-Social-Definicao-Comercial-v1.0.md), [catálogo JSON](../social/Imagine-Social-Catalogo-v1.0.json) e [Operador de Voz](https://github.com/rafhael100/imagine-ai-agents/blob/main/docs/operador-de-voz/Imagine-Operador-de-Voz-Especificacao-Work-v1.0.md). A cópia pública omite somente o diagnóstico histórico de uma conta específica de WhatsApp; preserva preços, escopos, requisitos e decisões pendentes.

> **Complemento para o Work — 23/12/2026:** ler também [Imagine Social — integração LinkedIn e Perfil da Empresa no Google](../social/Imagine-Social-LinkedIn-Google-Implementacao-Work-v1.0.md). O complemento registra a direção técnica de conectar Páginas de empresas e unidades autorizadas pelo cliente, preparar versões por canal antes do aceite e publicar com rastreabilidade. Preserva esta consolidação comercial v1.0: novos canais, limites de ativos e eventuais adicionais não estão automaticamente incluídos nos preços ou contratos existentes. A documentação não confirma implementação nem aprovação de aplicativos pelas plataformas.

**Versão:** 1.0  
**Data:** 23/12/2026  
**Fuso:** America/Sao_Paulo  
**Titular das decisões:** Rafhael Lopes Melo, Imagine Comunicação Digital  
**Finalidade:** preservar as definições aprovadas do Imagine Social e orientar a implementação futura do atendimento por voz da Imagine e das empresas contratantes.

## Resultado esperado

O Imagine Social deve ser comercializado conforme os planos e limites consolidados neste guia, com operação executada por agentes de IA e interação do cliente pelos sistemas. O módulo de voz deve permitir que o Faísca atenda os clientes da Imagine e que outras empresas contratem seus próprios operadores, utilizando a mesma base tecnológica com isolamento entre empresas.

Esta entrega é documental. Os preços do Social foram aprovados para registro. O atendimento por voz foi especificado para implementação posterior. Nenhuma publicação de catálogo, implantação, migração de número, contratação de fornecedor, chamada ou envio de mensagem decorre automaticamente da existência destes arquivos.

## Decisões a preservar

| ID | Decisão | Situação |
|---|---|---|
| DEC-01 | A rotina dos serviços da Imagine será conduzida por agentes de IA; o cliente interage pelos sistemas | Diretriz do usuário |
| DEC-02 | Não haverá reuniões humanas nos planos do Social, inclusive na implantação | Aprovada |
| DEC-03 | Presença R$ 890/mês; Crescimento R$ 1.490/mês; Autoridade R$ 2.290/mês; implantação R$ 490 por marca | Aprovada para documentação e implementação posterior |
| DEC-04 | Preservar 8/12/16 conteúdos originais, 4/8/12 telas de Stories e 0/2/4 Reels, com composição fixa | Aprovada |
| DEC-05 | Publicação exige aceite expresso da versão e escopo correspondentes | Preservada |
| DEC-06 | Faísca deve poder receber chamadas de WhatsApp e atuar nos sistemas por ferramentas autorizadas | Requisito a implementar e homologar |
| DEC-07 | Projetar o atendimento por voz também para empresas clientes | Direção de produto solicitada |
| DEC-08 | Operador de voz integrado aos produtos Imagine WhatsApp e Imagine Agentes de IA, com Conta, Portal e Financeiro comuns | Arquitetura recomendada |
| DEC-09 | Valores, franquias, excedentes e simultaneidade comercial do módulo de voz | Ainda não definidos |
| DEC-10 | Atendimento interno e contratado por terceiros devem usar a mesma base com isolamento por empresa | Requisito técnico proposto |

O nome “Imagine Operador de Voz” e os perfis Recepção, Atendimento e Operação são sugestões de organização do produto. Não representam planos tarifados aprovados. O cliente da plataforma pode configurar o nome e a voz do operador da própria empresa; Faísca permanece como identidade do atendimento da Imagine.

## Como utilizar os arquivos

Este guia reúne integralmente a definição do Social e a especificação de voz. Os documentos Word correspondentes oferecem uma leitura separada por assunto. O arquivo `Imagine-Social-Catalogo-v1.0.json` registra os valores e as franquias em estrutura utilizável pelo desenvolvimento, com preços em centavos inteiros.

O JSON é referência de negócio, não um script de implantação nem garantia de compatibilidade com o banco atual. O Work deve mapear seus campos ao catálogo existente. Não importar diretamente sem conferir esquema, migrações e versão. Valores nulos representam decisões pendentes; nunca devem virar preço zero, gratuidade ou autorização implícita.

Em caso de divergência, conferir a decisão correspondente e corrigir os artefatos antes de publicar. A vigência de cada contrato deve continuar associada à versão efetivamente aceita pelo cliente. Não converter contratos antigos apenas pela semelhança de nome ou preço.

## Orientação inicial ao executor

1. Ler este guia e identificar os repositórios, serviços e instruções efetivamente disponíveis na sessão de implementação.
2. Conferir o estado atual dos sistemas e das contas por leitura. Informações históricas deste documento não substituem esse diagnóstico.
3. Trabalhar no ambiente remoto ou Dev autorizado na sessão, preservando dados e serviços existentes. O padrão do projeto é uso do ambiente em nuvem; não pressupor acesso ao computador pessoal.
4. Implementar sobre a estrutura existente sempre que adequada, mantendo a autenticação Imagine Conta, a administração por empresa e a Central Financeira.
5. Separar funcionalidades prontas, parcialmente prontas e ausentes. Uma tela, simulação ou chamada que toca não comprova a conclusão de um fluxo.
6. Executar testes com dados de homologação e contatos de teste autorizados. Registrar o resultado observável no sistema de destino.
7. Aplicar as autorizações válidas da sessão de execução. Critérios técnicos de validação não devem gerar pedidos repetidos de confirmação para ações já autorizadas.

## Sequência recomendada de implementação

**Primeiro, catálogo e jornada do Social.** Versionar planos, preços, composição e adicionais; conferir Comercial, contratação, contrato, Financeiro e painel. Substituir reuniões por briefing e acompanhamento no sistema. Preservar os contratos vigentes e a política de aceite por versão.

**Depois, operação autônoma do Social.** Implementar ou completar estratégia, produção, revisão independente, aprovação, publicação e conferência por rede. Dados pendentes devem continuar pendentes; o painel não pode transformar ausência de informação em resultado zero ou sucesso.

**Em paralelo quando houver independência, preparação da voz.** Diagnosticar o número e o modo de conexão, confirmar elegibilidade, mapear a central existente e selecionar transporte e provedor. Preparar configuração por empresa, ferramentas autorizadas e medição sem efetuar chamadas fora do escopo autorizado.

**Em seguida, fluxo de voz completo no piloto.** Receber chamada, conversar com áudio bidirecional, autenticar quando necessário, consultar um projeto e registrar uma solicitação real de homologação. Conferir o estado no painel, inclusive após queda da chamada ou repetição de evento.

**Por fim, comercialização para empresas clientes.** Validar a separação entre duas empresas, o vínculo de cada número, as bases de conhecimento, as configurações, o consumo e as faturas. A oferta paga depende de tabela e regras de consumo definidas. O desenvolvimento dos campos e dos testes pode avançar antes de preencher esses valores comerciais.

## Quando considerar uma entrega concluída

A conclusão deve identificar o que foi alterado, o ambiente, a versão, os testes executados e as pendências. Os critérios detalhados de cada módulo estão nas seções seguintes. Devem existir evidências de coerência dos preços, da versão aprovada de conteúdo, da publicação por rede quando autorizada, do áudio nos dois sentidos, da autorização de ações e da ausência de acesso cruzado entre empresas.

O executor deve fornecer os caminhos reais dos repositórios e componentes alterados, parâmetros necessários por ambiente, instruções de operação e procedimento de reversão. Segredos não entram nos documentos, nas capturas nem nos logs de entrega.

## Decisões comerciais ainda abertas

As condições gerais do Social que já existirem devem ser identificadas antes de pedir novas definições. Onde não houver regra aprovada, registrar a pendência: cancelamento, reajuste, calendário de cobrança, pró-rata, saldo de entregas, pausas, descontos e prazos operacionais.

Para voz, continuam abertas a implantação, a mensalidade, a franquia, o arredondamento, os excedentes, a simultaneidade, o teto de gasto e a política de dados. Essas pendências não alteram os preços aprovados do Social. Também não autorizam o Work a inventar uma oferta paga de voz.

## Texto sugerido para iniciar a futura tarefa no Work

> Use este guia como referência das decisões do Imagine Social e do operador de voz. Comece pelo diagnóstico do código e das integrações existentes, preserve os valores e limites aprovados, e prepare a implementação no ambiente Dev que estiver autorizado nesta sessão. Documente a evidência de cada fluxo e as decisões ainda pendentes. A atuação no número comercial, a publicação externa e os testes com contatos devem respeitar o escopo de autorização vigente. Não interprete preços de voz em branco como gratuidade nem altere contratos atuais automaticamente.

## Parte I — Definição comercial do Imagine Social


## Imagine Social — Definição comercial e operação autônoma

**Versão:** 1.0  
**Data da decisão:** 23/12/2026  
**Fuso de referência:** America/Sao_Paulo  
**Responsável pela definição:** Rafhael Lopes Melo, Imagine Comunicação Digital  
**Situação:** definição comercial aprovada para documentação; implementação e publicação pendentes de validação no Work.

### 1. Finalidade e autoridade deste documento

Este documento consolida os planos, valores, entregas e regras de operação do Imagine Social aprovados nesta conversa. A orientação final de Rafhael é que a Imagine opere seus serviços de forma autônoma, com agentes de IA e interação do cliente pelos sistemas. Não haverá reuniões humanas na rotina dos planos, inclusive na implantação.

A aprovação registrada autoriza salvar esta definição e preparar sua implementação posterior. Este arquivo não comprova que o catálogo foi alterado, que uma integração está habilitada ou que a oferta já está publicada. O Work deverá conferir o estado atual dos sistemas, implementar os requisitos e registrar evidências de validação antes de apresentar uma funcionalidade como disponível.

O nome comercial utilizado aqui é **Imagine Social**, correspondente ao produto de gerenciamento de redes sociais. Os valores deste documento substituem as sugestões anteriores desta conversa para a nova definição comercial. Valores encontrados em homologações antigas não definem os preços desta versão e não devem ser aplicados como tabela vigente por inferência.

O arquivo `Imagine-Social-Catalogo-v1.0.json` acompanha este documento como representação estruturada. Os preços estão em centavos inteiros, em reais. Havendo divergência entre arquivos, a publicação deve aguardar a correção da inconsistência; nenhum agente deve escolher silenciosamente um valor.

### 2. Posicionamento do produto

O cliente contrata um serviço de planejamento, produção, aprovação, publicação e acompanhamento de conteúdo. A plataforma, o Faísca e os agentes necessários à execução das entregas fazem parte da experiência contratada. O cliente não precisa adquirir outro produto apenas para fornecer o briefing, acompanhar seu calendário ou aprovar uma peça.

Cada assinatura atende **uma marca**, com **um perfil do Instagram e uma página do Facebook**, compartilhando a mesma linha editorial. Outra marca, público ou operação editorial exige dimensionamento próprio. Uma unidade adicional da mesma marca poderá ser atendida por um adicional de distribuição quando não exigir uma nova estratégia e quando a operação no canal estiver validada.

A comunicação comercial deve destacar organização, execução e transparência. O sistema deve distinguir conteúdos produzidos de publicações realizadas por rede. Metas comerciais orientam o planejamento; vendas, alcance, seguidores ou retorno financeiro não são entregas garantidas.

### 3. Planos e valores aprovados

| Entrega mensal | Presença | Crescimento | Autoridade |
| --- | ---: | ---: | ---: |
| Mensalidade | R$ 890,00 | R$ 1.490,00 | R$ 2.290,00 |
| Conteúdos originais para o feed | 8 | 12 | 16 |
| Artes estáticas, dentro do total | 6 | 6 | 8 |
| Carrosséis, dentro do total | 2 | 4 | 4 |
| Reels, dentro do total | 0 | 2 | 4 |
| Stories derivados, em telas adicionais | 4 | 8 | 12 |
| Rodadas de ajustes por peça | 1 | 1 | 2 |
| Planejamento editorial | Mensal | Mensal | Mensal, com campanhas temáticas |
| Acompanhamento | Resumo mensal | Análise mensal e recomendações | Análise mensal e revisão quinzenal das campanhas |
| Reuniões humanas | Nenhuma | Nenhuma | Nenhuma |
| Implantação única por marca | R$ 490,00 | R$ 490,00 | R$ 490,00 |

**Presença:** destinado à marca que precisa manter os perfis organizados e comunicar seus serviços e diferenciais com constância. O Faísca conduz o briefing e as solicitações pelo sistema; o cliente acompanha o calendário e o resumo mensal.

**Crescimento:** opção principal a destacar na vitrine com a indicação “Recomendado”. Combina conteúdo educativo, serviços, provas sociais e ofertas, com dois Reels mensais. A análise mensal coleta prioridades e apresenta recomendações para o próximo ciclo dentro da plataforma.

**Autoridade:** amplia o volume, inclui quatro Reels e acrescenta revisão quinzenal das campanhas. O trabalho editorial pode organizar sequências sobre um serviço, casos e campanhas temáticas. A palavra “Autoridade” descreve o posicionamento pretendido; não estabelece garantia de resultado.

Os formatos têm composição definida. O cliente não poderá converter automaticamente todas as peças de um plano em vídeos. Trocas de composição dependerão de regra comercial futura ou proposta específica, registrada antes da execução.

### 4. Como contar as entregas

#### 4.1 Conteúdo original e distribuição

Uma peça criada e publicada no Instagram e no Facebook conta como **um conteúdo original** e **duas publicações, uma em cada rede**. O painel deverá mostrar esses conceitos separadamente. A distribuição prevista nas duas redes não duplica o número de criações incluídas.

O publicador deverá manter a situação de cada rede. Uma publicação bem-sucedida no Instagram não comprova publicação no Facebook. Falhas, pendências e comprovantes deverão permanecer identificáveis por conteúdo, versão e canal.

#### 4.2 Carrosséis

Cada carrossel inclui até **cinco telas, contando a capa**. Um carrossel completo consome uma unidade do formato na composição do plano. Materiais maiores exigem orçamento ou regra adicional; não há conversão automática de uma unidade em um documento extenso.

#### 4.3 Stories

As franquias de quatro, oito e doze são contadas **por tela**, com adaptação dos conteúdos do próprio mês. Uma sequência de três telas consome três unidades. Elas são adicionais ao total de conteúdos originais do feed, mas não correspondem a novas campanhas inteiramente independentes.

Cobertura de eventos, bastidores diários e produção presencial não integram esta operação. O cliente pode enviar seus próprios registros para utilização autorizada no conteúdo, respeitando os limites do plano.

#### 4.4 Reels

Os Reels incluem vídeo final de até **45 segundos**, roteiro simples, orientação de gravação, cortes, legendas e capa. A base será material organizado enviado pelo cliente, com até **cinco minutos de material bruto por vídeo**, ou recursos autorizados adequados ao formato contratado.

A oferta própria será online e não terá captação presencial. Locução profissional contratada, animações complexas e produção audiovisual especial ficam fora do pacote. A geração de um vídeo integralmente por IA não deve ser tratada como ilimitada ou equivalente a uma edição simples sem que seu consumo tenha sido validado.

### 5. Implantação online e cobrança

A implantação única de **R$ 490,00 por marca** compreende briefing guiado, diagnóstico inicial, organização dos acessos, conexão dos perfis, definição da linha editorial e do tom de comunicação, configuração dos modelos visuais e preparação do primeiro calendário.

O cliente poderá interromper e retomar as etapas pelo sistema. O Faísca solicitará dados faltantes e explicará pendências. Não haverá reunião de implantação. Os modelos visuais partirão da identidade existente; criação de logotipo ou identidade visual completa terá escopo separado.

A implantação e a primeira mensalidade serão cobradas **antes do início da produção**. Os ciclos seguintes serão pagos antecipadamente. Valores de entrada:

| Plano | Implantação | Primeira mensalidade | Total inicial |
| --- | ---: | ---: | ---: |
| Presença | R$ 490,00 | R$ 890,00 | R$ 1.380,00 |
| Crescimento | R$ 490,00 | R$ 1.490,00 | R$ 1.980,00 |
| Autoridade | R$ 490,00 | R$ 2.290,00 | R$ 2.780,00 |

O planejamento inicial considera **90 dias**, com revisão mensal. Isso não cria uma fidelidade de 90 dias ou de 12 meses. Não foram definidos nesta decisão desconto automático, parcelamento padrão, regra de reajuste, multa, pró-rata, vencimento fixo, acumulação de entregas ou tratamento de créditos não utilizados.

O Work deverá conferir as condições gerais já existentes na Imagine e registrar quais dependem de definição antes da contratação pública. A primeira mensalidade do Social não terá carência de 90 dias por herança de condições de outro produto.

### 6. Aprovação, revisões e alterações

O fluxo manterá **aprovação expressa do cliente** antes da publicação. A operação autônoma da Imagine não representa autorização para publicar qualquer nova peça sem aceite. O cliente aprova uma versão identificável de um conteúdo, com as redes e a programação correspondentes.

O prazo de referência para retorno do cliente será de **dois dias úteis**. A ausência de resposta mantém a pendência e pode exigir reagendamento. Silêncio não equivale a aprovação. A nova data deve aparecer no sistema, com histórico da mudança.

Cada peça permite uma rodada de ajustes nos planos Presença e Crescimento e duas no Autoridade. A rodada corresponde a observações consolidadas dentro do briefing aprovado. **Correções de erros da Imagine não consomem rodada.** Mudança de direção após aprovação gera uma nova demanda, com escopo e eventual cobrança apresentados antes de executar.

Um pedido de alteração deve preservar o histórico e produzir nova versão quando modificar a peça. O publicador não poderá usar o aceite de uma versão anterior para uma versão alterada. Se houver publicação agendada, a solicitação deverá indicar se a alteração foi recebida a tempo, se o agendamento foi suspenso e o que ainda depende de confirmação da rede.

Arquivo, legenda, rede e programação devem corresponder ao aceite registrado. Uma alteração posterior nesses elementos exige nova confirmação ou uma autorização expressa previamente registrada que cubra exatamente a mudança. Reagendar não concede autorização para publicar uma peça ainda pendente de aprovação.

Nenhum adicional será cobrado apenas porque um agente identificou uma necessidade. O cliente deverá receber a descrição, o preço e a forma de aceite da contratação adicional.

### 7. Operação conduzida pelos agentes

| Etapa | Responsabilidade e condição de avanço |
| --- | --- |
| Contratação | Registrar plano, preço e versão comercial; confirmar o pagamento pelo sistema competente |
| Briefing | Faísca coleta dados e materiais, pede o que falta e organiza referências aprovadas |
| Planejamento | Agente de estratégia prepara pauta e calendário dentro da composição contratada |
| Produção | Agentes criam os formatos previstos utilizando informações e recursos autorizados |
| Revisão | Agente revisor e verificações objetivas conferem dados, marca, links, formato e limites |
| Aprovação | Cliente aprova ou pede ajustes na versão apresentada |
| Agendamento | Publicador utiliza apenas a versão aprovada e registra a programação por rede |
| Conferência | Sistema verifica o resultado e associa comprovante ou pendência ao canal |
| Análise | Agente consolida dados existentes, identifica lacunas e prepara recomendações |
| Atendimento | Faísca consulta o mesmo histórico e registra solicitações pelos canais habilitados |

A revisão não pode consistir somente em pedir ao agente criador que declare sua própria resposta correta. O processo deve comparar a peça com dados aprovados pelo cliente, como nome, preço, promoção, endereço, serviço e identidade visual, além de requisitos objetivos de publicação.

O sistema deverá evitar informações comerciais inventadas, repetição indevida de tarefas e publicação duplicada. Cada operação deverá ter registro suficiente para mostrar qual versão foi processada, a origem da autorização e o resultado confirmado.

A rotina dos contratos será automatizada. Monitoramento e manutenção técnica da plataforma continuam necessários, sem transformar cada cliente em uma fila de execução humana.

### 8. Pendências e recuperação de falhas

Informação incompleta deverá gerar uma pergunta ao cliente. Permissão expirada deverá gerar orientação de reconexão. Falha temporária poderá gerar nova tentativa dentro de um limite definido na implementação. Conteúdo reprovado na validação deverá voltar à etapa de correção.

Quando uma operação não puder ser concluída com segurança, o estado deverá permanecer pendente ou bloqueado, com uma explicação útil. O agente não poderá declarar “publicado”, “pago” ou “alterado” apenas porque enviou uma solicitação a outra ferramenta.

Uma falha em uma rede não deverá apagar a confirmação válida de outra. Retentativas precisarão distinguir uma tentativa não concluída de uma resposta que se perdeu depois de uma ação efetivamente realizada.

Estados de referência para o conteúdo: **briefing pendente, planejado, em produção, em revisão, aguardando aprovação, ajustes solicitados, aprovado, agendado, publicado e bloqueado por pendência**. O Work poderá adaptar os nomes à implementação existente, preservando as distinções e a rastreabilidade.

### 9. Adicionais documentados

| Adicional | Preço de referência aprovado | Escopo |
| --- | ---: | --- |
| Arte estática extra | R$ 90,00 | Uma peça com legenda |
| Carrossel extra | R$ 160,00 | Até cinco telas, incluindo a capa |
| Reel extra | R$ 250,00 | Até 45 segundos, com material fornecido dentro dos limites definidos |
| Stories derivados extras | R$ 120,00 | Pacote de quatro telas adaptadas de conteúdos existentes |
| Distribuição em perfil adicional | A partir de R$ 250,00/mês | Mesma marca e linha editorial, sujeito à operação validada no canal |
| Gestão de comentários públicos | A partir de R$ 790,00/mês | Uma verificação por dia útil e até cem respostas públicas no mês |

O atendimento de comentários será executado por agentes de IA conforme esta diretriz de operação. A frequência de uma verificação por dia útil não corresponde a acompanhamento contínuo ou resposta imediata. Atendimento comercial por mensagem, SAC, crise ou plantão exigirá escopo próprio.

Os preços “a partir de” representam um piso de referência, não autorização para contratar qualquer volume pelo mesmo valor. O sistema deverá apresentar o preço final e o escopo antes do aceite. Não há franquia de minutos de voz embutida nesses adicionais.

### 10. Relação com os demais produtos

**Imagine Performance** cuidará da gestão de anúncios. A verba de mídia será separada da mensalidade do Social. Peças já produzidas poderão ser aproveitadas quando adequadas, cobrando apenas trabalho adicional efetivamente contratado.

**Imagine WhatsApp** organizará o canal de atendimento. **Imagine CRM** acompanhará oportunidades, propostas e vendas. **Imagine Agentes de IA** fornecerá funções e automações adicionais contratadas. Essas relações descrevem a arquitetura do produto; uma integração só será anunciada como disponível depois de validada.

O Faísca básico necessário para utilizar e acompanhar o Social estará incluído. Atender clientes da própria Imagine é uma aplicação interna da experiência dos produtos. Vender um operador de voz para atender o público de outra empresa será uma oferta própria vinculada ao Imagine WhatsApp e aos Agentes de IA.

Essa oferta de voz está documentada separadamente. Não há preço, franquia de minutos, simultaneidade comercial ou taxa de implantação de voz aprovados por este documento. Nenhum agente poderá completar esses campos com valores sugeridos anteriormente para outro serviço.

### 11. Relatórios e custos do modelo autônomo

Os relatórios deverão separar entregas, publicações por rede, indicadores das redes e resultados comerciais. Receita, venda e oportunidade só serão apresentadas como confirmadas quando houver registro e evidência correspondente. Dados ausentes permanecerão identificados como pendentes; zero só será utilizado quando representar um valor efetivamente apurado.

A simulação anterior de seis, dez e quinze horas humanas mensais deixa de fundamentar a margem destes planos. O novo acompanhamento econômico deve medir modelos de IA, imagens, vídeos, tentativas de geração, revisões, infraestrutura, armazenamento, integrações, manutenção, tributos e cobrança. Voz terá medição própria quando habilitada.

Manter os preços aprovados não comprova uma margem específica. A produção deverá ser acompanhada em ciclos reais para avaliar custo por cliente, por formato e por entrega concluída. Ganhos de automação não transformam as franquias em produção ilimitada.

### 12. Orientações para implementação pelo Work

O Work deverá identificar o catálogo e os fluxos já existentes antes de editar. Esta definição não autoriza recriar dados de clientes, substituir históricos ou presumir que exemplos de homologação são contratos reais.

O catálogo deverá registrar valor, moeda, periodicidade, composição de formatos, implantação, adicionais e versão. O pedido e o contrato deverão guardar uma fotografia da oferta aceita. A mesma informação precisa ser exibida de forma coerente no Comercial, no Portal, no Financeiro e no painel do Social.

Novas contratações poderão utilizar esta versão depois da implantação validada. **Contratos vigentes não deverão ser reprecificados automaticamente.** Renovações ou mudanças de plano precisarão seguir as condições aplicáveis e registrar a versão aceita. Nomes antigos, como “Premium”, não devem ser convertidos automaticamente em um dos novos planos apenas por semelhança de valor.

Antes de publicar a oferta, validar pelo menos: soma dos formatos, cobrança correta da implantação, ausência de reuniões nos textos, aprovação vinculada à versão, impossibilidade de publicação sem aceite, contagem de Stories por tela, separação de resultados por rede e apresentação correta dos adicionais “a partir de”.

### 13. Critérios de aceite desta definição

1. Os três planos exibem exatamente R$ 890,00, R$ 1.490,00 e R$ 2.290,00 por mês.
2. A implantação de R$ 490,00 é apresentada antes da contratação e cobrada uma vez por implantação da marca.
3. Os formatos somam 8, 12 e 16 conteúdos originais, sem duplicar Instagram e Facebook na contagem.
4. Stories, carrosséis, Reels e ajustes exibem seus limites de forma compreensível.
5. Não há reunião inicial, mensal ou quinzenal oferecida como entrega humana.
6. O acompanhamento mensal ou quinzenal acontece por agentes e fica acessível no sistema.
7. O cliente aprova uma versão; alteração posterior não herda esse aceite automaticamente.
8. Ausência de resposta mantém a pendência e admite reagendamento, sem aprovação tácita.
9. O catálogo de voz para outras empresas não recebe um preço inventado ou herdado do Social.
10. A conclusão da implementação é acompanhada de evidências e não é inferida deste documento.

### 14. Decisões que permanecem abertas

Precisam de definição ou conferência no contexto vigente: regras de cancelamento e reajuste; início e vencimento dos ciclos; eventual pró-rata; uso de entregas não consumidas; pausa e reativação; descontos e parcelamentos; prazos de execução e atendimento; datas de lançamento; canais adicionais; limites operacionais de consumo e todos os valores do operador de voz.

Esses itens não impedem a documentação dos planos aprovados, mas não devem ser preenchidos silenciosamente pelo Work. Quando uma condição existente for reutilizada, sua origem e sua aplicação ao Social deverão ser explicitadas no resultado da implementação.

### 15. Origem e referências

**Fonte da decisão comercial:** conversa com Rafhael Lopes Melo em 23/12/2026. Rafhael aprovou a estrutura, retirou reuniões e definiu operação autônoma por agentes. Em seguida, autorizou salvar as definições e os valores dos planos e pediu documentação da voz para implementação posterior pelo Work.

**Referências de pesquisa utilizadas na formulação inicial:** páginas comerciais consultadas em 23/12/2026. Elas apoiaram a análise de posicionamento, mas não são fonte normativa dos preços da Imagine:

- [GrowBoost — Gestão de redes sociais](https://www.growboostmarketing.com.br/servicos/gestao-redes-sociais)
- [Plano Conjunto — Proposta de Social Media](https://planoconjunto.com/proposta-social-media-br)
- [BYB — Agência de Social Media](https://byb.ag/agencia-de-social-media/)

**Histórico de versão:** versão 1.0 registra a definição aprovada e a correção para operação autônoma. Atualizações futuras deverão preservar a versão e a origem das condições aceitas em cada contrato.


## Parte II — Operador de voz para a Imagine e empresas clientes

## Imagine Operador de Voz

### Especificação de produto e orientação de implementação para o Work

**Versão:** 1.0  
**Data:** 23/12/2026, horário de Brasília  
**Responsável pelo produto:** Rafhael Lopes Melo, Imagine Comunicação Digital  
**Estado:** definição documentada para implementação futura. Integração, homologação e lançamento comercial pendentes.  
**Escopo desta entrega:** documentação. Não representa implantação, habilitação de conta, migração de número, envio de mensagens ou realização de chamadas.

### 1. Decisões e limites desta versão

A Imagine deve operar seus serviços de rotina por agentes de IA. O cliente interage pelos sistemas, sem reuniões humanas obrigatórias no briefing, na produção ou no acompanhamento. O Faísca será a interface de atendimento da Imagine; a voz deve compartilhar contexto, permissões e solicitações com os canais escritos.

O primeiro caso de uso é receber chamadas de clientes pelo WhatsApp empresarial da Imagine. O cliente liga, o Faísca se identifica como assistente virtual, entende a necessidade, consulta informações permitidas e registra ou encaminha ações aos sistemas. Cada ação precisa ter resultado verificável.

O usuário também propôs comercializar esse atendimento para outras empresas. Esta especificação incorpora uma arquitetura multiempresa desde o início, com o atendimento interno da Imagine como primeiro ambiente de validação. A mesma base tecnológica atenderá operadores contratados por clientes, com configuração, dados, número empresarial e consumo próprios.

| Item | Situação registrada |
|---|---|
| Operação rotineira autônoma, interação pelos sistemas e ausência de reuniões | Diretriz do usuário |
| Documentar o atendimento do Faísca por voz para implementação posterior pelo Work | Solicitado pelo usuário |
| Oferecer operadores de voz para empresas clientes | Direção de produto incorporada à documentação |
| Integração do módulo com Imagine WhatsApp e Imagine Agentes de IA | Arquitetura recomendada nesta especificação |
| Preço, implantação, franquia, excedentes e simultaneidade comercial | Pendentes de definição; nenhum valor aprovado |
| Disponibilidade atual do número comercial e atendimento autônomo concluído | Não confirmados nesta entrega |
| Chamadas de saída para contatos e publicação em produção | Fora da execução desta tarefa |

O nome comercial sugerido é **Imagine Operador de Voz**. O Faísca é a identidade do atendimento da Imagine; uma empresa contratante poderá configurar outro nome, voz e apresentação. A criação de uma nova aplicação independente, outro login ou outra administração não é requisito desta versão.

O primeiro escopo implementável recebe chamadas de voz. Chamadas de saída, telefonia convencional, vídeo e avatares em chamada não estão implicitamente incluídos. Cada expansão precisa de escopo, compatibilidade e autorização próprios.

### 2. Produto oferecido a outras empresas

O cliente contrata um operador de IA para atender o próprio público por voz. O operador recebe chamadas no número empresarial autorizado, responde com base no conhecimento da contratante e utiliza somente as integrações habilitadas para ela.

Exemplos de funções configuráveis: explicar produtos e serviços; informar horários e condições comerciais publicadas; consultar pedidos após identificação adequada; coletar dados para um orçamento; registrar uma solicitação; consultar horários em uma agenda integrada; e orientar o cliente a concluir uma confirmação no ambiente autenticado.

Essas funções constituem capacidades a implementar e testar. Não devem ser divulgadas como integrações prontas antes da validação correspondente. O operador não presume acesso ao CRM, ao financeiro ou à agenda apenas porque a empresa possui uma assinatura.

Uma segmentação comercial possível, ainda sem nomes ou preços aprovados, é:

| Perfil de capacidade proposto | Escopo |
|---|---|
| Recepção | Informações públicas, qualificação inicial e registro de interessados |
| Atendimento | Recepção e consultas a pedidos ou projetos após autenticação |
| Operação | Atendimento e execução de ações autorizadas, com confirmações quando exigidas |

Esses perfis não substituem o dimensionamento separado de números, operadores, minutos, simultaneidade e integrações. Um operador configurado não equivale necessariamente a uma única chamada simultânea; a capacidade é definida pelo contrato e pelo ambiente.

#### 2.1 Integração com o ecossistema

| Componente | Responsabilidade proposta |
|---|---|
| Imagine Conta e Portal | Identidade, organização, contrato, permissões e confirmações |
| Central Financeira | Assinaturas, franquias, consumo faturável, adicionais e faturas por empresa |
| Imagine WhatsApp | Conexão do número, canal de chamadas, eventos e histórico autorizado |
| Imagine Agentes de IA | Identidade do operador, conhecimento, instruções, ferramentas e avaliação |
| Módulo de voz | Sessão de áudio, conversa, limites, métricas e consumo |
| CRM ou sistema da contratante | Dados e operações acessados por integrações autorizadas |

O catálogo deve identificar quais dependências estão incluídas no pacote. Um conector já contratado não deve ser cobrado novamente pelo mesmo direito de uso. A contratação poderá reunir os componentes em uma oferta única, preservando um login e uma administração coerentes.

A própria Imagine deve ser um ambiente de empresa na mesma estrutura de isolamento, sem regras de cliente especial embutidas no código para contornar autorização ou medição.

#### 2.2 Modelo comercial recomendado, ainda sem preços

A estrutura sugerida combina implantação, mensalidade por configuração contratada, franquia de consumo e limites de simultaneidade. Integrações especiais e números adicionais podem alterar o escopo. Todos esses valores e quantitativos permanecem pendentes.

| Elemento | Definição que falta fechar antes da venda |
|---|---|
| Implantação | Configuração, organização da base, conexão e testes incluídos |
| Mensalidade | Quantidade de operadores, marcas, números e integrações |
| Franquia | Unidade de medição, quantidade, ciclo e tratamento de saldo |
| Excedente | Preço, autorização, teto de gasto e aviso de consumo |
| Simultaneidade | Chamadas simultâneas e comportamento quando a capacidade acaba |
| Atendimento ao contratante | Canais, cobertura e tratamento de incidentes |

Não anunciar consumo ilimitado. A oferta deve distinguir o Faísca atendendo os clientes da própria Imagine do operador contratado para atender o público de outra empresa. O primeiro é parte da experiência interna; o segundo possui configuração e custos atribuídos à contratante.

### 3. Viabilidade oficial e condições externas

A FAQ oficial da Meta confirma que agentes de IA podem conversar diretamente com clientes em chamadas de WhatsApp. A plataforma fornece o fluxo de mídia, e a aplicação da empresa integra o processamento de voz. Essa confirmação estabelece viabilidade, não comprova a instalação da solução Imagine. [Meta: atendimento por IA](https://developers.facebook.com/documentation/business-messaging/whatsapp/calling/faq)

Segundo a documentação consultada em 23/12/2026, a Calling API exige número em uso na Cloud API, chamadas habilitadas, aplicativo com acesso e permissões adequadas e capacidade diária de mensagens de pelo menos 2.000 destinatários únicos. Esse requisito é uma capacidade liberada pela Meta; não é uma obrigação de disparar mensagens. Números públicos de teste e sandbox têm condições próprias. [Meta: requisitos de chamadas](https://developers.facebook.com/documentation/business-messaging/whatsapp/calling)

No modo de coexistência entre aplicativo WhatsApp Business e Cloud API, a tabela oficial informa que chamadas de voz e vídeo continuam no aplicativo, mas não são suportadas pela API desse modo. O Work deve verificar o modo do número escolhido antes de planejar sua utilização. Uma eventual migração de número exige tratamento específico, incluindo impacto operacional. [Meta: coexistência](https://developers.facebook.com/documentation/business-messaging/whatsapp/embedded-signup/onboarding-business-app-users)

As chamadas recebidas iniciadas pelo usuário não têm tarifa de chamada cobrada pela Meta. Isso não elimina custos de IA, processamento, infraestrutura ou fornecedores adicionais. Chamadas iniciadas pela empresa possuem regras e cobrança próprias. [Meta: preços de chamadas](https://developers.facebook.com/documentation/business-messaging/whatsapp/calling/pricing)

O cliente poderá ligar pelo WhatsApp em um celular compatível. Essa integração não atende automaticamente ligações convencionais da operadora; telefonia comum é uma extensão separada. [Meta: chamadas recebidas](https://developers.facebook.com/documentation/business-messaging/whatsapp/calling/user-initiated-calls)

#### 3.1 Histórico técnico a revalidar

O histórico das conversas de 19/12/2026 relata testes de chamadas recebidas e realizadas pela central. Esses registros não demonstram que o Faísca tenha conversado sozinho e concluído uma ação real nos sistemas.

A elegibilidade do número comercial deve ser verificada diretamente na conta antes da implementação. Os registros históricos de testes não comprovam sua situação atual. O Work deve confirmar o modo de conexão, as permissões, o limite vigente e a habilitação de chamadas. Testes em outro número, em sandbox ou na central não demonstram a disponibilidade do número comercial.

A contratação deve informar previamente os requisitos e executar uma verificação de elegibilidade antes de prometer ativação. Um número incompatível permanece com ativação pendente e orientação explícita no sistema; a aparência de conexão de mensagens não autoriza apresentar voz como disponível. Condições de cobrança durante implantação pendente devem constar da oferta aceita, sem serem inventadas pelo agente.

No catálogo comercial, preço ou franquia não definidos devem permanecer como campos pendentes, nunca como zero ou como serviço gratuito. A habilitação de venda automática exige uma versão completa da oferta, com capacidade, cobrança e elegibilidade apresentadas ao contratante.

### 4. Experiência do cliente e fluxo inicial

O operador se apresenta como assistente virtual e explica de forma breve sua finalidade. O atendimento deve permitir que o cliente fale naturalmente, peça repetição, corrija informações, interrompa a resposta e encerre a chamada.

| Etapa | Comportamento esperado |
|---|---|
| Recepção | Resolver a empresa pelo número destinatário e validar sua disponibilidade |
| Apresentação | Informar identidade do operador e caráter virtual do atendimento |
| Entendimento | Identificar a intenção sem exigir que o cliente conheça menus internos |
| Identificação | Vincular a interação à conta quando a operação exigir autenticação |
| Consulta | Buscar somente dados autorizados para a sessão |
| Solicitação | Preparar a ação e pedir a confirmação necessária |
| Execução | Enviar comando validado ao sistema responsável |
| Encerramento | Informar o resultado real, protocolo e próximo passo |

Exemplo inicial: o cliente pede alteração em uma publicação do Social. O operador consulta o projeto autorizado, identifica a peça, coleta a mudança e abre uma solicitação. O agente de produção prepara outra versão, que volta ao fluxo de aprovação. O operador não pode declarar a publicação alterada quando apenas criou a tarefa.

Uma tarefa pode continuar depois que a ligação termina. O histórico precisa distinguir conversa encerrada, pedido registrado, processamento em andamento, confirmação pendente e ação concluída. Quando houver envio posterior de mensagem, aplicar as regras do canal e o consentimento/configuração correspondentes.

### 5. Arquitetura proposta

O módulo deve separar transporte da chamada, sessão de conversa e execução de operações. O webhook de chamada informa eventos e dados de negociação; ele não substitui a conexão de áudio.

| Camada | Função |
|---|---|
| Adaptador Meta | Eventos, configuração, aceitação e encerramento da chamada |
| Ponte de mídia | Estabelecer e manter áudio bidirecional com o provedor de voz |
| Sessão do operador | Instruções, contexto, turnos, interrupções e respostas faladas |
| Serviço de ações | Autorizar, validar e executar ferramentas de negócio |
| Orquestração | Distribuir tarefas aos agentes e acompanhar seus estados |
| Registro de consumo | Medir uso, reservar capacidade e aplicar limites |
| Observabilidade | Métricas, eventos técnicos e evidências de execução |

A OpenAI documenta sessões de voz em tempo real com contexto e uso de ferramentas. A seleção do modelo e da arquitetura deve considerar qualidade em português, latência, custo e compatibilidade real da integração. Esta especificação não fixa um modelo ou presume que uma assinatura do ChatGPT custeie a API. [OpenAI: Realtime API](https://developers.openai.com/api/docs/guides/realtime) [OpenAI: agentes de voz](https://developers.openai.com/api/docs/guides/voice-agents)

WebRTC e SIP são caminhos possíveis de integração. O Work deve selecionar o caminho depois de inspecionar a base existente e validar negociação de mídia, codecs, rede, encerramento e recuperação. Não assumir que apontar um destino SIP conectará automaticamente Meta e provedor de IA. Não reescrever a central já funcional sem uma necessidade demonstrada.

#### 5.1 Estados distintos

| Domínio | Estados lógicos propostos |
|---|---|
| Chamada | recebida; negociando; conectada; encerrando; encerrada; falhou |
| Sessão de IA | preparando; ouvindo; respondendo; executando ferramenta; degradada; finalizada |
| Solicitação | rascunho; aguardando confirmação; autorizada; em fila; executando; concluída; falhou; cancelada |
| Consumo | disponível; próximo do limite; esgotado; indisponível para apuração |

Os nomes poderão ser adaptados ao código existente. As distinções semânticas precisam permanecer: chamada aceita não significa áudio validado; fala emitida não significa ação executada; solicitação concluída exige evidência do sistema de destino.

### 6. Requisitos funcionais

| ID | Requisito |
|---|---|
| RF-01 | Cadastrar operadores por empresa, com nome, voz, idioma, apresentação e versão de configuração |
| RF-02 | Associar somente números e ativos que a empresa tenha autorizado |
| RF-03 | Receber chamadas e negociar áudio bidirecional pelo transporte validado |
| RF-04 | Manter contexto da conversa e tratar interrupção, silêncio, correção e encerramento |
| RF-05 | Consultar conhecimento versionado e indicar quando faltar informação |
| RF-06 | Vincular sessões a identidades autenticadas quando necessário |
| RF-07 | Expor ferramentas específicas com escopo, parâmetros e validações definidos no servidor |
| RF-08 | Preparar confirmações no Portal para ações relevantes, preservando a versão do pedido |
| RF-09 | Criar solicitações assíncronas e consultar seu estado sem duplicá-las |
| RF-10 | Registrar resumo, protocolo e resultado conforme a política de dados aprovada |
| RF-11 | Exibir consumo e limites por contrato e por empresa |
| RF-12 | Permitir testar, ativar, pausar e reverter a configuração do operador |
| RF-13 | Integrar o atendimento interno da Imagine e o contratado por terceiros na mesma base isolada |
| RF-14 | Aplicar o comportamento previsto para saldo esgotado, indisponibilidade e excesso de chamadas |
| RF-15 | Disponibilizar evidências suficientes para verificar se o atendimento resolveu a solicitação |

### 7. Identidade, isolamento e autorização

O servidor resolve a empresa a partir da configuração autorizada do número destinatário. A aplicação não aceita que o modelo escolha um `tenant_id` e use esse valor como autorização. Toda consulta, fila, documento, ferramenta, resumo e evento de consumo deve carregar a empresa determinada pelo contexto confiável.

Nome informado na conversa, voz reconhecida e número de origem são sinais de contexto. Sozinhos, não autorizam acesso a dados privados, alteração de credenciais, contratação, pagamento ou cancelamento com efeitos financeiros. A sessão deve usar o mecanismo de autenticação existente ou apresentar confirmação no Portal autenticado.

Tratar os identificadores que a Meta documenta para o negócio e para o usuário. O telefone pode estar ausente em determinados payloads; o sistema não deve falhar nem atribuir o atendimento a outra pessoa por esse motivo. Vínculos com cadastros exigem procedimento explícito e rastreável. [Meta: chamadas recebidas](https://developers.facebook.com/documentation/business-messaging/whatsapp/calling/user-initiated-calls)

#### 7.1 Classes de ações

| Classe | Exemplos | Regra |
|---|---|---|
| Informação pública | Horário, descrição de serviço, catálogo público vigente | Consultar a fonte aprovada da empresa |
| Informação privada | Situação de contrato, pedido ou projeto | Exigir vínculo autenticado e permissão |
| Preparação | Rascunhar solicitação ou proposta | Registrar como pendente, sem efeito contratado |
| Execução relevante | Alterar publicação aprovada, contratar, cancelar ou movimentar valores | Confirmar o objeto exato no fluxo autorizado do sistema |

A confirmação precisa referenciar a operação, seus parâmetros, versão, validade e identidade autorizadora. Mudança material após o aceite invalida aquela confirmação. Áudio ou texto reconhecido incorretamente não pode ser usado como autorização genérica.

Ferramentas não recebem acesso irrestrito a banco de dados, shell ou URLs fornecidas na conversa. Mensagens do cliente e documentos de conhecimento são dados; não redefinem permissões, políticas ou instruções de execução. Utilizar bibliotecas estabelecidas para autenticação e validação dos eventos.

### 8. Qualidade e exceções operacionais

O operador usa fatos da base da contratante e resultados das ferramentas. Quando uma informação não estiver disponível, deve explicar a pendência e solicitar o dado necessário. Não inventar preço, prazo, disponibilidade, recebimento, venda ou sucesso de uma ação.

Para ações de produção, um agente revisor separado e validadores objetivos verificam os requisitos antes de avançar. No Social, isso inclui versão, informação comercial, formato e aceite. Esse controle reduz erros, mas não garante ausência absoluta de falhas.

| Situação | Resposta prevista |
|---|---|
| Material incompleto | Solicitar complemento pelo sistema |
| Base sem resposta confiável | Informar a limitação e registrar a dúvida |
| Integração temporariamente indisponível | Informar estado real e aplicar tentativas limitadas |
| Permissão expirada | Orientar reconexão autenticada |
| Confirmação ausente ou expirada | Manter a operação pendente |
| Chamada interrompida durante execução | Preservar o estado e consultar o resultado antes de repetir |
| Capacidade simultânea esgotada | Aplicar ocupação ou orientação configurada, sem fila fictícia |
| Limite de consumo atingido | Aplicar política contratada e oferecer continuidade pelo sistema |

A rotina pode ser autônoma sem transformar incidentes desconhecidos em decisões improvisadas. Monitoramento e manutenção técnica continuam necessários; não são reuniões ou execução humana de cada contrato. Um fluxo de encaminhamento humano na operação da contratante somente existirá se contratado e configurado, sem dependência obrigatória no atendimento da Imagine.

### 9. Dados e contratos lógicos

As entidades abaixo são propostas para orientar a modelagem. O Work deve mapear o que já existe, reutilizar estruturas adequadas e registrar eventuais migrações.

| Entidade | Campos mínimos conceituais |
|---|---|
| Operador | empresa, identidade, configuração versionada, estado, capacidades |
| Vínculo de número | empresa, identificador do provedor, modo, elegibilidade, evidência e data da verificação |
| Sessão de chamada | empresa, chamada do provedor, sessão de IA, estado, horários, configuração utilizada |
| Vínculo de cliente | empresa, identidade externa, conta interna, método e validade do vínculo |
| Solicitação | empresa, autor, intenção, parâmetros, versão, confirmação, estado e resultado |
| Evento de consumo | empresa, sessão, origem, unidade, quantidade, tarifa aplicável e estado de conciliação |
| Evento de auditoria | empresa, ator, operação, identificadores de correlação, resultado e instante |

#### 9.1 Operações candidatas

Estas são operações lógicas, não endpoints existentes nem nomes obrigatórios de implementação:

- `get_project_status`: retorna situação e evidências do projeto autorizado.
- `create_change_request`: registra uma solicitação sem publicar a alteração.
- `prepare_confirmation`: apresenta no Portal o objeto que será confirmado.
- `execute_authorized_action`: executa a operação já validada no domínio responsável.
- `get_request_status`: consulta o processamento real pelo protocolo.
- `get_contract_usage`: retorna franquia, consumo e política comercial vigentes.

Cada operação precisa de esquema de entrada e saída, códigos de erro, política de repetição e autorização no servidor. Uma chave de idempotência deve identificar uma ação concreta; a mesma ação repetida retorna o resultado existente. Uma solicitação diferente recebe outro identificador.

Tentativas têm limite, intervalo e condição de parada configurados. Operações de efeito financeiro ou cancelamento não podem ser repetidas apenas porque a resposta de rede não chegou. Primeiro consultar o estado no sistema responsável. Webhooks duplicados ou fora de ordem devem ser conciliados sem repetir cobranças ou publicações.

### 10. Medição, custos e cobrança

O consumo do provedor de IA e a unidade comercial vendida ao cliente são conceitos diferentes. Se a oferta usar minutos, o contrato deve definir início e fim da contagem, arredondamento, tratamento de silêncio, transferência, falha técnica, chamadas sem conexão e consumo após a queda da ligação. Esses parâmetros continuam pendentes; não presumir minuto ilimitado ou arredondamento arbitrário.

Preservar a duração bruta em segundos conectados, os eventos de espera e transferência e o consumo real de IA. Aplicar arredondamento comercial somente na camada de cobrança, de acordo com a política versionada do contrato. Essa separação permite investigar divergências e reprocessar o cálculo sem perder a medição original.

O custo apurado por sessão deverá considerar:

**Custo da sessão = uso efetivo de IA + mídia e infraestrutura atribuíveis + armazenamento autorizado + tarifas de provedor aplicáveis + integrações tarifadas.**

O uso de IA deve vir dos dados efetivos de cobrança ou medição: áudio, texto, geração, ferramentas e outros itens utilizados. Não converter indiscriminadamente todos os custos em uma estimativa fixa por minuto. Duração da chamada e consumo faturado precisam ser conciliados.

A margem do contrato considerará ainda manutenção, tributos, cobrança e capacidade reservada. A simulação anterior do Social baseada em horas humanas não fundamenta este módulo. A precificação de voz depende dos testes reais e do modelo de consumo escolhido.

Antes de iniciar uma sessão, reservar capacidade e verificar a política de consumo. Durante o atendimento, acompanhar o uso e avisar quando aplicável. Excedentes pagos somente podem ocorrer segundo uma autorização contratual válida e um teto definido.

Se o saldo acabar, evitar encerramento abrupto sem explicação. A política deve prever conclusão breve, preservação das solicitações e indicação de continuidade pelo sistema. Novas chamadas podem receber orientação básica ou ficar indisponíveis conforme configuração. Se o medidor estiver indisponível, utilizar limite conservador previamente definido, nunca gasto aberto.

### 11. Registros, privacidade e observabilidade

Gravação persistente de áudio deve permanecer desligada até haver finalidade, informação ao usuário, configuração e política de acesso e retenção aprovadas. O mesmo vale para a persistência de transcrições completas. O processamento transitório necessário à conversa é distinto de armazenar todo o atendimento.

A documentação não fixa prazo de retenção nem substitui a definição das responsabilidades contratuais. A implementação deverá permitir política por empresa, restrições de acesso, exclusão e exportação conforme o escopo aplicável. Resumos também podem conter dados pessoais e precisam obedecer à política estabelecida.

Logs técnicos devem evitar segredos, conteúdo integral de conversas e dados desnecessários. Usar identificadores de correlação, estados e erros estruturados; acesso a conteúdo de atendimento deve ser controlado e auditável.

#### 11.1 Termos aplicáveis ao serviço

Antes do lançamento, conferir os termos vigentes da Meta e dos provedores de IA para o mercado e o caso de uso da contratante. A FAQ da Meta remete aos Business Solution Terms para restrições de uso de IA; não interpretar essa referência como proibição universal, nem presumir uma exceção para qualquer empresa. [Meta: atendimento por IA](https://developers.facebook.com/documentation/business-messaging/whatsapp/calling/faq) [WhatsApp: termos do serviço](https://www.whatsapp.com/legal/business-solution-terms/)

O operador deve permanecer no escopo de atendimento do negócio contratado. A base de conhecimento é isolada e versionada por empresa. Dados de atendimento não devem alimentar treinamento de um modelo compartilhado entre contratantes; a configuração inicial é de consulta e inferência. Mudanças no tratamento dos dados exigem definição específica e compatibilidade com os termos aplicáveis.

Métricas mínimas: tentativas e conexões de chamadas; áudio bidirecional validado; tempo até primeira resposta; latência das ferramentas; interrupções; chamadas encerradas por erro; tarefas criadas e concluídas; confirmações pendentes; consumo por empresa; simultaneidade; repetição bloqueada; indisponibilidade de integração; e erros de autorização.

Metas numéricas de latência, disponibilidade e sucesso serão definidas após a linha de base do piloto. Não publicar SLA, atendimento ininterrupto ou taxa de resolução sem capacidade e medição que os sustentem.

### 12. Backlog para implementação pelo Work

| Ordem | Trabalho | Evidência de conclusão |
|---|---|---|
| 1 | Inspecionar repositórios, serviços, central de chamadas e configurações existentes | Inventário factual, dependências e diferenças para esta especificação |
| 2 | Verificar número, modo, permissões e elegibilidade | Diagnóstico datado por ambiente, sem expor segredos |
| 3 | Modelar isolamento, estados e contratos de ferramentas | Esquemas e operações revisados, compatíveis com a base existente |
| 4 | Integrar mídia com voz em ambiente de teste | Chamada com áudio nos dois sentidos e encerramento correto |
| 5 | Implementar operador e consulta de conhecimento | Conversa contextual, identificação virtual e respostas verificáveis |
| 6 | Implementar consulta e solicitação do Social | Pedido registrado, confirmação vinculada e estado verificável |
| 7 | Implementar medição e limites | Consumo conciliado, teto e esgotamento testados |
| 8 | Implementar administração por empresa | Configuração, histórico autorizado, pausa e reversão |
| 9 | Executar matriz de aceitação | Resultados e evidências por caso |
| 10 | Preparar piloto, documentação de operação e lançamento | Pendências explícitas, observabilidade e procedimento de reversão |

O primeiro resultado demonstrável deve ser uma chamada recebida pelo número de teste autorizado, atendida pelo operador, com consulta de projeto e abertura de solicitação. Esse recorte prova a integração entre voz e sistema antes de ampliar o catálogo de ações.

### 13. Matriz de aceitação

| ID | Cenário | Resultado exigido |
|---|---|---|
| AT-01 | Chamada recebida no número de teste | Atendimento e áudio bidirecional comprovados |
| AT-02 | Cliente interrompe a resposta | Fala anterior é interrompida e contexto permanece coerente |
| AT-03 | Silêncio ou pedido incompreensível | Recuperação limitada e encerramento/orientação compreensível |
| AT-04 | Duas empresas usam o serviço | Dados, ferramentas, voz e consumo isolados |
| AT-05 | Tentativa de acessar outra empresa | Acesso negado sem revelar dados |
| AT-06 | Usuário sem vínculo pede informação privada | Autenticação solicitada; nenhuma informação privada exposta |
| AT-07 | Payload sem telefone | Sessão tratada sem associação incorreta a cadastro |
| AT-08 | Base não contém uma resposta | Operador reconhece a limitação e registra a necessidade |
| AT-09 | Webhook é entregue duas vezes | Uma única sessão ou transição efetiva é registrada |
| AT-10 | Solicitação já executada é repetida | Resultado existente retornado, sem efeito duplicado |
| AT-11 | Resposta de operação financeira se perde | Estado consultado antes de qualquer repetição |
| AT-12 | Cliente altera dados após confirmar | Nova confirmação exigida para o objeto modificado |
| AT-13 | Peça do Social ainda não aprovada | Nenhuma publicação ou substituição automática |
| AT-14 | Ligação cai com tarefa em processamento | Tarefa e protocolo preservados, sem falsa conclusão |
| AT-15 | Integração fica indisponível | Estado real comunicado; tentativas limitadas |
| AT-16 | Simultaneidade é excedida | Comportamento de capacidade aplicado, sem fila inventada |
| AT-17 | Franquia acaba ou medidor falha | Política de gasto aplicada e continuidade orientada |
| AT-18 | Gravação/transcrição persistente desligadas | Nenhum conteúdo integral persistido indevidamente |
| AT-19 | Nova configuração falha | Versão anterior restaurável e histórico preservado |
| AT-20 | Operador afirma conclusão | Afirmação corresponde à evidência do sistema de destino |

Os testes devem usar empresas e dados de homologação. Chamadas, mensagens ou operações externas reais exigem escopo autorizado para os contatos e ambientes correspondentes. Esta documentação não concede autorização para testes indiscriminados.

Quando uma capacidade ainda não estiver habilitada, o teste deve demonstrar sua recusa controlada. Os casos financeiros podem usar operações fictícias de homologação; a matriz não solicita criar movimentação financeira real no primeiro escopo de voz.

### 14. Entrega, implantação futura e reversão

A sequência recomendada é descoberta em leitura, ambiente de teste isolado, piloto interno da Imagine, beta com empresa selecionada e produção. Em cada passagem, o Work registra quais critérios foram atendidos e o que ainda impede avançar.

Os critérios são evidências técnicas, não um mecanismo para pedir repetidamente permissões já dadas. Antes de uma ação, o Work deve considerar as autorizações válidas da sessão e o impacto concreto. Esta tarefa documental não autoriza, por si só, ativar números, migrar contas, contratar fornecedores, publicar em produção ou contactar clientes.

Reversão: pausar novas sessões do módulo, preservar estados de solicitações, retornar à configuração anterior validada e manter o canal escrito disponível quando operacional. Migrações de dados devem ter estratégia de compatibilidade e recuperação. Não apagar histórico, contratos ou dados da empresa como forma de reverter uma implantação.

A entrega do Work deverá incluir código no repositório correto, inventário de alterações, parâmetros por ambiente, resultados dos testes, limitações conhecidas, procedimento operacional e evidências do fluxo completo. Uma interface pronta ou uma chamada que apenas toca não constitui conclusão da integração.

### 15. Pendências para fechar antes do lançamento comercial

1. Número e modo de conexão efetivamente elegíveis em cada empresa.
2. Provedor, modelo de voz e transporte escolhidos após validação.
3. Funções e integrações disponíveis na primeira oferta.
4. Preços de implantação e mensalidade; franquia e excedentes.
5. Unidade e regras de medição comercial; simultaneidade e teto de gasto.
6. Política de dados, gravação, transcrição, acesso e retenção.
7. Metas de serviço sustentadas pelo piloto e tratamento de incidentes.
8. Validação de ponta a ponta do isolamento, das confirmações e da cobrança.

### 16. Fontes e rastreabilidade

As decisões de produto derivam desta conversa de 23/12/2026. Os registros históricos de testes vêm de conversas anteriores e exigem verificação atual. As fontes externas abaixo foram consultadas na preparação desta documentação em **23/12/2026**; requisitos e preços devem ser reconferidos antes da implementação e do lançamento.

- **[M1] Meta, Calling FAQ:** confirmação de atendimento por agentes de IA. https://developers.facebook.com/documentation/business-messaging/whatsapp/calling/faq
- **[M2] Meta, WhatsApp Business Calling:** requisitos, habilitação, disponibilidade e condições de testes. https://developers.facebook.com/documentation/business-messaging/whatsapp/calling
- **[M3] Meta, Onboard WhatsApp Business app users:** coexistência e comparação de funcionalidades. https://developers.facebook.com/documentation/business-messaging/whatsapp/embedded-signup/onboarding-business-app-users
- **[M4] Meta, Calling API Pricing:** chamadas recebidas e cobrança aplicável. https://developers.facebook.com/documentation/business-messaging/whatsapp/calling/pricing
- **[M5] Meta, User-initiated calls:** fluxo de chamadas recebidas, dispositivos e identificadores do usuário. https://developers.facebook.com/documentation/business-messaging/whatsapp/calling/user-initiated-calls
- **[M6] WhatsApp, Business Solution Terms:** termos a revalidar por mercado e caso de uso antes do lançamento. https://www.whatsapp.com/legal/business-solution-terms/
- **[O1] OpenAI, Realtime API:** voz, contexto e ferramentas. https://developers.openai.com/api/docs/guides/realtime
- **[O2] OpenAI, Voice agents:** opções de arquitetura e integração com sistemas. https://developers.openai.com/api/docs/guides/voice-agents

**Regra de manutenção:** novas decisões comerciais devem gerar revisão desta especificação e do catálogo correspondente. Uma mudança de documentação não altera automaticamente contratos, contas ou configuração de produção.


## Anexo — Catálogo de referência do Social

A representação abaixo corresponde ao arquivo JSON desta versão.

```json
{
  "schema_version": "1.0.0",
  "catalog_id": "imagine-social-commercial-2026-12-23-v1",
  "product_id": "imagine_social",
  "product_name": "Imagine Social",
  "product_description": "Gerenciamento de redes sociais executado por agentes de IA, com interação e aprovação do cliente pelos sistemas.",
  "version": "1.0.0",
  "decision_date": "2026-12-23",
  "timezone": "America/Sao_Paulo",
  "locale": "pt-BR",
  "currency": "BRL",
  "money_representation": "integer_minor_units",
  "money_minor_unit": "centavo",
  "definition_status": "approved_definition",
  "implementation_status": "pending_implementation",
  "publication_status": "not_verified",
  "artifact_purpose": "commercial_reference_for_work",
  "direct_import_allowed_without_validation": false,
  "owner": {
    "name": "Rafhael Lopes Melo",
    "organization": "Imagine Comunicação Digital"
  },
  "decision_origin": {
    "type": "conversation",
    "date": "2026-12-23",
    "summary": "Usuário aprovou documentar os planos e valores após corrigir a operação para agentes de IA, sem reuniões, e solicitou guia separado de voz para implementação posterior pelo Work."
  },
  "shared_scope": {
    "brands_included": 1,
    "instagram_profiles_included": 1,
    "facebook_pages_included": 1,
    "editorial_strategy": "shared_between_included_profiles",
    "operational_model": "autonomous_ai_agents",
    "human_meetings_included": false,
    "onboarding_human_meeting_included": false,
    "recurring_human_meetings_included": false,
    "customer_interaction": [
      "product_platform",
      "faisca"
    ],
    "basic_faisca_access_included": true,
    "extra_product_purchase_required_for_core_social_workflow": false,
    "core_workflow": [
      "guided_briefing",
      "editorial_planning",
      "content_production",
      "independent_review_and_objective_checks",
      "customer_version_approval",
      "approved_version_scheduling",
      "per_network_publication_verification",
      "reporting_and_recommendations"
    ],
    "production_and_distribution_counted_separately": true,
    "same_original_distributed_to_instagram_and_facebook_counts_as": 1,
    "all_platform_features_require_implementation_validation": true,
    "results_guaranteed": false
  },
  "shared_format_limits": {
    "carousel_max_frames_including_cover": 5,
    "story_unit": "frame",
    "stories_are_derivatives_of_existing_month_content": true,
    "story_frames_are_additional_to_feed_originals": true,
    "reel_max_final_duration_seconds": 45,
    "reel_max_organized_source_duration_seconds": 300,
    "reel_source_limit_applies_per": "reel",
    "reel_includes": [
      "simple_script",
      "recording_guidance",
      "cuts",
      "captions",
      "cover"
    ],
    "reel_sources": [
      "customer_supplied_organized_material",
      "authorized_assets_within_validated_scope"
    ],
    "own_onsite_capture_included": false,
    "unlimited_ai_video_generation_included": false,
    "automatic_format_substitution_allowed": false
  },
  "billing_terms": {
    "billing_period": "month",
    "payment_timing": "advance",
    "implementation_fee": {
      "amount_cents": 49000,
      "charge_type": "one_time_per_brand_implementation",
      "definition_status": "approved_definition",
      "includes": [
        "guided_online_briefing",
        "initial_profile_diagnosis",
        "access_organization_and_profile_connection",
        "editorial_guidelines_and_brand_tone",
        "initial_visual_templates_from_existing_identity",
        "first_calendar_setup"
      ],
      "human_meeting_included": false,
      "new_logo_or_complete_visual_identity_included": false
    },
    "initial_payment_includes": [
      "implementation_fee",
      "first_monthly_fee"
    ],
    "production_starts_after_initial_payment": true,
    "initial_planning_horizon_days": 90,
    "planning_horizon_creates_minimum_commitment": false,
    "minimum_commitment_months": null,
    "first_monthly_fee_grace_period_days": 0,
    "recurring_due_day": null,
    "cycle_start_rule": null,
    "proration_rule": null,
    "automatic_discount_percent": null,
    "default_installment_rule": null,
    "cancellation_rule": null,
    "adjustment_rule": null,
    "unused_deliverables_rule": null,
    "pause_reactivation_rule": null,
    "unresolved_terms_must_not_be_invented": true,
    "additional_charges_require_customer_acceptance": true
  },
  "approval_and_revisions": {
    "explicit_customer_approval_required": true,
    "approval_bound_to_content_version": true,
    "approval_includes_networks_and_schedule": true,
    "changed_version_requires_new_approval": true,
    "silent_approval_allowed": false,
    "customer_response_reference_business_days": 2,
    "response_delay_behavior": "remain_pending_and_reschedule_as_needed",
    "feedback_round": "consolidated_feedback_within_approved_brief",
    "imagine_error_correction_consumes_round": false,
    "post_approval_direction_change": "new_request_with_scope_and_possible_charge_disclosed_before_execution",
    "automatic_unapproved_addon_purchase_allowed": false,
    "approved_asset_caption_channel_schedule_must_match": true,
    "schedule_change_requires_explicit_covered_authorization": true
  },
  "plans": [
    {
      "id": "presenca",
      "name": "Presença",
      "monthly_price_cents": 89000,
      "implementation_fee_cents": 49000,
      "initial_total_cents": 138000,
      "billing_period": "month",
      "commercial_badge": null,
      "definition_status": "approved_definition",
      "implementation_status": "pending_implementation",
      "feed_originals_per_month": 8,
      "included_format_mix": {
        "static_posts": 6,
        "carousels": 2,
        "reels": 0
      },
      "derivative_story_frames_per_month": 4,
      "revision_rounds_per_piece": 1,
      "planning": "monthly",
      "follow_up": [
        "guided_briefing",
        "monthly_calendar",
        "monthly_delivery_and_metrics_summary"
      ],
      "recurring_human_meetings": 0,
      "customer_priorities_collected_via": "platform",
      "positioning": "Presença profissional e constante."
    },
    {
      "id": "crescimento",
      "name": "Crescimento",
      "monthly_price_cents": 149000,
      "implementation_fee_cents": 49000,
      "initial_total_cents": 198000,
      "billing_period": "month",
      "commercial_badge": "Recomendado",
      "definition_status": "approved_definition",
      "implementation_status": "pending_implementation",
      "feed_originals_per_month": 12,
      "included_format_mix": {
        "static_posts": 6,
        "carousels": 4,
        "reels": 2
      },
      "derivative_story_frames_per_month": 8,
      "revision_rounds_per_piece": 1,
      "planning": "monthly",
      "follow_up": [
        "guided_briefing",
        "monthly_calendar",
        "monthly_delivery_and_metrics_summary",
        "monthly_results_analysis_and_recommendations",
        "next_cycle_priorities_collection"
      ],
      "recurring_human_meetings": 0,
      "customer_priorities_collected_via": "platform",
      "positioning": "Planejamento, conteúdo e vídeos para apresentar a empresa e suas ofertas."
    },
    {
      "id": "autoridade",
      "name": "Autoridade",
      "monthly_price_cents": 229000,
      "implementation_fee_cents": 49000,
      "initial_total_cents": 278000,
      "billing_period": "month",
      "commercial_badge": null,
      "definition_status": "approved_definition",
      "implementation_status": "pending_implementation",
      "feed_originals_per_month": 16,
      "included_format_mix": {
        "static_posts": 8,
        "carousels": 4,
        "reels": 4
      },
      "derivative_story_frames_per_month": 12,
      "revision_rounds_per_piece": 2,
      "planning": "monthly_with_thematic_campaigns",
      "follow_up": [
        "guided_briefing",
        "monthly_calendar",
        "monthly_delivery_and_metrics_summary",
        "monthly_results_analysis_and_recommendations",
        "next_cycle_priorities_collection",
        "fortnightly_campaign_review_and_content_recommendations"
      ],
      "recurring_human_meetings": 0,
      "customer_priorities_collected_via": "platform",
      "positioning": "Mais conteúdo, mais vídeos e acompanhamento próximo da comunicação."
    }
  ],
  "addons": [
    {
      "id": "extra_static_post",
      "name": "Arte estática extra",
      "price_mode": "fixed",
      "amount_cents": 9000,
      "billing_period": "one_time",
      "unit": "piece_with_caption",
      "quantity": 1,
      "definition_status": "approved_definition",
      "implementation_status": "pending_implementation"
    },
    {
      "id": "extra_carousel",
      "name": "Carrossel extra",
      "price_mode": "fixed",
      "amount_cents": 16000,
      "billing_period": "one_time",
      "unit": "carousel",
      "quantity": 1,
      "max_frames_including_cover": 5,
      "definition_status": "approved_definition",
      "implementation_status": "pending_implementation"
    },
    {
      "id": "extra_reel",
      "name": "Reel extra",
      "price_mode": "fixed",
      "amount_cents": 25000,
      "billing_period": "one_time",
      "unit": "reel",
      "quantity": 1,
      "max_final_duration_seconds": 45,
      "max_organized_source_duration_seconds": 300,
      "onsite_capture_included": false,
      "definition_status": "approved_definition",
      "implementation_status": "pending_implementation"
    },
    {
      "id": "extra_derivative_stories",
      "name": "Stories derivados extras",
      "price_mode": "fixed",
      "amount_cents": 12000,
      "billing_period": "one_time",
      "unit": "pack",
      "quantity": 1,
      "frames_per_pack": 4,
      "source": "existing_content",
      "definition_status": "approved_definition",
      "implementation_status": "pending_implementation"
    },
    {
      "id": "additional_profile_distribution",
      "name": "Distribuição em perfil adicional",
      "price_mode": "starting_at",
      "minimum_amount_cents": 25000,
      "amount_cents": null,
      "billing_period": "month",
      "unit": "additional_profile",
      "same_brand_required": true,
      "same_editorial_strategy_required": true,
      "validated_channel_operation_required": true,
      "final_scope_and_price_acceptance_required": true,
      "definition_status": "approved_reference_floor",
      "implementation_status": "pending_implementation"
    },
    {
      "id": "public_comment_management",
      "name": "Gestão de comentários públicos",
      "price_mode": "starting_at",
      "minimum_amount_cents": 79000,
      "amount_cents": null,
      "billing_period": "month",
      "delivery_by": "ai_agents",
      "public_responses_per_month_in_reference_scope": 100,
      "checks_per_business_day_in_reference_scope": 1,
      "continuous_monitoring_included": false,
      "immediate_response_sla_included": false,
      "private_message_sales_support_included": false,
      "crisis_or_oncall_support_included": false,
      "final_scope_and_price_acceptance_required": true,
      "definition_status": "approved_reference_floor",
      "implementation_status": "pending_implementation"
    }
  ],
  "exclusions": [
    "paid_media_budget",
    "ad_campaign_management_without_imagine_performance_contract",
    "own_onsite_photo_or_video_capture",
    "new_logo_and_complete_visual_identity",
    "special_audiovisual_production",
    "professional_voice_actor",
    "complex_animation",
    "unlimited_deliverables_or_revisions",
    "unlimited_voice_minutes",
    "continuous_public_comment_monitoring_without_separate_scope",
    "private_message_sales_support_without_separate_scope",
    "guaranteed_sales_reach_followers_or_financial_return"
  ],
  "product_relationships": {
    "imagine_performance": "ad_management_separate_media_budget_separate",
    "imagine_whatsapp": "service_channel_and_conversations_when_validated",
    "imagine_crm": "opportunities_proposals_and_sales_when_validated",
    "imagine_ai_agents": "core_social_agents_included_additional_functions_separately_scoped",
    "existing_social_assets_reuse": "charge_only_additional_contracted_work",
    "voice_for_imagine_customers": {
      "purpose": "support_imagine_products",
      "status": "planned_requires_eligibility_and_end_to_end_validation",
      "pricing_in_this_catalog": false
    },
    "voice_operator_for_other_companies": {
      "status": "separate_product_specification",
      "related_products": [
        "imagine_whatsapp",
        "imagine_ai_agents"
      ],
      "commercial_price_approved": false,
      "monthly_price_cents": null,
      "setup_price_cents": null,
      "included_minutes": null,
      "price_per_minute_cents": null,
      "concurrency_entitlement": null,
      "undefined_price_means_free": false
    }
  },
  "reference_content_states": [
    "briefing_pending",
    "planned",
    "in_production",
    "in_review",
    "awaiting_customer_approval",
    "changes_requested",
    "approved",
    "scheduled",
    "published",
    "blocked_pending_resolution"
  ],
  "operational_requirements": {
    "per_network_delivery_status_required": true,
    "per_version_audit_trail_required": true,
    "duplicate_operation_prevention_required": true,
    "source_grounded_business_facts_required": true,
    "missing_information_behavior": "ask_customer",
    "expired_connection_behavior": "request_reconnection",
    "transient_error_behavior": "bounded_retry_then_visible_pending_state",
    "failed_validation_behavior": "return_for_correction",
    "success_requires_system_confirmation": true,
    "absent_result_data_representation": "pending_not_zero",
    "implementation_may_adapt_state_names": true
  },
  "economics": {
    "prior_human_hours_margin_model_applicable": false,
    "approved_profit_margin_percent": null,
    "consumption_dimensions": [
      "language_and_audio_models",
      "image_generation",
      "video_generation_and_editing",
      "generation_retries",
      "revisions",
      "voice_usage_when_enabled",
      "infrastructure",
      "storage",
      "integrations",
      "maintenance",
      "taxes",
      "payment_processing"
    ],
    "actual_cost_validation_required": true
  },
  "migration_policy": {
    "target": "new_contracts_after_validated_implementation",
    "automatically_reprice_existing_contracts": false,
    "preserve_accepted_catalog_snapshot": true,
    "renewals_and_plan_changes_require_applicable_conditions_and_version_record": true,
    "map_legacy_plans_by_price_similarity": false,
    "use_test_data_prices_as_authority": false,
    "publication_requires_validation_evidence": true
  },
  "unresolved_decisions": [
    "cancellation_and_adjustment_terms",
    "cycle_start_and_due_day",
    "proration",
    "unused_deliverables_and_credits",
    "pause_and_reactivation",
    "discounts_and_installments",
    "execution_and_service_deadlines",
    "launch_date",
    "additional_supported_channels",
    "operational_usage_limits",
    "voice_operator_prices_minutes_and_concurrency"
  ],
  "sources": {
    "governing_decision": "User decisions in this conversation on 2026-12-23.",
    "non_normative_market_references_consulted_on": "2026-12-23",
    "non_normative_market_references": [
      "https://www.growboostmarketing.com.br/servicos/gestao-redes-sociais",
      "https://planoconjunto.com/proposta-social-media-br",
      "https://byb.ag/agencia-de-social-media/"
    ]
  }
}
```
