# Imagine WhatsApp — Proteção de envios e Saúde dos Contatos

**Versão:** 1.0 — especificação para implementação pelo Work  
**Data:** 23/12/2026 (Brasil)  
**Situação:** regra de produto aprovada como direção; **não representa funcionalidade homologada ou implantada**. Parâmetros numéricos abaixo são *propostas técnicas a validar em testes*.  
**Aplica-se a:** Imagine WhatsApp, campanhas, central de atendimento, chatbot, memória local, agendamentos, integrações nativas Imagine, Imagine Agentes de IA e API externa, respeitando escopos e autorizações.  
**Escopo de implantação:** somente VPS Dev até homologação e autorização expressa de qualquer operação real.

## 1. Objetivo

Impedir tentativas intermináveis ou repetidas a um destinatário com erros de envio, números incorretos, descadastro ou condição de comunicação inválida. Preservar atendimento legítimo e auditabilidade, reduzir risco de cobranças indevidas e proteger a reputação dos números WhatsApp conectados. O estado de um contato deve ser **isolado por empresa**, com distinção por número/canal, finalidade da mensagem e tipo de consentimento quando aplicável; nunca compartilhar uma lista de supressão entre empresas sem base/autorização explícita.

**Importante:** a decisão comercial do usuário é ter esse controle. O Work deve verificar a base existente antes de construir: há especificação anterior de idempotência, fila, retentativas limitadas e validação de permissões em `Imagine-WhatsApp-Integracoes-API-Work-v0.4.md` (Biblioteca). **Não presumir que isso já funciona em produção.** Reutilizar funções e esquemas existentes, sem duplicar motores de envio.

## 2. Vocabulário e estados exibidos ao cliente

| Estado | Significado | Política de envio |
|---|---|---|
| **Apto** | Não há bloqueio conhecido e os requisitos da mensagem estão válidos | Pode entrar na fila após validação de consentimento, template/janela, orçamento e capacidade |
| **Aguardando nova tentativa** | Falha temporária reconhecida antes de aceitação comprovada pelo provedor | Agendar tentativa com limite, prazo e backoff; não permitir outra campanha disputar o mesmo envio |
| **Suspenso para revisão** | Falhas repetidas associadas ao destinatário ou evidências contraditórias | Excluir de novas campanhas e de automações proativas; permitir análise e suporte autorizado |
| **Bloqueado para envios** | Descadastro geral, telefone comprovadamente inválido ou impedimento definitivo do canal | Proibir novos envios no escopo aplicável; só desbloquear segundo regra de evidência/consentimento |

**Estados de envio** (separados da saúde do contato): `rascunho`, `agendado`, `reservado`, `processando`, `aceito_pelo_provedor`, `enviado`, `entregue`, `lido`, `falha_final`, `resultado_incerto`, `cancelado`. Não tratar `enviado` como `entregue`, nem falta de leitura/resposta como falha.

## 3. Matriz de classificação — não usar palavras-chave isoladas

| Situação observada | Categoria | Ação mínima |
|---|---|---|
| Telefone malformado e confirmado na validação, destinatário não elegível confirmado pelo retorno apropriado da Meta | **Permanente — destinatário** | Bloquear envios proativos para essa identidade, preservar motivo e permitir atualização verificada do dado |
| Pedido explícito de PARAR, descadastro, revogação de opt-in | **Política / consentimento** | Suprimir imediatamente as comunicações abrangidas; nenhuma retentativa ou override administrativo simples |
| `template` rejeitado, janela de 24 horas encerrada, conteúdo inválido, permissões de conta ausentes | **Configuração ou política** | Pausar a mensagem/fluxo até correção; **não punir o destinatário** |
| Quota/limitação de taxa, indisponibilidade do provedor, erro de autenticação da conta, falha da fila interna | **Canal / infraestrutura** | Reduzir taxa ou abrir circuit breaker por empresa/número; **não marcar contatos como inválidos** |
| Timeout antes de obter resposta clara, mas o provedor pode ter aceitado | **Resultado incerto** | Marcar `resultado_incerto`, conciliar pelo identificador e eventos; **não reenviar cegamente** |
| Falha transitória seguramente anterior à aceitação pelo provedor | **Temporária / tentável** | Aplicar retentativa limitada (seção 4) |
| `failed` entregue por webhook após identificador oficial de envio | **Falha de entrega já processada** | Registrar código/motivo e tratar por categoria; não criar outro envio automaticamente só porque recebeu `failed` |
| Ausência de leitura, silêncio do cliente ou mensagem antiga | **Não é erro** | Nenhuma marca negativa por si só |
| Identidade incerta, número ausente, retorno genérico sem evidência de invalidade | **Pendente de classificação** | Não atribuir bloqueio definitivo; suspender o envio inseguro e registrar a dúvida |

