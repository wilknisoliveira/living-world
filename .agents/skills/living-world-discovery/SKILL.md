---
name: living-world-discovery
description: Procurar oportunidades de produto e melhorias no Living World em um ciclo de Discovery diário ou sob demanda. Usar para avaliar o backlog e propor até duas tarefas pesquisadas.
---

# Descoberta

1. Leia [AGENTS.md](../../../AGENTS.md) e as leituras obrigatórias. Confirme ambiente, revisão e modo de execução conforme o [fluxo de retomada](../../../docs/fluxo-de-trabalho.md#contexto-das-execuções-recorrentes). Use o plugin GitHub primeiro e `gh` para operações indisponíveis.
2. Separe objetivos aprovados, hipóteses de protótipo e decisões pendentes. Se faltar direção para avaliar uma feature, indique a pergunta ao PO/CTO. Ainda é possível levantar problemas reproduzíveis de implementação ou do fluxo.
3. Busque `repo:wilknisoliveira/living-world is:issue is:open` e repita com `project:wilknisoliveira/1`. Confira PRs abertas, alterações recentes e falhas de CI. Procure também termos equivalentes em itens fechados antes de propor algo. Uma consulta indisponível deve aparecer como limitação.
4. Compare impacto esperado, evidência, dependências e custo das oportunidades. Use a [pesquisa](../living-world-research/SKILL.md) na mesma sessão para preparar cada candidata. Selecione até duas propostas por dia, contando as já criadas por Discovery. Se nenhuma tiver respaldo, encerre com o motivo.
5. Em leitura, devolva apenas as propostas. Com autorização para criar issues, confira duplicatas novamente, reutilize o item equivalente ou abra uma issue por proposta seguindo o [modelo](../../../.github/ISSUE_TEMPLATE/tarefa.md). Registre a origem `source:codex`, a prioridade sugerida, o nível de autonomia e as decisões pendentes conforme a [fila](../../../docs/fluxo-de-trabalho.md#fila-e-autorizações). Preserve os vínculos de sessões existentes.
6. Confira a inclusão no Project e informe links, benefício esperado e decisão solicitada. A proposta por si só não autoriza implementação.
