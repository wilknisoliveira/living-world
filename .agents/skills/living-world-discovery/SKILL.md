---
name: living-world-discovery
description: Procurar oportunidades de produto e melhorias no Living World em um ciclo de Discovery diário ou sob demanda. Verificar direção, backlog e evidências antes de propor algo. Encerrar sem sugestões é um resultado válido.
---

# Descoberta

Para leitura, use o checkout compartilhado sem criar worktree. Antes de qualquer escrita de arquivos, crie uma [worktree exclusiva desta execução](../../../docs/fluxo-de-trabalho.md#worktree-por-execução). Nunca escreva fora dela. Se não puder confirmar o isolamento, pare.

Conte itens exclusivamente manuais na cobertura. Não os pesquise, atualize ou duplique. Antes de publicar, confirme a liberação para Discovery na #2. Consulte [responsabilidade](../../../docs/fluxo-de-trabalho.md#responsabilidade-e-início-manual) e [liberações](../../../docs/operacao.md#liberações).

Leia [AGENTS.md](../../../AGENTS.md) e as leituras obrigatórias. Confirme ambiente, revisão e modo de execução conforme o [fluxo de retomada](../../../docs/fluxo-de-trabalho.md#contexto-das-execuções-recorrentes). Use o plugin GitHub primeiro e `gh` para operações indisponíveis.

## Fontes em ordem

Consulte a revisão aprovada de dev e registre fontes indisponíveis. Os caminhos de produto são previstos. Não crie documentos ausentes nem preencha lacunas com hipóteses.

| Ordem | Fonte | Uso |
| --- | --- | --- |
| D1 | `docs/produto/visao.md` e decisões explícitas do PO/CTO | Cite o objetivo aprovado. Sem direção, encerre a investigação de produto. A #10 continua exclusivamente manual. |
| D2 | `docs/produto/restricoes.md` e decisões registradas | Respeite limites e exclua ideias rejeitadas ou dependentes de decisão. |
| D3 | `docs/produto/funcionalidades.md` | Localize capacidades, limitações e caminhos. Ausência no catálogo não prova lacuna. |
| D4 | GitHub Issues → `repo:wilknisoliveira/living-world is:issue is:open` | Pagine todo o backlog, inclusive fora de `project:wilknisoliveira/1`. Compare o Project. Identifique trabalho planejado. |
| D5 | Pull Requests abertas, em consulta separada | Identifique trabalho em implementação. Não o conte como entregue. |
| D6 | Issues encerradas, discussões e PRs relacionadas | Procure sinônimos, decisões rejeitadas e entregas anteriores. Verifique o motivo do fechamento. |
| D7 | GitHub Releases e histórico de dev desde o último ciclo bem-sucedido | Distinga integrado de publicado. Sem referência anterior, use as últimas entregas relevantes e declare o recorte. |
| D8 | Código e testes do componente escolhido na dev | Confira apenas caminhos relacionados para verificar capacidades reais e limitações. |
| D9 | Feedback e métricas do produto, quando disponíveis | Valide o impacto na área escolhida. Informe lacunas sem inventar demanda. |
| D10 | Web, produtos semelhantes, documentação oficial e pesquisas | Investigue apenas perguntas específicas ainda abertas. Cite fontes e avalie aplicabilidade. |

Antes de D8, selecione **uma área por ciclo**. Priorize indicação do PO, depois feedback ou necessidade conhecida, implementação recente e por fim a área há mais tempo sem análise segundo relatórios privados disponíveis. Sem evidência para selecionar uma área, encerre. D9 aprofunda sinais conhecidos. D10 é opcional.

## Decisão

Avalie melhoria, ampliação, inovação, simplificação, integração ou lacuna nessa área. Se houver desvio de comportamento esperado, indique Maintenance no relatório privado. Sem cobertura suficiente do backlog ou evidência do estado atual, não proponha nem publique.

1. **Duplicidade.** Compare problema, público afetado, resultado e critérios de aceite. Leia descrições, checklists e discussões relacionadas mesmo quando os títulos diferirem. Busque sinônimos em issues fechadas e PRs. Descarte o que outra tarefa ou subtarefa já cobre. Cite o item no relatório privado. Só acrescente evidência inédita ao item existente se autorizado. Em caso de sobreposição incerta, não abra outra issue.
2. **Fundamento.** Para cada candidata restante, use a [pesquisa](../living-world-research/SKILL.md) na mesma sessão. Exija evidência verificável, impacto concreto, vínculo com a direção aprovada, razão para agir agora e critério de aceite observável. Compare alternativas, custo e dependências. Descarte ideias genéricas, especulativas ou que dependam de decisões ainda abertas.
3. **Resultado.** Zero propostas é um ciclo bem-sucedido. Se nada passar, encerre com um resumo privado do motivo, sem criar issues ou comentários de rotina. Duas propostas por dia é o teto acumulado entre execuções. Verifique o que Discovery já publicou no dia, inclusive itens fechados. Em leitura, devolva apenas o relatório.
4. **Publicação autorizada.** Antes de cada criação, repita a busca de equivalentes e confira o limite diário. Se não puder confirmar ambos, pare. Abra uma issue por proposta seguindo o [modelo](../../../.github/ISSUE_TEMPLATE/tarefa.md). Registre `source:codex`, prioridade, autonomia e decisões pendentes conforme a [fila](../../../docs/fluxo-de-trabalho.md#fila-e-autorizações). Preserve vínculos existentes, confira inclusão no Project e informe links e decisão solicitada. Uma proposta não autoriza implementação.
