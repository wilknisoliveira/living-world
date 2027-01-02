---
name: living-world-research
description: Investigar uma proposta ou issue específica do Living World para esclarecer escopo, alternativas, evidências e critérios de aceite antes da implementação.
---

# Pesquisa de uma proposta

Para leitura, use o checkout compartilhado sem criar worktree. Antes de qualquer escrita de arquivos, crie uma [worktree exclusiva desta execução](../../../docs/fluxo-de-trabalho.md#worktree-por-execução). Nunca escreva fora dela. Se não puder confirmar o isolamento, pare.

Herde as restrições da rotina solicitante. Se o início for exclusivamente manual, exija o pedido direto do responsável antes de pesquisar. Consulte [responsabilidade](../../../docs/fluxo-de-trabalho.md#responsabilidade-e-início-manual) e [liberações](../../../docs/operacao.md#liberações).

Use na sessão que solicitou a investigação. Receba a issue ou a pergunta de Discovery, Delivery ou do PO/CTO e respeite o modo de leitura ou escrita da chamada.

1. Consulte [AGENTS.md](../../../AGENTS.md), as leituras obrigatórias e a [regra de registro](../../../docs/fluxo-de-trabalho.md#como-manter-o-registro). Confirme a revisão analisada. Leia a issue, discussões relacionadas e PRs pelo plugin GitHub ou, se indisponível, por `gh`.
2. Formule a pergunta e identifique o que já foi aprovado. Procure a evidência no checkout e nas fontes primárias pertinentes. Cite caminhos, revisões ou URLs. Para defeitos, descreva passos de reprodução, resultado esperado e observado. Identifique o que ficou sem verificação.
3. Compare alternativas pelos mesmos critérios de benefício, custo, riscos e dependências. Se envolver NPCs, identifique decisões com inferência e estime chamadas, latência e custo conforme a população. Explicite hipóteses e dados ausentes.
4. Devolva um resumo utilizável no [modelo de tarefa](../../../.github/ISSUE_TEMPLATE/tarefa.md) com objetivo, evidência, alternativas, recomendação, limites, critérios verificáveis e decisões pendentes. Indique o [nível de autonomia](../../../docs/fluxo-de-trabalho.md#autonomia-e-aprovação) e quem precisa decidir. Preserve a distinção entre recomendação e aprovação.
5. Se outra rotina chamou a pesquisa, devolva o resultado a ela para um único registro. Se a atualização direta estiver autorizada, releia a issue, preserve edições e aprovações, acrescente somente resultados novos e vincule as fontes. Ao mudar o escopo, sinalize a necessidade de reavaliação. Encerre sem implementar.