A tabela de códigos da Meta muda por versão, escopo e produto. O Work deve implementar catálogo versionado `provider + api_version + error_code + context + classification + action`, testado com payloads reais/sintéticos. Não assumir que um erro genérico prova que o usuário bloqueou a empresa ou não possui WhatsApp. A Meta publica mensagens de status e identificadores que podem variar entre usuário com número e usuário identificado por ID de usuário específico do negócio (BSUID); a identificação interna deve aceitar ambos.

## 4. Política inicial de retentativas (PROPOSTA PARA HOMOLOGAÇÃO)

- **Máximo de três tentativas de transporte no total para uma mesma intenção de envio**: tentativa inicial + até **duas** retentativas para erro comprovadamente transitório ocorrido *antes* da aceitação no provedor.
- Intervalos sugeridos: primeiro reenvio após **5 minutos**, segundo após **30 minutos** (jitter aleatório e respeito a `Retry-After`, quando fornecido). Não ultrapassar a validade da oferta/template ou **24 horas** a partir do primeiro processamento, o que encerrar antes. O Work poderá reduzir o limite se a Meta já tiver política própria de TTL/retentativa de entrega.
- Resultado **incerto**: sem reenvio automático enquanto não houver evidência de que o provedor **não** aceitou o envio; encaminhar para conciliação/alerta.
- Após esgotar a política: `falha_final`, registrar evidência, encerrar aquela intenção e **não reiniciar a mesma intenção por outra fonte** (painel, API, chatbot, campanha).
- Três **intenções distintas** com falha definitiva atribuível ao destinatário num período sugerido de **7 dias** levam à categoria `suspenso_para_revisao`; falhas gerais da Meta/número NÃO contam para esse gatilho. Esse limiar deve ser configurável, auditável e testado para evitar falsos positivos.
- Evitar sobreposição de retentativas da Imagine com retentativas de entrega já assumidas pela Meta no período de TTL. A tentativa HTTP de envio não deve gerar uma mensagem adicional se houver confirmação/possibilidade de aceitação.
- Atrasos técnicos devem respeitar consentimento, opt-out, orçamento, janelas/templates e capacidade **no momento de cada tentativa**, não apenas no agendamento inicial.

## 5. Bloqueio, reativação e pedidos de descadastro

1. **Descadastro**: aplicar imediatamente à finalidade abrangida (ex.: campanhas de marketing) ou a todos os envios se a solicitação for geral. Não remover automaticamente porque o cliente respondeu uma mensagem; exigir novo opt-in válido e registrado para reiniciar marketing.
2. **Número inválido confirmado**: só liberar após correção/validação da identidade e da elegibilidade; não reativar automaticamente ao fim de um prazo genérico.
3. **Falhas repetidas temporárias ou incertas**: permitir revisão administrativa e liberação com justificativa registrada, evidência e permissão apropriada; não confundir análise de suporte com autorização comercial.
4. **Bloqueio por conta ou provedor**: suspender o canal ou tipo de fluxo, não invalidar a ficha de todos os contatos envolvidos.
5. Permitir ações de **ver motivo, corrigir cadastro, retirar de segmento, solicitar revisão, exportar histórico permitido e registrar novo consentimento**, cada qual com permissão específica. Nunca oferecer um botão que simplesmente ignore o opt-out.
6. Registrar escopo de supressão por categoria (`marketing`, `utilidade`, `atendimento`, ou `todos`, segundo a instrução/lei/regra aplicável). Para envio proativo, adotar postura conservadora se a preferência estiver ambígua. Resposta a novo contato iniciado pelo usuário depende da política vigente e não implica consentimento genérico para campanhas.

