---
name: living-world-delivery
description: Iniciar ou retomar uma única tarefa autorizada do Living World por ciclo de Delivery, manual ou agendado, até a PR ou uma condição de parada.
---

# Delivery do Living World

Para leitura, use o checkout compartilhado sem criar worktree. Antes de qualquer escrita de arquivos, crie uma [worktree exclusiva desta execução](../../../docs/fluxo-de-trabalho.md#worktree-por-execução). Nunca escreva fora dela. Se não puder confirmar o isolamento, pare.


## Recuperar o estado

1. Aguarde o Cloud ficar disponível. Confirme repositório, branch, revisão local e remota e árvore com `git --no-optional-locks status -sb`, `git rev-parse HEAD` e `git ls-remote --heads origin`. Preserve alterações alheias. Pare diante de divergência que impeça continuar com segurança.
2. Leia [AGENTS.md](../../../AGENTS.md), as leituras obrigatórias e esta skill na revisão aprovada. Após interrupção ou compactação, repita a consulta ao GitHub. Use o plugin primeiro e `gh` para operações indisponíveis.
3. Verifique a issue indicada na sessão ou o trabalho já assumido pela rotina. Consulte também `repo:wilknisoliveira/living-world is:issue is:open label:"status:ready"`. Aplique a [prioridade e as autorizações](../../../docs/fluxo-de-trabalho.md#fila-e-autorizações). Sem retomada, pedido ou item elegível, encerre sem escrita.

## Confirmar a autorização e evitar duplicidade

- Confira no máximo uma entrega por ciclo. Releia a issue aberta, critérios, dependências, histórico da label e decisão da sessão. O status do quadro sozinho não autoriza implementação. Valide o [nível de autonomia](../../../docs/fluxo-de-trabalho.md#autonomia-e-aprovação). No nível 3 exija aprovação da solução pelo PO/CTO. Se faltar autorização, houver conflito ou o escopo mudar, interrompa a implementação e indique a decisão pendente.
- Procure branches e PRs abertas e encerradas pela issue e pela branch de origem. Se a entrega já foi integrada, confira o registro e encerre. Se outra sessão estiver executando ou a responsabilidade estiver incerta, pare. Se a PR já existir, reutilize-a e retome apenas etapas autorizadas pendentes. Se aguarda revisão, informe o link e encerre.
- Ao assumir, registre escopo, autorização e sessão na issue conforme o [fluxo de entrada](../../../docs/fluxo-de-trabalho.md#entrada-e-continuidade). Use `status:in-progress` preservando as demais dimensões. Confira novamente a reserva e as referências antes de escrever código. Uma label isolada não garante exclusão mútua.

## Executar e conferir

1. Na nova worktree, retome a branch da entrega pelo SHA remoto ou inicie a mudança a partir de `dev` conforme as [regras de PR](../../../docs/fluxo-de-trabalho.md#branches-e-pull-requests). Limite o diff ao escopo autorizado.
2. Revise o próprio diff, execute os testes aplicáveis e confira `git diff --check` e `git diff --cached --check`. Registre falhas e verificações indisponíveis. Faça commit apenas dos arquivos da entrega e push normal. Em conflito, preserve o trabalho e informe o bloqueio.
3. Se o pacote ainda estiver em construção, registre o SHA remoto e o próximo passo na issue e encerre sem abrir PR. Na retomada, preserve a branch remota. Quando o pacote estiver pronto, confira o diff acumulado contra `dev`. Antes de abrir uma PR, consulte novamente as PRs da branch. Abra ou atualize uma única PR para `dev`. Inclua issue, escopo, aceite, testes, limitações e nota de versão. Evite fechar uma issue parcialmente atendida. Confira base, origem, SHA e CI. Use `status:review` ao encaminhar a tarefa para revisão.
4. Respeite as proteções e o limite da execução. Em piloto sem merge, pare na PR. Merge autônomo depende da ativação validada, nível 1, aceite e CI verde no commit atual. Nos níveis 2 e 3 exija aprovação do PO/CTO vinculada à PR e ao commit revisado. Reavalie após novos commits.

## Registrar e encerrar

Em modo de leitura, devolva apenas o relatório. Com escrita autorizada, releia a issue antes de atualizar o progresso em cada etapa persistente. Preserve o vínculo da sessão e edições alheias. Registre issue, branch, SHA, PR, verificações, bloqueios e próximo passo. Após integração confirmada, aplique `status:integrated` conforme o fluxo. Encerre sem iniciar outra tarefa.
