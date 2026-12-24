# Imagine WhatsApp — Vitrine comercial por abas (v0.15)

**Documento para Work · 23/12/2026.** Referência de design e implementação, não comprova publicação em Dev ou produção.

## Decisão

O usuário preferiu a estrutura anterior por abas à página longa e contínua apresentada na versão v0.14. **Preservar todos os benefícios comerciais acrescentados, mas redistribuí-los de forma navegável. Exibir somente uma aba por vez.**

## Cinco abas

1. **Planos:** somente os três cartões Essencial (R$ 499/mês), Profissional (R$ 999/mês) e Escala (R$ 1.490/mês), com implementação única de R$ 790 em linha separada. Destacar no cartão central de atendimento, chatbot visual, memória local sem créditos generativos, automações, campanhas, agendamento de mensagens e retornos, tarefas e integração com a Imagine. Pesquisas de satisfação propostas para Profissional e Escala.
2. **Adicionais:** categorias Destaques, IA e atendimento, Números e integrações e Mais capacidade. Cada item marcado como **Opcional**, com valores aprovados separados das propostas.
3. **Simulador:** planos e adicionais com cálculo transparente e valor de implantação separado; tarifas Meta à parte. Agentes de IA para mensagens são contratados pelo Imagine Agentes de IA, portanto sem inventar preço local (mostrar "a consultar").
4. **Integrações:** explicar integração nativa Imagine CRM e Imagine Agentes de IA sem taxa de conexão, distinta da API externa opcional por R$ 490/mês por sistema com até 10.000 envios mensais próprios por sistema.
5. **Guia e dúvidas:** colocar aqui explicações extensas de funcionalidades, memória local versus IA generativa, ligações humanas versus IA e limites de cadastros versus pessoas com mensagens.

## Capacidades que devem estar nos cartões

| Plano | Pessoas com mensagens/mês | Cadastros na agenda | Usuários | Fluxos chatbot | Respostas locais | Automações/mês | Campanhas simultâneas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Essencial | 500 | 5.000 | 3 | 3 | 100 | 1.000 | 1 |
| Profissional | 2.000 | 20.000 | 8 | 15 | 500 | 5.000 | 3 |
| Escala | 7.500 | 100.000 | 20 | 50 | 2.000 | 20.000 | 10 |

O texto "cada pessoa conta uma vez no ciclo" e a definição de agenda devem aparecer na ajuda por ícone (!), não repetidos sob os números principais.

## Opcionais prioritários

- **IA respondendo mensagens:** contratação e medição pelo Imagine Agentes de IA, preços a consultar no catálogo central; integração nativa sem taxa e direitos existentes reutilizados.
- **IA atendendo ligações recebidas pelo WhatsApp:** módulo Operador de Voz, entrada **R$ 590/mês**. Franquia e ativação continuam propostas a validar. Não confundir com telefonia convencional.
- **Ligações com a equipe:** **R$ 190/mês por número habilitado**.
- **Número WhatsApp adicional:** **R$ 290/mês por número**.
- **Transcrição de áudios:** **R$ 89/mês**.
- **API externa:** **R$ 490/mês por sistema integrado**, com até **10.000 envios/mês por sistema**.
- Outros opcionais de capacidade permanecem no catálogo, distinguindo preço aprovado e preço ainda em avaliação.

**Atenção:** chatbot fixo e memória local são benefícios incluídos. IA generativa de mensagens é um produto separado. Voz com IA e ligações com a equipe são adicionais independentes.

## UX e critérios de aceite

- Navegação por abas com uma única seção visível; cinco URLs diretas #planos, #adicionais, #simulador, #integracoes, #guia.
- Ativar Simulador quando o visitante escolhe plano ou adicional, sem perder seleção; preservar histórico voltar/avançar.
- Barra de abas rolável no celular, acessível por toque e teclado.
- Conteúdo extenso não voltar para a aba Planos; manter os principais diferenciais no próprio cartão.
- Não efetuar contratação real nem ativar comunicação; preservar preços, limites, contratos e distinção entre proposta e homologação.
- Antes de publicar, Work deve conferir o projeto ativo, aplicar o layout e executar QA em desktop e mobile.

**Situação:** prévia HTML v0.15 produzida na conversa e especificação salva. Publicação da demonstração privada e verificação funcional em navegador conectado ainda pendentes; não indicar como implantadas.