## 6. Arquitetura e persistência (proposta de contratos de dados)

Entidades mínimas (nomes adaptáveis ao esquema atual):

- `contact_delivery_health`: `tenant_id`, `contact_key` (telefone normalizado ou ID oficial/BSUID), `business_phone_id` quando necessário, `scope`, `status`, `reason_code`, `reason_source`, `first_seen_at`, `last_seen_at`, `last_success_at`, `last_failure_at`, `consecutive_recipient_failures`, `suspended_until` se aplicável, `policy_version`, `updated_by`.
- `contact_suppression`: `tenant_id`, `contact_key`, `purpose_scope`, `source`, `consent_evidence_ref`, `created_at`, `revoked_at` (somente com prova), responsável, versão.
- `send_intent`: `tenant_id`, `source_type` (`campaign`, `automation`, `manual`, `agent`, `imagine_native`, `external_api`), `source_id`, `campaign_id`, `contact_key`, `business_phone_id`, `message_intent_id`, `idempotency_key`, `provider_message_id`, `state`, `attempt_count`, `next_attempt_at`, `deadline_at`, `last_error_class`, `last_error_code`, `last_provider_response_ref`, `delivery_cost_status`, `capacity_reservation_id`.
- `delivery_attempt`/`message_event`: trilha imutável de eventos, timestamps, código, canal, desduplicação e correlação, sem guardar tokens em texto puro.

A unicidade deve considerar **empresa + intenção de mensagem + destinatário + finalidade e versão**. Repetição de webhook e reprocessamento de fila não podem produzir novo envio nem novo débito. Um envio legítimo manual e distinto não deve ser suprimido por hash genérico de texto, apenas pelas políticas de contato e orçamento.

## 7. Pré-validação de campanhas, agendamentos e API

Antes de reservar alcance/consumo e antes do processamento, filtrar:

1. Identidade/deduplicação do destinatário.
2. Estado de Saúde dos Contatos e supressões pertinentes.
3. Consentimento/opt-in, categoria, template aprovado, janela de atendimento e condições Meta.
4. Capacidade do plano de **pessoas com mensagens no mês** e do adicional comprado, franquia da API por `integration_id` (10.000 envios mensais por sistema quando contratada), taxa técnica e orçamento da Meta.
5. Oferta/campanha ainda válida, conteúdo revisado e autorizações presentes.

Exibir prévia com **selecionados, potencialmente aptos, suspensos, bloqueados, duplicados, sem consentimento, pendentes de validação e capacidade financeira/operacional insuficiente**. Não executar uma campanha parcialmente por acidente. Permitir ao titular escolher formalmente alcance reduzido, contratação de capacidade ou agendamento posterior, com resumo do efeito e registro do aceite.

Uma mensagem falhada **antes de envio aceito** libera reserva de capacidade API correspondente; somente eventos elegíveis contam como uso conforme a política comercial vigente. Uma pessoa só deve entrar no contador mensal de contato ativo quando ocorrer a interação elegível definida na política comercial (por exemplo, mensagem entregue); falha pré-envio não cria contato ativo. Um `sent` confirmado não prova `delivered`, nem autoriza classificar o contato como inválido após silêncio. Não presumir isenção de tarifa Meta apenas porque a entrega falhou: apurar pelo evento/tabela oficial da conta.

## 8. Interface — seção “Saúde dos Contatos”

**Painel cliente**: aba em Contatos/Qualidade com totais por estado e por período, filtros por número, segmento, campanha e origem; ficha do contato com situação, motivo legível, última falha/entrega, se há consentimento aplicável e próximas ações autorizadas. Mostrar histórico de tentativas e status sem expor códigos internos como única explicação.

