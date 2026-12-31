# Fluxo de trabalho do Living World

O PO/CTO define a direção do produto e as decisões técnicas de maior impacto. O Codex Cloud pesquisa oportunidades, executa o trabalho autorizado e apresenta resultados. O GitHub mantém o histórico compartilhado. O GitHub Actions cuida de CI/CD e de integrações pontuais com o Codex.

Este documento registra as regras acordadas. A [issue de implantação #2](https://github.com/wilknisoliveira/living-world/issues/2) indica quais integrações, verificações e rotinas já funcionam. A primeira entrega é documental. As rotinas e o merge automático dependem dos pilotos registrados no checklist.

## Como manter o registro

Ao fim de cada turno que alterar uma decisão sobre o fluxo, atualize a seção correspondente e registre a razão de mudanças relevantes no histórico abaixo. Atualize também o checklist da #2 enquanto estiver aberta. Releia a issue antes de editar, preserve alterações alheias e vincule evidências de execução. Marque uma integração como concluída depois de testá-la.

Cada tarefa tem uma issue com objetivo, contexto, pesquisa resumida, critérios de aceite, dependências, nível de autonomia e decisões pendentes. Registre nela o resultado, a PR e as verificações realizadas. Uma nova sessão deve conseguir retomar o trabalho por esses registros. Decisões arquiteturais duradouras merecem um registro próprio ligado à issue.

## Onde acompanhar

O repositório é público. As issues e seus comentários também são públicos. O Project nº 1 da conta `wilknisoliveira` deve ser privado. Confirme a visibilidade antes de preencher campos privados. O quadro organiza a própria issue, evitando uma segunda tarefa com o mesmo conteúdo.

| Status no Project | Quando usar |
| --- | --- |
| Backlog | Ideia registrada e ainda sem pesquisa |
| Research | Investigação em andamento ou decisão de escopo pendente |
| Ready | Critérios claros, dependências resolvidas e implementação autorizada |
| In Progress | Uma sessão assumiu a implementação |
| Review | PR aberta, aguardando verificações ou aprovação |
| Integrated | Mudança incorporada à `dev` |
| Released | Publicação verificada e versão registrada |

Mantenha prioridade, autonomia, decisão pendente, versão e **Codex Session** em campos do Project. Use labels para classificações simultâneas, como área e tipo de mudança. O estado aberta/fechada pertence à issue. O status pertence ao quadro. Preveja visões de decisões pendentes, desenvolvimento, roadmap, backlog técnico e entregas por versão.

Use primeiro o plugin GitHub e recorra à CLI `gh` para operações indisponíveis. Consulte o quadro com `gh project view 1 --owner wilknisoliveira --format json`. Se o quadro estiver inacessível, mantenha a issue atualizada, informe a pendência e confirme a sincronização quando o acesso voltar. Considere intermediar o acesso ao Project via GitHub Actions apenas em último caso.

## Entrada e continuidade

1. **Pedido manual.** O PO/CTO abre uma issue ou descreve o pedido em uma conversa. O Codex procura trabalho equivalente, cria ou aproveita a issue, faz a pesquisa e propõe critérios de aceite. A triagem deve identificar também issues abertas diretamente no GitHub.
2. **Descoberta diária.** O Codex consulta a direção aprovada, o repositório, o quadro, issues, PRs e falhas de CI. Compara oportunidades, pesquisa as mais relevantes e registra até duas propostas novas por dia. Pode encerrar sem sugestões. Cada proposta explica o problema, evidências, alternativas, impacto e decisão solicitada.
3. **Conversa privada.** Use o título `[#<número>] <assunto>`. O ambiente expõe `CODEX_THREAD_ID`. Valide a abertura do link pelo proprietário e a restrição de acesso antes de gravá-lo no campo privado do Project. Mantenha links e identificadores de sessão fora de issues, PRs e arquivos públicos. A criação e a retomada automáticas de uma conversa dedicada por issue dependem do piloto.
4. **Autorização.** O PO/CTO pode pedir a implementação na conversa, mover o item para `Ready` ou aplicar `codex:ready`. Registre a decisão e o escopo na issue. Confira a origem da autorização e a versão do escopo. Um pedido de implementação autoriza essa etapa. A aprovação de merge segue a tabela abaixo.

## Autonomia e aprovação

| Nível | Exemplos | Implementação | Merge em `dev` |
| --- | --- | --- | --- |
| 1 | Documentação rotineira, testes, correção localizada reproduzível, feature básica já prevista no escopo aprovado | Autônoma | Automático após CI e aceite |
| 2 | Feature dentro da direção aprovada com mudança perceptível de comportamento, visual ou regras | Autônoma | PO/CTO aprova a entrega |
| 3 | Direção de produto, stack, arquitetura, persistência, custos de LLM, serviços pagos, permissões e políticas de automação ou deploy | PO/CTO aprova a solução antes do código | PO/CTO aprova a entrega |

Pesquisa e abertura de propostas são permitidas nos três níveis. Para nível 1, exija mudança limitada e reversível, critérios verificáveis e ausência de impacto sensível. Se surgir dúvida ou o escopo crescer, reclassifique e peça a decisão necessária. Uma alteração na própria política de autonomia exige nível 3.

Para aprovar o merge pela sessão ou pelo quadro, vincule a decisão à PR e ao commit revisado. Reavalie após novos commits. Respeite as proteções de branch. Em caso de bloqueio, registre o motivo, a decisão necessária e o próximo passo.

## Rotinas previstas no Codex Cloud

| Rotina | Frequência inicial | Resultado esperado |
| --- | --- | --- |
| Discovery | Diária | Propostas pesquisadas e priorizadas |
| Delivery | A cada 4 horas | Retomar ou iniciar uma tarefa autorizada por vez |
| Maintenance | Diária | Identificar falhas de CI, PRs paradas, bloqueios e divergências do quadro |

Antes da ativação, teste a execução com o computador pessoal desligado, o ambiente selecionado, o checkout correto e as credenciais necessárias. Verifique se duas execuções concorrentes conseguem reservar uma única vez a mesma tarefa. Reutilize a branch e a PR existentes em novas tentativas. Um pedido direto na conversa pode antecipar o próximo ciclo. Ajuste a frequência conforme consumo, espera e volume de trabalho.

Versione as rotinas de descoberta, pesquisa, entrega e manutenção em `.agents/skills/`. As skills `aipartner-*` ficam disponíveis para uso manual. O agente implementador verifica o próprio diff e executa os testes com apoio do CI, sem subagente de revisão.

## Branches e pull requests

Crie a branch vinculada à issue a partir de `dev`. Use o número da issue e um resumo, por exemplo `feat/42-fome` ou `fix/53-duplicacao`. Também são válidos `docs/`, `refactor/` e `chore/`. Reserve `hotfix/` para correções urgentes de produção e reincorpore a correção à `dev`. A primeira branch documental parte de `main`, única branch disponível na abertura da #2.

Abra a PR para `dev` com referência à issue, escopo, evidências de aceite, testes, limitações e nota de versão. Confira o diff e o CI do commit atual. Quando a mudança envolver NPCs, indique quais decisões exigem inferência e como chamadas, custo e latência variam com a população. Registre verificações indisponíveis. A ausência de CI impede o merge autônomo.

Após o merge, marque o item como `Integrated` e registre a PR. Uma issue de implantação com várias entregas permanece aberta até concluir seu checklist.

## Publicação futura

A direção do produto, o público e o primeiro experimento precedem a escolha de nicho e tecnologia. As ideias de simulação no repositório são hipóteses exploratórias. A [issue #3](https://github.com/wilknisoliveira/living-world/issues/3) definirá a distribuição, incluindo as alternativas de instalador, web ou outro formato. A implementação do deploy depende dessa decisão e de um MVP publicável.

A proposta é uma janela diária de madrugada pelo GitHub Actions, inicialmente às 03h de Brasília. Se houver mudanças, selecione a revisão exata de `dev`, valide-a e publique o artefato correspondente. Verifique a entrega e mantenha `main` alinhada à versão efetivamente publicada. Se houver falha, preserve ou restaure a última versão funcional e registre o incidente. A estratégia de reversão depende do formato de distribuição.

Após sucesso, crie uma tag por data como `v2026.12.30`, acrescentando `.1` para a segunda publicação do dia. Gere uma GitHub Release com novidades, correções, melhorias, links para PRs e indicação das entregas autônomas. Preencha a versão e marque os itens publicados como `Released` no Project. Sem mudanças, encerre sem gerar versão.

## Histórico de decisões

- **Documentação para agentes.** A fonte de cada decisão deve permitir a retomada sem reler a conversa. Siga as [regras de documentação](../AGENTS.md#como-documentar-para-as-próximas-sessões) para distribuir instruções, procedimentos e evidências.

- **Abertura da #2.** O projeto adotou o Codex Cloud para operar sem depender do PC pessoal. A cadência de Delivery começa em quatro horas para avaliar consumo e tempo de espera. A publicação automática ficou adiada até definir o produto e o que será distribuído.
