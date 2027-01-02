---
name: living-world-discovery
description: Procurar oportunidades de produto e melhorias no Living World em um ciclo de Discovery diário ou sob demanda. Verificar direção, backlog e evidências antes de propor algo. Encerrar sem sugestões é um resultado válido.
---

# Descoberta

Para leitura, use o checkout compartilhado sem criar worktree. Antes de qualquer escrita de arquivos, crie uma [worktree exclusiva desta execução](../../../docs/fluxo-de-trabalho.md#worktree-por-execução). Nunca escreva fora dela. Se não puder confirmar o isolamento, pare.

Conte itens exclusivamente manuais na cobertura. Não os pesquise, atualize ou duplique. Antes de publicar, confirme a liberação para Discovery na #2. Consulte [responsabilidade](../../../docs/fluxo-de-trabalho.md#responsabilidade-e-início-manual) e [liberações](../../../docs/operacao.md#liberações).

1. Leia [AGENTS.md](../../../AGENTS.md) e as leituras obrigatórias. Confirme ambiente, revisão e modo de execução conforme o [fluxo de retomada](../../../docs/fluxo-de-trabalho.md#contexto-das-execuções-recorrentes). Use o plugin GitHub primeiro e `gh` para operações indisponíveis.
2. **Direção.** Identifique o objetivo aprovado pelo PO/CTO e cite onde foi registrado. Hipóteses do protótipo, perguntas em aberto e ideias no backlog não equivalem a decisões. Enquanto o núcleo do produto estiver indefinido, não proponha funcionalidades, mecânicas, arquitetura ou stack. Não converta a falta de direção em novas tarefas. Limite a análise a problemas observados em trabalho já autorizado.
3. **Cobertura.** Liste todas as páginas de `repo:wilknisoliveira/living-world is:issue is:open`, inclusive itens sem label ou fora do Project. Compare com `project:wilknisoliveira/1`. Confira PRs, alterações recentes e falhas de CI. Se não conseguir verificar o backlog completo, relate a limitação e encerre sem propor nem publicar.
4. **Duplicidade.** Compare problema, público afetado, resultado e critérios de aceite. Leia descrições, checklists e discussões relacionadas mesmo quando os títulos diferirem. Busque sinônimos em issues fechadas e PRs. Descarte o que outra tarefa ou subtarefa já cobre. Cite o item no relatório privado. Só acrescente evidência inédita ao item existente se autorizado. Em caso de sobreposição incerta, não abra outra issue.
5. **Fundamento.** Para cada candidata restante, use a [pesquisa](../living-world-research/SKILL.md) na mesma sessão. Exija evidência verificável, impacto concreto, vínculo com a direção aprovada, razão para agir agora e critério de aceite observável. Compare alternativas, custo e dependências. Descarte ideias genéricas, especulativas ou que dependam de decisões ainda abertas.
6. **Resultado.** Zero propostas é um ciclo bem-sucedido. Se nada passar, encerre com um resumo privado do motivo, sem criar issues ou comentários de rotina. Duas propostas por dia é o teto acumulado entre execuções. Verifique o que Discovery já publicou no dia, inclusive itens fechados. Em leitura, devolva apenas o relatório.
7. **Publicação autorizada.** Antes de cada criação, repita a busca de equivalentes e confira o limite diário. Se não puder confirmar ambos, pare. Abra uma issue por proposta seguindo o [modelo](../../../.github/ISSUE_TEMPLATE/tarefa.md). Registre `source:codex`, prioridade, autonomia e decisões pendentes conforme a [fila](../../../docs/fluxo-de-trabalho.md#fila-e-autorizações). Preserve vínculos existentes, confira inclusão no Project e informe links e decisão solicitada. Uma proposta não autoriza implementação.
