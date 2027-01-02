---
name: living-world-delivery
description: Iniciar ou retomar uma única tarefa autorizada do Living World por ciclo de Delivery, manual ou agendado, até a PR ou uma condição de parada.
---

# Delivery do Living World

Para leitura, use o checkout compartilhado sem criar worktree. Antes de qualquer escrita de arquivos, crie uma [worktree exclusiva desta execução](../../../docs/fluxo-de-trabalho.md#worktree-por-execução). Nunca escreva fora dela. Se não puder confirmar o isolamento, pare.

Antes de selecionar, confira o responsável, a autorização e eventuais restrições do piloto. Não promova um piloto pendente de aprovação à fila por conta própria. Retome apenas trabalho próprio ou repassado explicitamente. A consulta da #2 não autoriza assumi-la. Consulte [responsabilidade](../../../docs/fluxo-de-trabalho.md#responsabilidade-e-início-manual) e [liberações](../../../docs/operacao.md#liberações).

## Recuperar o estado

1. Aguarde o Cloud ficar disponível. Confirme repositório, branch, revisão local e remota e árvore com `git --no-optional-locks status -sb`, `git rev-parse HEAD` e `git ls-remote --heads origin`. Preserve alterações alheias. Pare diante de divergência que impeça continuar com segurança.
2. Leia [AGENTS.md](../../../AGENTS.md), as leituras obrigatórias e esta skill na revisão aprovada. Após interrupção ou compactação, repita a consulta ao GitHub. Use o plugin primeiro e `gh` para operações indisponíveis.
3. Verifique a issue indicada na sessão ou o trabalho já assumido pela rotina. Consulte também `repo:wilknisoliveira/living-world is:issue is:open label:"status:ready"`. Aplique a [prioridade e as autorizações](../../../docs/fluxo-de-trabalho.md#fila-e-autorizações). Sem retomada, pedido ou item elegível, encerre sem escrita.

## Confirmar a autorização e evitar duplicidade

- Confira no máximo uma entrega por ciclo. Releia a issue aberta, critérios, dependências, histórico da label e decisão da sessão. O status do quadro sozinho não autoriza implementação. Valide o [nível de autonomia](../../../docs/fluxo-de-trabalho.md#autonomia-e-aprovação). No nível 3 exija aprovação da solução pelo PO/CTO. Se faltar autorização, houver conflito ou o escopo mudar, interrompa a implementação e indique a decisão pendente.
- Procure branches e PRs abertas e encerradas pela issue e pela branch de origem. Se a entrega já foi integrada, confira o registro e encerre. Se outra sessão estiver executando ou a responsabilidade estiver incerta, pare. Se a PR já existir, reutilize-a e retome apenas etapas autorizadas pendentes. Se aguarda revisão, informe o link e encerre.
- Em leitura, pare com o diagnóstico antes de reservar. Para escrita, siga o [protocolo de reserva](../../../docs/pilotos-cloud.md#reserva-por-issue) aprovado na dev. Até a validação entre sessões e a ativação registradas na #2, restrinja o protocolo aos ensaios autorizados. Sem autorização de escrita, encerre em leitura.
- Antes da ativação, somente em pedido manual direto fora dos ensaios, confirme a responsabilidade e ausência de disputa antes de cada ação. Use a worktree exclusiva. Nesse caso, pule apenas os comandos de reserva e o registro de seu SHA.
- Com protocolo ativo ou em ensaio autorizado, crie a worktree exclusiva e execute `python -B scripts/reserva.py reservar N` com o número da issue. Só prossiga com sucesso e confirmação de `ativa SHA`. Preserve esse SHA. Diante de disputa ou estado incerto, pare sem editar. Reserva abandonada requer [reconciliação](../../../docs/pilotos-cloud.md#interrupções-e-recuperação).
- Ao assumir, registre o SHA de reserva quando aplicável, escopo, autorização e sessão na issue conforme o [fluxo de entrada](../../../docs/fluxo-de-trabalho.md#entrada-e-continuidade). Use `status:in-progress` preservando as demais dimensões. Confira novamente a reserva e as referências antes de escrever código. Uma label isolada não garante exclusão mútua.

## Executar e conferir

1. Quando houver reserva, execute `python -B scripts/reserva.py verificar N SHA` antes da primeira edição, de cada push e de ações na PR ou issue. Se falhar, pare. Na nova worktree, retome a branch da entrega pelo SHA remoto ou inicie a mudança a partir de `dev` conforme as [regras de PR](../../../docs/fluxo-de-trabalho.md#branches-e-pull-requests). Limite o diff ao escopo autorizado.
2. Revise o próprio diff, execute os testes aplicáveis e confira `git diff --check` e `git diff --cached --check`. Registre falhas e verificações indisponíveis. Faça commit apenas dos arquivos da entrega e push normal. Em conflito, preserve o trabalho e informe o bloqueio.
3. Se o pacote ainda estiver em construção, registre o SHA remoto e o próximo passo na issue e encerre sem abrir PR. Na retomada, preserve a branch remota. Quando o pacote estiver pronto, confira o diff acumulado contra `dev`. Antes de abrir uma PR, consulte novamente as PRs da branch. Abra ou atualize uma única PR para `dev`. Inclua issue, escopo, aceite, testes, limitações e nota de versão. Evite fechar uma issue parcialmente atendida. Confira base, origem, SHA e CI. Use `status:review` ao encaminhar a tarefa para revisão.
4. Respeite as proteções e o limite da execução. Em piloto sem merge, pare na PR. Merge autônomo depende da ativação validada, nível 1, aceite e CI verde no commit atual. Nos níveis 2 e 3 exija aprovação do PO/CTO vinculada à PR e ao commit revisado. Reavalie após novos commits.

## Registrar e encerrar

Em modo de leitura, devolva apenas o relatório. Com escrita autorizada, releia a issue antes de atualizar o progresso em cada etapa persistente. Preserve o vínculo da sessão e edições alheias. Registre issue, branch, SHA, PR, verificações, bloqueios e próximo passo. Após integração confirmada, aplique `status:integrated` conforme o fluxo. Em todo encerramento normal com reserva própria, inclusive pacote parcial, finalize o registro e execute `python -B scripts/reserva.py liberar N SHA` antes de remover a worktree limpa. Em falha, preserve as evidências para reconciliação. Encerre sem iniciar outra tarefa.
