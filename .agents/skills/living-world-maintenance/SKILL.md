---
name: living-world-maintenance
description: Inspecionar o estado operacional do Living World diariamente ou sob demanda. Identificar bloqueios de CI, revisões pendentes, divergências do quadro e tarefas interrompidas.
---

# Manutenção do fluxo

Para leitura, use o checkout compartilhado sem criar worktree. Antes de qualquer escrita de arquivos, crie uma [worktree exclusiva desta execução](../../../docs/fluxo-de-trabalho.md#worktree-por-execução). Nunca escreva fora dela. Se não puder confirmar o isolamento, pare.

Mantenha o relatório privado. Itens exclusivamente manuais não são oportunidades de retomada pela automação. Consulte [responsabilidade](../../../docs/fluxo-de-trabalho.md#responsabilidade-e-início-manual) e [liberações](../../../docs/operacao.md#liberações).

Leia [AGENTS.md](../../../AGENTS.md), as leituras obrigatórias e as [regras de retomada](../../../docs/fluxo-de-trabalho.md#contexto-das-execuções-recorrentes). Confirme ambiente e revisão. Consulte o plugin GitHub primeiro e use `gh` para operações indisponíveis.

1. Liste `repo:wilknisoliveira/living-world is:issue is:open` e `repo:wilknisoliveira/living-world is:pr is:open`. Confira paginação e itens fora do quadro com `-project:wilknisoliveira/1`. Compare labels operacionais e status observáveis com o [Kanban](../../../docs/fluxo-de-trabalho.md#kanban-nativo). Distinga divergência confirmada de campo inacessível.
2. Para cada PR, confira issue, base, SHA atual, rascunho, conflitos, aprovação e checks desse SHA. Separe falha, execução em curso e ausência de CI. Para falhas, resuma o primeiro erro útil e vincule a execução sem publicar segredos ou logs completos.
3. Para itens em progresso, cruze último registro, sessão, branch e PR. Confira as referências administrativas `lw-reservas/*` e o último estado registrado conforme o [protocolo](../../../docs/pilotos-cloud.md#interrupções-e-recuperação). Não recupere nem libere reservas durante a inspeção. Aponte trabalho possivelmente interrompido, PRs duplicadas ou aprovação que antecede novos commits. Confira entregas parciais antes de sugerir o fechamento de uma issue.
4. Relate por prioridade o link, a evidência, o impacto, a próxima ação e quem pode resolvê-la. Separe decisões do PO/CTO de itens retomáveis por Delivery. Se não houver achados, indique a cobertura e eventuais consultas indisponíveis.
5. Encerre com o relatório privado. A inspeção não concede permissão para assumir tarefas, aprovar, integrar, excluir branches ou alterar o quadro.
