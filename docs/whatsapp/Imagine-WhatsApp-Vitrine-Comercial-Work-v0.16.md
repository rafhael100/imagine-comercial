# Imagine WhatsApp — Vitrine comercial leve e orientada à escolha (v0.16)

**Data da revisão:** 23/12/2026 (America/Sao_Paulo)  
**Destino:** equipe Work, aplicação posterior sobre o projeto comercial existente  
**Estado:** prévia HTML e especificação de UX concluídas; **não comprovam publicação na demonstração hospedada nem implantação na VPS Dev/produção**. Não alterar contratos, preços ou recursos fora do aceite já registrado.

## 1. Decisão de experiência

Rafhael aprovou a navegação por abas da v0.15, mas identificou excesso de texto, visual pesado e repetição da taxa de implementação em cada cartão. Manter as **cinco abas Planos, Adicionais, Simulador, Integrações, Guia e dúvidas**, exibindo somente uma área por vez. Não retornar à página longa da v0.14.

**Nova diretriz:** a página de Planos vende a escolha do plano, não funciona como manual. O nome e o preço são a prioridade visual. Reduzir textos genéricos e dar espaço entre os elementos. A documentação de recursos permanece no Guia e no diálogo de Detalhes, acessíveis por clique/touch/teclado.

## 2. Cartões de Planos

### Hierarquia

1. Nome do plano (Essencial / Profissional / Escala) e etiqueta curta (Para começar / Recomendado / Mais capacidade).
2. Mensalidade com tipografia dominante: R$ 499, R$ 999 e R$ 1.490, com `/mês*`.
3. Dois indicadores em duas colunas: **pessoas com mensagens/mês** e **cadastros na agenda**. Ajuda explicativa nos ícones de informação, sem repetir frases embaixo.
4. Quatro linhas de diferenciais por plano, no máximo, usando linguagem curta e paralela: usuários/setores, fluxos chatbot, automações/mês e campanhas (incluindo satisfação no Profissional/Escala).
5. Botão claro “Escolher Essencial/Profissional/Escala” que abre o Simulador com o plano escolhido.

**Não colocar valor ou texto de implantação em cada cartão.** Adicionar UMA nota logo abaixo dos três cartões:

> * Implementação única de R$ 790, cobrada à parte da mensalidade. Tarifas da Meta não incluídas.

**Franquias inalteradas:**

| Plano | Mensalidade | Pessoas com mensagens/mês | Cadastros na agenda | Usuários | Fluxos chatbot | Automações/mês | Campanhas simultâneas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Essencial | R$ 499 | 500 | 5.000 | 3 | 3 | 1.000 | 1 |
| Profissional | R$ 999 | 2.000 | 20.000 | 8 | 15 | 5.000 | 3 |
| Escala | R$ 1.490 | 7.500 | 100.000 | 20 | 50 | 20.000 | 10 |

Abaixo da nota única, faixa compacta **“Já incluído em qualquer plano”** com os benefícios: central de atendimento, chatbot visual, respostas automáticas pela memória local, campanhas, agendamentos e tarefas, integrações nativas Imagine. Não duplicar esses benefícios nas quatro linhas de diferenciais. Pesquisa de satisfação continua somente em Profissional e Escala conforme proposta ainda em validação.

A expressão “agenda” nos cartões significa **cadastros armazenados**, não licença de agenda de compromissos do CRM. O ícone de informação e Guia explicam isso. Agendamento de mensagens e lembretes está na proposta base; compromisso completo do CRM depende de acesso ao Imagine CRM.

## 3. Demais abas: reduzir texto sem eliminar informação

### Adicionais