**Na campanha**: antes do botão `Agendar/Publicar`, apresentar elegibilidade/limites e alertas; permitir exportar motivos quando autorizado, sem expor dados de outros clientes. Contatos bloqueados não serão enviados nem recolocados na fila por um novo fluxo.

**No Imagine Admin**: mapa de causas e taxas de falha por empresa/número/integração, excesso de retentativas, incidentes do provedor, inconsistências de classificação, contestação e correções rastreáveis. Impedir alterações globais de consentimento por agente sem autorização.

**Mensagem modelo ao cliente:** “Entre os 20.000 contatos selecionados, 18.600 estão potencialmente aptos e 1.400 precisam de revisão ou estão impedidos. A publicação dependerá da capacidade, das autorizações e da aprovação final.” Os números são ilustrativos, não resultados de uma campanha real.

## 9. Segurança, privacidade e proteção contra abusos

- Isolamento multiempresa em queries, API, tarefas agendadas, métricas e cache. Consultas/alterações por usuário só no âmbito de sua permissão.
- Criptografia de credenciais e dados sensíveis em repouso quando aplicável, tráfego seguro, credenciais rotacionáveis, auditoria de acessos e retenção proporcional.
- Evitar armazenar corpo de mensagem em logs técnicos de falhas quando não for necessário. Privacidade e direito à exclusão devem seguir normas aplicáveis e contratos de retenção.
- Monitoramento de falha em massa ativa **circuit breaker por canal**: interromper novas tentativas, informar incidente, recuperar com taxa controlada; sem contaminar a reputação dos destinatários.
- Não permitir que agente, parceiro, API ou campanha ignorem bloqueios/opt-outs do motor único de envio.
- Falha na checagem de consentimento ou na saúde do contato: `fail closed` para envios proativos, preservar atendimento manual permitido e reportar indisponibilidade sem omitir mensagens.

## 10. Critérios de aceite para o Work (testar no DEV com dados fictícios)

1. Duas mensagens idênticas com mesmo `idempotency_key` produzem uma única intenção e, no máximo, um envio aceito.
2. Mesmo conteúdo para destinatários distintos gera envios distintos e medidores corretos.
3. Timeout de aceitação incerta gera conciliação, nunca reenvio cego.
4. Falha temporária reconhecida antes de aceitação permite no máximo 3 tentativas totais, com limites de tempo.
5. Erro de template ou janela inválida não gera suspensão do contato, mas impede envio inseguro.
6. Número inválido confirmado bloqueia campanhas futuras até correção validada.
7. Opt-out geral cancela filas existentes e novos envios no escopo, inclusive vindos da API, chatbot e agente.
8. Descadastro apenas de marketing não se torna liberação de marketing por uma nova mensagem de suporte.
9. Três falhas atribuíveis ao destinatário em 7 dias suspendem o contato; falhas de canal não são contabilizadas como falhas individuais.
10. Falha em massa da Meta abre proteção do canal, sem marcar milhares de contatos inválidos.
11. Webhooks duplicados, atrasados e fora de ordem não regridem `entregue/lido` nem duplicam débito.
12. Silêncio, não leitura ou ausência de resposta não classificam um contato como falho.
13. Identificador BSUID sem telefone disponível não cria cadastro falso nem falha automática.
14. Campanha com 20.000 cadastros e plano de 2.000 pessoas/mês mostra prévia e bloqueia execução excessiva sem decisão explícita.
15. Contatos suspensos/bloqueados são removidos do alcance estimado e não consomem capacidade indevidamente.
16. Uma mensagem via API não pode usar o saldo do outro `integration_id` nem ignorar a saúde do contato.
17. Rotação da credencial do mesmo sistema não reinicia o limite de retentativas nem cria nova integração.
18. Contato bloqueado de uma empresa não suprime indevidamente o mesmo número em outra empresa.
19. Reativação exige evidência/aprovação adequada; alteração de status deixa trilha de auditoria.
20. Painel do cliente e Admin explicam estado e motivo e conciliam dados de status do provedor.
21. Pausa e cancelamento de campanha são atômicos com o processamento e impedem novos envios pendentes quando possível.
22. Consumo e cobrança Meta/Imagine são separados e reconciliáveis, sem assumir gratuidade de envio não entregue.
23. Testes provam que suporte e respostas legítimas do usuário continuam no escopo permitido, sem restaurar opt-in de marketing.
24. Medir taxa de erro/falha e repetição antes e depois do piloto, sem declarar melhoria de desempenho sem evidência.

