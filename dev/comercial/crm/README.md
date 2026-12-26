# Imagine Jornadas Inteligentes no Comercial Dev

[CRM #677](https://github.com/rafhael100/imagine-crm/issues/677) · [Handoff v0.6](https://github.com/rafhael100/imagine-crm/blob/main/docs/planejamento/CRM-JORNADAS-INTELIGENTES-HANDOFF-WORK-v0.6.md) · [Verificação](https://comercial-dev.imaginecomunica.com.br/servicos/imagine-crm/)

A extensão depende da [vitrine Performance #841](https://github.com/rafhael100/imagine-comercial/pull/841). A rota e o alias continuam em site81/product81. Os fragmentos da v0.5 usam o cabeçalho, rodapé, nonce, carrinho e Faísca da Conta Dev. A comparação, os cartões e os seis casos usam catalog.json. Não cadastrar estes dados como direitos de plano. Preços, limites e contratação de adicionais dependem de aprovação. A proposta não inicia testes gratuitos, pagamentos, jornadas ou integrações. O pedido legado fica separado, recolhido e identificado como homologação.

## Testar

Use uma cópia sintética do renderizador R80 a R106 com Social #838 e Performance #839. Importe check.check(snapshot, env) com os bytes dessa base e o ambiente de ensaio. Gravando a resposta de site81('/servicos/imagine-crm/','test677') do candidato em um arquivo temporário, execute node --check crm.js e CHROMIUM=/caminho/chromium python3 test_dev.py /caminho/pagina.html com Playwright local. O teste intercepta a rede e rejeita requisições extras. QA_DIR opcional aponta para diretório de imagens.

## Instalação somente sob autorização específica

Confirme o commit, o resumo do manifesto e os arquivos com sha256sum -c SHA256SUMS em diretório privado da operação. Execute python3 -IBu release.py plan. Somente com ensaio bem-sucedido e autorização, use python3 -IBu release.py apply e python3 -IBu release.py verify. A rotina valida o Dev e a base, protege o backup crm677.before e reinicia só a Conta Dev. Em falha de saúde, restaura o conteúdo anterior se ainda reconhecer o candidato. Para reversão manual, use python3 -IBu release.py back no mesmo diretório. Uma alteração posterior exige revisão. Para reverter também a #839, restaure esta revisão antes da #839.

O teste do painel privado, a autorização de ações por empresa, a homologação de agentes e a revisão dos contratos têm seu próprio ciclo no repositório CRM. Nenhuma alteração de produção ou infraestrutura faz parte deste PR.

### Revisão dos indicadores do banner

Os três números de demonstração identificam leads ativos, oportunidades e conversões. O simulador apresenta o total inicial estimado. O teste de interface verifica os rótulos e números, inclusive no celular.

Para atualizar a vitrine já instalada pelo commit 67c2856, use os mesmos passos de conferência, plano, aplicação e verificação em outra pasta privada. A atualização confere o resumo do HTML e CSS da edição anterior e exige igualdade integral do restante do serviço. Preserva o backup inicial, guarda uma cópia da versão intermediária em crm677.banner.before e restaura a versão ativa se a verificação falhar. O comando back na versão atual reverte toda a vitrine CRM para a base com Performance.