- Mostrar categoria e cartões compactos: **Opcional** ou **Preço em avaliação**, nome, uma frase de benefício, preço e dois botões **Detalhes** e **Adicionar**.
- Descrição completa fica no diálogo modal de Detalhes; deve ser acessível por teclado e fechar corretamente.
- Preservar separação: IA para responder mensagens é contratada no **Imagine Agentes de IA** (preço a consultar nesse produto); Operador de Voz com IA para chamadas no WhatsApp a partir de **R$ 590/mês**; Ligações com a equipe **R$ 190/mês por número**; número WhatsApp extra **R$ 290/mês**; transcrição **R$ 89/mês**; API externa **R$ 490/mês por sistema**, até **10.000 envios/mês exclusivos por sistema**. O restante mantém condição proposta quando ainda não aprovado.
- **Não inventar valor de agentes** no Simulador. Se selecionado, sinalizar total apenas parcial.

### Simulador

- Título curto “Monte seu plano”. Plano, lista de opcionais e resumo de mensalidade e pagamentos únicos separados.
- A implementação única de R$ 790 aparece aqui, pois é uma decomposição financeira necessária; a proibição de repetição aplica-se aos três cartões da vitrine, não ao detalhamento da simulação.
- Mensagens Meta separadas; não converter contrato ou cobrança por uma ação demonstrativa.

### Integrações

- Três cartões sucintos: CRM, Imagine Agentes de IA e sistemas externos.
- Integrações nativas sem taxa; direitos, assinaturas e consumos dos produtos continuam próprios.

### Guia e dúvidas

- Explicações longas sobre chatbot, memória local, automações e IA deslocadas para esta aba.
- Perguntas frequentes em painéis expansíveis fechados inicialmente.

## 4. Tratamento visual

- Fundo predominantemente branco e cinza muito claro; laranja Imagine **#F9941D** como acento, não grandes superfícies.
- Cabeçalho curto sem segundo painel de texto; abas neutras, com uma ativa por vez.
- Cartões brancos, linhas e sombras suaves; Pro destacado apenas por borda fina e etiqueta “Recomendado”, não “Mais vendido”.
- Parágrafos curtos, tipografia legível, largura apropriada e espaço em branco consistente.
- Mobile: cartões empilhados, sem rolagem horizontal da página (a barra de abas pode rolar horizontalmente), botões acessíveis.
- Não ocultar funcionalidades importantes nem descrever opcionais como incluídos.

## 5. Testes executados na prévia v0.16

- HTML e JavaScript extraído passaram na verificação de sintaxe.
- 3 cartões e uma nota de implementação abaixo dos planos; zero linhas de implementação dentro dos cartões.
- Cinco abas: apenas a selecionada visível.
- Abertura e fechamento do diálogo de detalhes nos opcionais.
- Botão de plano abre Simulador com seleção correspondente.
- Exemplo Essencial: R$ 499/mês; primeira composição conhecida R$ 1.289 incluindo a implementação única.
- Exemplo Essencial + Voz Recepção: R$ 1.089/mês; primeira composição conhecida R$ 2.369 incluindo implementação de R$ 790 e ativação de voz proposta R$ 490.
- Mobile com viewport de 390 px sem overflow horizontal do documento; sem erros JS no teste automatizado.

A prévia está na Biblioteca como **imagine_whatsapp_vitrine_comercial_v016_leve.html** e disponível na conversa. **Estes testes são da prévia estática, não do site hospedado ou da VPS.**

## 6. Critérios para implantação Work

1. Ler a especificação v0.13 do Imagine WhatsApp e esta revisão v0.16; preservar decisões de preços, direitos e restrições técnicas existentes.
2. Identificar a origem atual da página hospedada e seus scripts/estilos; aplicar as mudanças em uma versão controlada sem substituir o sistema de contratação.
3. Testar abas e histórico navegador; seleções, ajuda e modais; cálculo de opcionais; contraste, foco, teclado e mobile.
4. Conferir comportamento para IA de texto com preço desconhecido: indicar total parcial, nunca zero, nem criar cobrança local de agentes.
5. Testar com dados de homologação; publicar no ambiente autorizado pelo Work, registrando URL/versão e evidências. Não afirmar homologação de funções por estarem listadas comercialmente.