## 11. Sequência de implementação pelo Work

**Fase A — inspeção:** localizar serviços e esquema atuais de envio, campanhas, conversas, API, regras de autorização, eventos, lista de supressão e controles de retry. Entregar matriz *existente / parcial / ausente*, sem inventar status.

**Fase B — motor único:** introduzir/adaptar os estados, classificador de erro versionado, pré-checagens, idempotência, backoff, limites e auditoria. Não disparar mensagens reais.

**Fase C — interfaces:** Saúde dos Contatos, prévia de elegibilidade em Campanhas, ficha e painel administrativo, explicações didáticas e filtros.

**Fase D — integração:** aplicar a política a manual, campanhas, chatbot, agentes, CRM/Imagine nativo e API externa. Entradas reais exigem credenciais e autorização de teste específicas.

**Fase E — homologação:** 24 cenários acima, concorrência, altas cargas simuladas, migração reversível, revisão de privacidade, limites da Meta, testes de falha de rede, entrega do relatório com links/commits e plano de rollback. Não alterar produção ou contratos sem autorização específica.

## 12. Decisões ainda abertas (não ativar como definitivas)

- Número exato de retentativas, janelas de espera e TTL; nesta versão **sugerem-se 3 tentativas totais, 5/30 minutos e 24 horas**.
- Limiar de falhas repetidas e duração da suspensão: sugerem-se 3 intenções com falha atribuível ao destinatário em 7 dias, com liberação por revisão/evidência.
- Valores e formas finais de cobrança por campanha de grande alcance, excesso de contatos e eventuais créditos/estornos; preservar os preços comerciais já definidos em suas versões vigentes.
- Política detalhada de consentimento por finalidade e os requisitos para atualização/reativação do cadastro, com revisão legal/privacidade.
- Disponibilidade real de tipos de erro, nomes de campos e funções na versão de API homologada da conta Meta conectada.

## 13. Fontes e documentos

Documentação interna de referência:
- `Imagine-WhatsApp-Integracoes-API-Work-v0.4.md` — fila, retentativas limitadas, idempotência, estados, consentimento, versões.
- `Imagine-WhatsApp-Estrutura-Comercial-2026-12-23-v0.13.md` — planos, capacidade mensal de pessoas, agenda, extras de API e campanha.
- `Imagine-WhatsApp-Central-de-Integracoes-e-Parceiros-Work-v0.4.md` — catálogo e homologação das integrações.

Fontes oficiais da Meta verificadas em 23/12/2026:
- [WhatsApp messages webhook](https://developers.facebook.com/documentation/business-messaging/whatsapp/webhooks/reference/messages) — identificadores, mensagens recebidas e eventos `sent`, `delivered` e `read`.
- [Meta Webhooks — Getting Started](https://developers.facebook.com/docs/graph-api/webhooks/getting-started) — entrega ao servidor, eventos repetidos e persistência.
- [WhatsApp Business Messaging Policy](https://whatsappbusiness.com/policy/) — opt-in, pedidos de interrupção e modelo/janela de atendimento.
- [Graph API WhatsApp message template reference](https://developers.facebook.com/docs/graph-api/reference/whats-app-business-hsm/) — TTL e tentativas de entrega da Meta para determinados modelos.

**Este documento não é evidência de implantação. O Work deve publicar o estado real e os testes realizados antes de declarar a funcionalidade disponível.**