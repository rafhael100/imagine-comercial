# Documentação de produtos Imagine

**Registro:** 23/12/2026 — versão documental 1.0.  
**Autorização:** o titular solicitou registrar no GitHub as definições já documentadas do Imagine Social e do atendimento por voz.

## Comece por aqui

| Documento | Finalidade |
|---|---|
| [Guia mestre para o Work](work/Imagine-Work-Guia-Mestre-v1.0.md) | Consolidação completa, decisões, ordem de implementação e pendências |
| [Definição comercial do Social](social/Imagine-Social-Definicao-Comercial-v1.0.md) | Planos, entregas, adicionais, implantação e operação online |
| [Integração LinkedIn e Google para o Work](social/Imagine-Social-LinkedIn-Google-Implementacao-Work-v1.0.md) | Complemento técnico: OAuth, seleção de destinos, versões aprovadas, publicação e critérios de aceite |
| [Catálogo JSON do Social](social/Imagine-Social-Catalogo-v1.0.json) | Referência estruturada dos preços e limites; requer mapeamento ao sistema existente |
| [Especificação do Operador de Voz](https://github.com/rafhael100/imagine-ai-agents/blob/main/docs/operador-de-voz/Imagine-Operador-de-Voz-Especificacao-Work-v1.0.md) | Documento por assunto mantido no repositório dos agentes |
| [Integração com Conta, Portal e Financeiro](https://github.com/rafhael100/imagine-portal/blob/main/docs/SOCIAL-E-VOZ-REFERENCIAS.md) | Responsabilidades de integração e referência para o desenvolvimento |

## Decisões registradas

- Social: Presença **R$ 890/mês**, Crescimento **R$ 1.490/mês**, Autoridade **R$ 2.290/mês**; implantação online de **R$ 490 por marca**.
- Rotina conduzida por agentes de IA, com interação do cliente pelos sistemas e sem reuniões humanas, inclusive no briefing.
- Aprovação expressa vinculada à versão, ao conteúdo, à rede e à programação correspondentes.
- Atendimento por voz previsto para a Imagine e para empresas contratantes, com isolamento de configuração, dados, permissões e consumo.
- Preços, franquias e limites comerciais da voz ainda pendentes; campos vazios não representam gratuidade.


## Complemento técnico — LinkedIn e Google (23/12/2026)

A direção solicitou documentar a integração de Páginas de empresas no LinkedIn e do Perfil da Empresa no Google. A [especificação para o Work](social/Imagine-Social-LinkedIn-Google-Implementacao-Work-v1.0.md) orienta a conexão autorizada pelo cliente, a seleção de destinos por empresa e a aprovação das versões de publicação por canal. Ela complementa o escopo técnico do Social e deve ser lida junto às bases comerciais v1.0.

Os planos e preços existentes permanecem preservados. A inclusão comercial dos novos canais, os limites de páginas/unidades e eventuais adicionais devem ser definidos antes da oferta; uma especificação técnica não os inclui automaticamente nos contratos. O arquivo de integração foi preparado diretamente para o GitHub e não comprova implementação, aprovação dos aplicativos ou publicação real.

## Organização e autoridade

O Social e o catálogo JSON ficam neste repositório por tratarem da oferta comercial. A especificação de voz fica em Imagine AI Agents. O Guia Mestre preserva uma consolidação completa da mesma versão para continuidade pelo Work. Alterações futuras precisam identificar a decisão, a versão afetada e atualizar as referências correspondentes, evitando cópias divergentes.

Essa organização documental não muda a autoridade operacional de Conta, Portal, contratos, catálogo e Central Financeira. A implementação deve confirmar os serviços atuais e preservar as condições aceitas em contratos vigentes.

## Origem e estado

Os documentos comerciais e de voz da publicação inicial foram preparados e salvos na Biblioteca do ChatGPT em 23/12/2026. As cópias em Markdown e JSON são publicadas para leitura e histórico no GitHub; os documentos Word continuam disponíveis na Biblioteca. Na cópia pública de voz e na consolidação foi retirado apenas o diagnóstico histórico de uma conta específica de WhatsApp, mantendo a orientação para conferir a elegibilidade atual.

Esta entrega é documental. O próximo trabalho deve verificar código, integrações, autorizações e condições atuais antes de implementar ou ativar os fluxos. A existência destes arquivos não comprova homologação, atualização dos sistemas ou disponibilidade de chamadas.
