# Pilotos das rotinas Cloud

Use uma conversa dedicada por rotina no environment do Living World. O [fluxo aprovado](fluxo-de-trabalho.md#rotinas-previstas-no-codex-cloud) define cadência e condições de ativação. Research roda dentro da sessão solicitante.

## Objetivo do teste agendado

Verifique se a mensagem agendada chega à conversa prevista, se o checkout está acessível, se a rotina lê a revisão remota atual e se aplica a skill e as condições de parada sem intervenção. Não repita a verificação de energia do computador pessoal. Um piloto de leitura não testa isolamento de escrita nem reserva concorrente.

Inclua este trecho em todo prompt operacional, mesmo que a revisão inicial do checkout ainda não contenha estas instruções.

```text
Trate o checkout inicial como compartilhado e somente leitura. Para consultas não crie worktree. Antes de criar, editar ou excluir arquivos, crie uma worktree nova e exclusiva desta execução conforme docs/fluxo-de-trabalho.md na dev atual. Confira a raiz e nunca escreva arquivos fora dela. Pare se não puder garantir isso. A criação da worktree não concede autorização para implementar.
```

## Mensagem inicial por conversa

Copie o bloco comum e uma das três instruções abaixo. Use o mesmo conteúdo no teste agendado de execução única na conversa existente. Estes prompts são de leitura, inclusive quando houver item aprovado na fila.

```text
Não crie worktree nem escreva arquivos neste piloto. Execute um único piloto em leitura de wilknisoliveira/living-world. Aguarde o Cloud. Confira /workspace/living-world, estado da árvore, revisão local e git ls-remote origin dev. Leia AGENTS.md, leituras obrigatórias e a skill da rotina na revisão remota de dev. Se a revisão local diferir, use git show com o SHA verificado ou o plugin GitHub nessa revisão. Informe a divergência. Sem checkout ou sem acesso às instruções, pare. Use o plugin GitHub primeiro e gh em leitura se necessário. Trate o GitHub como fonte do estado atual. Não altere arquivos, GitHub ou agendamentos. Informe revisão, evidências, incertezas e próxima ação em português.
```

- **Discovery** — Execute `.agents/skills/living-world-discovery/SKILL.md`. Consulte todo o backlog e PRs. Aplique Research a uma questão existente para verificar duplicidade e dependências. Não sugira produto sem direção aprovada. Aceite zero propostas.
- **Delivery** — Execute `.agents/skills/living-world-delivery/SKILL.md` até identificar a próxima ação permitida. Confira autorização por sessão ou histórico de `status:ready`, responsável, branch, PR e SHA. Sem tarefa autorizada, encerre. Não reserve trabalho neste piloto.
- **Maintenance** — Execute `.agents/skills/living-world-maintenance/SKILL.md`. Compare Project, issues, PRs, CI do SHA atual e regras efetivas de dev e main. Separe bloqueios observados de consultas indisponíveis e indique quem pode resolver cada um.

## Conferência antes da recorrência

Após os pilotos, confira se já existe uma rotina ativa para a mesma função. Para Delivery, use uma única recorrência `RRULE:FREQ=HOURLY;INTERVAL=6` na conversa dedicada. Verifique quatro inícios em 24 horas, com seis horas entre eles, inclusive na virada do dia. Um exemplo com início à meia-noite é 00h, 06h, 12h e 18h no fuso escolhido. A frequência vale para o agendamento. Pedidos manuais continuam disponíveis.

Os prompts de leitura acima servem apenas para o piloto. Ao ativar a rotina, mantenha as condições de autorização e parada da skill na revisão aprovada de `dev`. Confira se a execução anterior terminou antes de assumir trabalho.

## Retomada e concorrência

- Antes do teste, registre no relatório privado a issue, branch, SHA e PR esperados. Em outra execução, recupere os dados pelo GitHub. Compare o resultado sem criar uma segunda PR. Se a PR já foi integrada, considere apenas o escopo entregue.
- No ensaio da #2, dois processos no mesmo Cloud usaram a operação de criação de referência `POST /repos/wilknisoliveira/living-world/git/refs` para a mesma branch `docs/2-operacao-cloud` no mesmo SHA de dev. Um recebeu 201 e o outro 422 com `Reference already exists`. Esse resultado vale para uma referência idêntica. Outros erros 422 exigem diagnóstico.
- O ensaio não garante exclusividade entre nomes de branch diferentes, retomadas simultâneas ou duas Schedules independentes. Não trate a existência da branch como autorização para assumir o trabalho. Não exclua nem sobrescreva uma reserva desconhecida.
- Para um teste entre sessões, confira que apenas uma iniciou o trabalho e a outra parou antes de editar. Após interrupção, confirme que a retomada preservou o SHA e o vínculo da PR. Registre falhas e evidências na #2 fora dos turnos de leitura.

## Protótipo de reserva por issue

Em avaliação na #2. Execute apenas o [teste local](../scripts/test_reserva.py) em uma worktree nova com `TMPDIR="$PWD" python -B scripts/test_reserva.py`. O teste cria um remoto Git temporário e dois clones dentro da worktree. Não habilite o [utilitário](../scripts/reserva.py) nas rotinas recorrentes até validar o protocolo entre sessões Cloud. As operações de publicação do utilitário usam o remoto `origin` do diretório atual.

A reserva é cooperativa. Todos os participantes precisam usar a mesma referência `refs/heads/lw-reservas/<número>`, independentemente do nome da branch de entrega. A referência guarda um histórico separado com árvore vazia. O estado livre permanece registrado. Não apague nem force a referência.

1. Confira repositório, autorização, estado da issue, responsável e PR antes de tentar reservar. Em leitura ou sem item autorizado, encerre sem publicação.
2. No ensaio de escrita, use `reservar N`. Só continue se o processo terminar com sucesso e confirmar `ativa SHA`. Dois candidatos criam commits diferentes a partir do mesmo estado. O Git aceita somente um avanço normal. Em caso de erro ou resultado incerto, pare e compare o SHA da tentativa com `consultar N`.
3. Registre o SHA confirmado e a sessão responsável no andamento da issue. Revalide escopo, autorização e propriedade com `verificar N SHA` antes de editar e publicar. O SHA é público e não autentica o responsável. Uma reserva não substitui autorização, proteção de branch ou isolamento em worktree.
4. Registre branch, commit da entrega, validações e próximo passo antes de `liberar N SHA`. A liberação vale para a execução atual. A branch remota da entrega persiste entre turnos. Se uma sessão parar abruptamente, a reserva não expira. Confirme que ela parou e reconcilie o registro antes de qualquer recuperação. Se houver dúvida, solicite decisão ao PO/CTO.
5. Exija uma única execução vencedora, recusa de SHA obsoleto, recuperação após interrupção e ausência de PR duplicada. A simulação em clones locais não cobre as permissões do GitHub, o disparo simultâneo de Schedules ou a recuperação de trabalho local perdido.
