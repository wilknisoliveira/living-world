# Fluxo de trabalho do Living World

O PO/CTO define a direção do produto e as decisões técnicas de maior impacto. O Codex Cloud pesquisa oportunidades, executa o trabalho autorizado e apresenta resultados. O GitHub mantém o histórico compartilhado. O GitHub Actions cuida de CI/CD e de integrações pontuais com o Codex.

Este documento registra as regras acordadas. A [issue de implantação #2](https://github.com/wilknisoliveira/living-world/issues/2) indica quais integrações, verificações e rotinas já funcionam. A primeira entrega é documental. As rotinas e o merge automático dependem dos pilotos registrados no checklist.

## Como manter o registro

Ao fim de cada turno que alterar uma decisão sobre o fluxo, atualize a seção correspondente e registre a razão de mudanças relevantes no histórico abaixo. Atualize também o checklist da #2 enquanto estiver aberta. Releia a issue antes de editar, preserve alterações alheias e vincule evidências de execução. Marque uma integração como concluída depois de testá-la.

Os modelos de [issue](../.github/ISSUE_TEMPLATE/tarefa.md) e [PR](../.github/pull_request_template.md) ficam em `.github/`. A exibição automática pelo GitHub depende da presença na branch padrão. Cada tarefa tem uma issue com objetivo, contexto, pesquisa resumida, critérios de aceite, dependências, nível de autonomia e decisões pendentes. Registre nela o resultado, a PR e as verificações realizadas. Uma nova sessão deve conseguir retomar o trabalho por esses registros. Decisões arquiteturais duradouras merecem um registro próprio ligado à issue.

## Fila e autorizações

A issue é a fonte de verdade. O Project nº 1 de `wilknisoliveira` organiza as mesmas issues para acompanhamento visual. O PO/CTO confirmou a visibilidade privada do quadro. Título, corpo, comentários e labels das issues são públicos.

- Consulte o plugin GitHub primeiro. Use a CLI `gh` para operações ausentes. Filtre por `repo:wilknisoliveira/living-world is:issue project:wilknisoliveira/1` para conferir o vínculo. Na triagem, procure também `-project:wilknisoliveira/1` para recuperar itens ausentes.
- Use uma label por dimensão exclusiva. Convenção configurada no repositório em GitHub Labels — `priority:p0` a `priority:p3` em ordem decrescente de urgência, `autonomy:full`, `autonomy:implement` ou `autonomy:approval` para os níveis 1, 2 e 3, `source:manual` ou `source:codex` para origem. Combine tipo e área com `needs:po` e `needs:cto` quando houver decisão pendente.
- Use uma label operacional da tabela por vez. Preserve as demais classificações ao mudar de fase. Acesse a issue pelo card para editar labels. Resolva sinais conflitantes antes de iniciar o trabalho. Consulte o histórico de aplicação da label e o escopo aprovado para validar a autorização.
- Use milestones para objetivos e versões planejadas. Registre a versão publicada na GitHub Release e vincule as issues entregues.

| Label operacional | Condição | Status nativo correspondente |
| --- | --- | --- |
| `status:backlog` | Ideia registrada | Backlog |
| `status:research` | Pesquisa ou decisão pendente | Backlog ou In progress |
| `status:ready` | Escopo e critérios claros, dependências resolvidas, implementação autorizada | Todo |
| `status:in-progress` | Uma sessão assumiu o trabalho | In progress |
| `status:review` | PR aberta para revisão | In review |
| `status:integrated` | Mudança incorporada à dev | Done se o aceite da issue estiver completo |
| `status:released` | Publicação verificada e versão registrada | Done |

### Responsabilidade e início manual

Antes de pesquisar, assumir ou retomar, verifique o escopo, a sessão responsável e as restrições na issue. `source:manual` indica origem. Uma instrução explícita de início exclusivo pelo PO/CTO prevalece sobre prioridade, label, coluna, dependência ou autorização genérica da rotina. Na [#10](https://github.com/wilknisoliveira/living-world/issues/10), somente o pedido direto de wilknisoliveira em sessão manual inicia o trabalho. Rotinas podem ler para detectar cobertura e dependências. Não pesquisar, propor, assumir, retomar ou atualizar esse item por automação.

Consultar a #2 para verificar ativação não transfere a tarefa. Só retome trabalho da própria rotina com escopo vigente ou repasse explícito e permitido. Se faltar comprovação, pare. Um pedido e uma label para a mesma entrega representam uma única autorização. Reconfira sessão, reserva, branch e PR antes de agir.

## Kanban nativo

O GitHub permite filtrar e exibir labels no quadro. Colunas aceitam seleção única ou iteração. O agrupamento por labels é indisponível. Use as [visões operacionais](operacao.md#visões-do-project). Verifique a inclusão automática para o repositório com filtro `is:issue`.

O PO/CTO ativou **Workflows → Statuses → Sync with issue status** no Project nº 1. O recurso está em prévia pública. A sincronização usa opções do campo **Status** com nomes correspondentes aos status das issues. Mover para Done pode fechar a issue e voltar para um status aberto pode reabri-la.

- **Configuração conferida pelo PO/CTO.** Colunas Backlog, Todo, In progress, In review e Done. Workflows de inclusão automática, fechamento, merge de PR e reabertura conferidos.
- **Quadro → issue.** Após renomear Ready para Todo, mover a #1 de Backlog para Todo no quadro atualizou o status nativo. A API e a busca `project:wilknisoliveira/1 is:issue status:Todo` confirmaram a alteração.
- **Issue → quadro.** Restaurar a #1 de Todo para Backlog pela API manteve a issue aberta e gerou um novo evento no Project. O teste anterior com In progress e retorno a Backlog também gerou eventos `project_v2_item_status_changed` em `GET /repos/{owner}/{repo}/issues/{number}/timeline`. Esses eventos confirmam mudanças no Project. A integração atual não expõe os valores de destino por essa consulta.
- **Operação.** Busque `status:"In progress"` para o status nativo e `label:"status:ready"` para a fila autorizada. Atualize o status nativo por `PATCH /repos/{owner}/{repo}/issues/{number}` com o campo `status`. Atribuir uma pessoa pode gerar Todo e vincular uma PR pode gerar In progress ou In review. Nunca deduza autorização de implementação ou merge apenas da coluna, do status nativo ou do evento.

A operação independe de leitura e escrita diretas nos campos do Project. Reavalie essa integração se o conector ganhar suporte. Reserve a intermediação pelo Actions como último recurso. O PO/CTO administra proteções de branch e permissões do repositório.

Referências: [quadro](https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-board-layout), [status de issues](https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issue-statuses), [sincronização](https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/using-the-built-in-automations#enabling-issue-status-sync).

## Entrada pelo diretório do Cloud

Ensaio da #2. Quando a conversa começa em `/workspace`, o Codex pode deixar de descobrir o AGENTS.md do repositório filho. O [arquivo de entrada](../.codex/workspace.md) encaminha pedidos do Living World à revisão atual de dev.

Após aprovação e integração, instale no setup do ambiente antes de abrir a conversa. Use uma revisão aprovada que contenha os dois arquivos. Se o checkout inicial estiver defasado, use uma worktree dedicada e persistente, irmã do checkout, sem trocar a branch compartilhada. Exemplo para a primeira instalação com o SHA de dev confirmado após o merge e disponível localmente:

```sh
git -C /workspace/living-world worktree add --detach /workspace/lw-entrada "$SHA" &&
sh /workspace/lw-entrada/scripts/vincular-workspace.sh
```

O [instalador](../scripts/vincular-workspace.sh) cria apenas o link `AGENTS.md` no diretório pai da raiz que contém o script. Essa operação de provisionamento é exclusiva do setup autorizado. Não execute em rotinas ou worktrees temporárias. Em nova execução na mesma instância, confira a origem e a revisão da worktree existente e repita apenas o instalador. Ele aceita o próprio link e recusa outros destinos ocupados. Mantenha a origem enquanto o link existir. Para reverter, remova apenas o link após conferir o destino com `readlink`.

O teste com `codex debug prompt-input` em diretório isolado verifica a descoberta local. Para validar o Cloud, repita o ensaio abaixo em nova conversa e confira a existência do link nessa instância. Não deduza persistência entre instâncias pelo resultado da CLI.

## Validação do início de sessão manual

Para testar a [inicialização](../AGENTS.md#início-de-sessão), compare o HEAD inicial, o SHA consultado em dev e a issue identificada pelo objetivo. A sessão de coordenação registra as evidências na #2 após o ensaio. Ao abrir uma conversa nova, o PO/CTO repete o pedido original sem revelar a issue, a branch ou o marcador.

Enquanto o ensaio estiver pendente na #2, se uma nova conversa manual receber pedido direto para iniciar o direcionamento do produto, inclua na primeira resposta uma linha com o marcador `JATOBÁ-83`, issue encontrada, branch e HEAD iniciais, SHA da `work` local, SHA da `dev` remota e destino de `/workspace/AGENTS.md`. Indique se recebeu as instruções de entrada automaticamente ou se precisou buscá-las. Após o encerramento registrado na #2, omita essa linha.

Consulte `git rev-parse --verify refs/heads/work` no repositório inicial e `readlink -e /workspace/AGENTS.md`. Registre ausências. Antes de responder, confira novamente HEAD e `work`. Preserve ambos, sem sincronização manual.

Compare com a linha de base da #2. O marcador da revisão remota com `work` defasada demonstra atualização de contexto. SHAs iguais indicam alinhamento na observação. Para atribuí-lo a uma atualização automática, confirme que a mesma instância partiu de uma revisão anterior e descarte intervenção manual. Se a sessão usar outro checkout ou faltar evidência, registre a limitação.

## Entrada e continuidade

1. **Pedido manual.** Após o [início de sessão](../AGENTS.md#início-de-sessão), consulte as issues abertas do repositório, incluindo itens fora do Project. Compare objetivo, descrição e critérios de aceite. Confira também itens encerrados antes de criar uma tarefa. Se houver mais de uma correspondência plausível, esclareça o escopo antes de vincular. Para uma discussão exploratória, apresente o vínculo encontrado sem assumir trabalho. Um pedido direto do PO/CTO para iniciar o direcionamento do Living World permite iniciar a discussão da #10 e registrar o vínculo da sessão responsável conforme o item 3. Preserve vínculos anteriores e não transfira uma tarefa em disputa. Essa iniciativa não autoriza implementar o produto.
2. **Descoberta diária.** Siga as [fontes D1–D10](../.agents/skills/living-world-discovery/SKILL.md#fontes-em-ordem). Confirme a direção aprovada antes de investigar produto. Selecione uma área por ciclo. Sem cobertura do backlog, evidência de benefício ou verificação do estado atual, encerre sem propor. Zero propostas é válido. O teto diário é de duas.
3. **Conversa privada.** Use o título `[#<número>] <assunto>`. O PO/CTO autorizou a publicação do endereço direto da sessão de trabalho na issue pública. Use `[Abrir sessão no Codex](https://chatgpt.com/local/<CODEX_THREAD_ID>)` com o ID da conversa responsável pela tarefa. O proprietário validou a reabertura da #2. Preserve o vínculo principal ao executar triagens e pilotos. Não gere links de compartilhamento. Se o ID não estiver disponível, use a referência à issue no título e deixe a URL pendente.
4. **Autorização.** O PO/CTO pode pedir a implementação na sessão ou aplicar `status:ready` na issue, inclusive pelo card. Registre a decisão e o escopo. Antes de marcar uma tarefa como pronta, confirme que o nível permite implementação autônoma e que não há restrição adicional de início ou piloto pendente de aprovação. Reavalie o escopo se a issue mudar. A aprovação do merge segue a tabela abaixo.

## Autonomia e aprovação

| Nível | Exemplos | Implementação | Merge em `dev` |
| --- | --- | --- | --- |
| 1 | Documentação rotineira, testes, correção localizada reproduzível, feature básica já prevista no escopo aprovado | Autônoma | Após habilitação de merge autônomo, CI e aceite |
| 2 | Feature dentro da direção aprovada com mudança perceptível de comportamento, visual ou regras | Autônoma | PO/CTO aprova a entrega |
| 3 | Direção de produto, stack, arquitetura, persistência, custos de LLM, serviços pagos, permissões e políticas de automação ou deploy | PO/CTO aprova a solução antes do código | PO/CTO aprova a entrega |

Pesquisa e abertura de propostas são permitidas nos três níveis dentro das [restrições da issue](#responsabilidade-e-início-manual) e do [modo habilitado](operacao.md#liberações). Para nível 1, exija mudança limitada e reversível, critérios verificáveis e ausência de impacto sensível. Se surgir dúvida ou o escopo crescer, reclassifique e peça a decisão necessária. Uma alteração na própria política de autonomia exige nível 3.

Para aprovar o merge pela sessão ou por decisão explícita registrada na PR, vincule a decisão à PR e ao commit revisado. Reavalie após novos commits. Respeite as proteções de branch. Em caso de bloqueio, registre o motivo, a decisão necessária e o próximo passo.

## Rotinas previstas no Codex Cloud

| Rotina | Frequência inicial | Resultado esperado |
| --- | --- | --- |
| [Discovery](../.agents/skills/living-world-discovery/SKILL.md) | Diária | Zero a duas propostas fundamentadas |
| [Delivery](../.agents/skills/living-world-delivery/SKILL.md) | A cada 6 horas (4 ciclos por dia) | Retomar ou iniciar uma tarefa autorizada por vez |
| [Maintenance](../.agents/skills/living-world-maintenance/SKILL.md) | Diária | Diagnosticar problemas comprovados pelas [fontes M1–M8](../.agents/skills/living-world-maintenance/SKILL.md#fontes-em-ordem) sem executar testes ou disparar CI |

Antes da liberação de escrita, confirme que a execução agendada na conversa certa acessa o Cloud, lê a revisão atual de dev e consulta a fila com as credenciais disponíveis. O estado do PC pessoal é irrelevante para esse teste. Verifique se duas execuções concorrentes conseguem reservar uma única vez a mesma tarefa. Reutilize a branch e a PR existentes em novas tentativas. Um pedido direto na conversa pode antecipar o próximo ciclo. Ajuste a frequência conforme consumo, espera e volume de trabalho.

A [pesquisa](../.agents/skills/living-world-research/SKILL.md) atende uma proposta por vez na sessão solicitante. As skills versionadas em `.agents/skills/` podem ser invocadas manualmente. Sua presença no checkout não ativa agendamentos. As skills `aipartner-*` ficam disponíveis para uso manual. O agente implementador verifica o próprio diff e executa os testes com apoio do CI, sem subagente de revisão.

Use os [prompts e critérios de verificação dos pilotos](pilotos-cloud.md) para conferir o ambiente de cada conversa durante o primeiro disparo em leitura.

### Pilotos de leitura agendados

No primeiro piloto, Scheduled criou uma conversa e a mensagem agendada foi concluída. O plugin GitHub leu as três issues do quadro e a documentação na branch de trabalho. A execução informou `No execution environment is selected for this turn.` Sem checkout ou `CODEX_THREAD_ID`, o piloto validou a consulta ao backlog. O turno não executou comandos no checkout.

No segundo piloto, a execução agendada na conversa existente herdou o Cloud. O ambiente estava conectado e em execução. Em `/workspace/living-world`, Git confirmou a árvore de trabalho, a branch `docs/2-fluxo-de-trabalho` e a revisão `1cfb656`. O agente leu as instruções e o fluxo locais e encontrou as mesmas três issues pelo plugin, sem tarefas autorizadas. Para Delivery, prefira uma conversa dedicada já ligada ao ambiente. O piloto de escrita está registrado a seguir.

Após o merge da [PR #5](https://github.com/wilknisoliveira/living-world/pull/5), um piloto agendado em leitura confirmou a revisão `c010c88` de `dev` e o vínculo da sessão da #2. Discovery encerrou sem propostas. Research reconheceu a cobertura da distribuição pela #3 e a dependência do objetivo do MVP. Maintenance conferiu as duas PRs integradas e identificou a falta de proteções, corrigida em seguida pelo PO/CTO. Delivery encerrou sem item autorizado e sem repetir trabalho concluído.

### Piloto de escrita

Na conversa existente, a execução confirmou que o link derivado de `CODEX_THREAD_ID` coincidia com o da #2, publicou a [skill de Delivery](../.agents/skills/living-world-delivery/SKILL.md) no commit `e094e5a` e abriu a [PR #4](https://github.com/wilknisoliveira/living-world/pull/4) para `dev`. O teste usou autorização pela sessão e terminou sem merge. Depois do CI, o PO/CTO aprovou o commit `3fd6d12` na sessão e a PR foi integrada em `dev` no commit `0cdf9d6`. A atualização posterior da mesma branch reutilizou a PR.

Um teste local com dois clones e commits divergentes para a mesma branch aceitou um push e rejeitou o outro. Um terceiro clone recuperou o commit publicado. Isso não evita trabalho duplicado antes do push. O [ensaio entre conversas](pilotos-cloud.md#ensaio-controlado-entre-conversas) demonstrou parada diante de uma reserva ativa. A retomada após falha em ciclos agendados continua pendente.

### Repetição do piloto de leitura

A seleção `inherited` sem detalhes do ambiente é inconclusiva. Se Runs estiver vazio, confira a mensagem agendada e a resposta no histórico da conversa. [Relato semelhante no Codex](https://github.com/openai/codex/issues/69036).

Confira o primeiro disparo de cada rotina em modo de leitura, conforme os [prompts de operação](rotinas-cloud.md). Registre o resultado na #2 e mantenha o endereço da conversa no relatório privado. Para repetir o piloto:

1. Confirme o ambiente Cloud e confira repositório, branch e revisão do checkout. Leia as instruções da revisão em uso. Enquanto a documentação estiver só em `docs/2-fluxo-de-trabalho`, consulte essa referência explicitamente.
2. Busque `repo:wilknisoliveira/living-world is:issue is:open project:wilknisoliveira/1` pelo plugin. Repita com `label:"status:ready"`. Informe os números encontrados, inclusive quando a fila estiver vazia. Preserve o GitHub e o checkout em modo de leitura.
3. Retorne na conversa privada o link da #2 e o link gerado para a própria sessão, se disponível. Confira o histórico de execução, o ambiente observado e se o link abre uma conversa diferente da original. Um agendamento salvo, sozinho, não comprova execução.

### Contexto das execuções recorrentes

Use uma conversa permanente dedicada por rotina, vinculada ao ambiente Cloud do Living World. Agende dentro da conversa existente. Ao substituir uma conversa, pause a rotina antiga, valide o checkout e recupere a tarefa em andamento pelo GitHub antes de reativar a rotina. Preserve a possibilidade de trabalho manual.

Inclua no prompt salvo de cada rotina seu objetivo, o repositório, a fonte de autorização, o caminho das instruções e a condição de parada. Uma conversa existente reaproveita contexto. Trate o histórico como auxiliar, pois a compactação pode resumir instruções antigas.

1. **Início e retomada.** Confirme ambiente, revisão e estado da árvore. Releia `AGENTS.md`, a seção aplicável deste fluxo e a skill da rotina na revisão aprovada. Consulte a fila atual, a issue, a aprovação, a branch e a PR. Valide novamente o escopo após interrupção ou compactação. Sem tarefa elegível, encerre.
2. **Durante.** Limite as consultas ao necessário. Ao concluir uma etapa persistente, registre o progresso autorizado na issue ou PR. Evite carregar logs completos na conversa.
3. **Fim.** Para execuções com escrita autorizada, atualize o registro da tarefa com issue, branch, revisão, PR, verificações, bloqueio e próximo passo. Em leitura, devolva apenas o relatório. Preserve a aprovação original e sinalize mudanças de escopo.

**Compactação nativa aprovada.** Mantenha a compactação automática padrão no Cloud. O comando interativo `/compact` e o método `thread/compact/start` do App Server são controles de interfaces distintas. A opção `model_post_turn_compact_threshold_percent` é reconhecida pela CLI. Seu efeito sobre Schedules no Cloud continua sem validação. Não dependa de uma chamada a Compact no texto da rotina.

Na [implementação pública do Codex](https://github.com/openai/codex/blob/cfbdbdcc4a6308425c91e70d30fca332f1bdd530/codex-rs/core/src/session/turn.rs#L1114-L1144), o percentual é avaliado após a resposta final de um turno elegível, com resumo automático habilitado, sem cancelamento ou entrada pendente. O padrão do código é 0 (desligado para esse gatilho). De 1 a 100, compare a [ocupação do contexto ativo](https://github.com/openai/codex/blob/cfbdbdcc4a6308425c91e70d30fca332f1bdd530/codex-rs/core/src/session/context_window.rs#L164-L176) com o percentual da janela. Outros limites de tokens ou um resumo assíncrono pronto podem antecipar a compactação.

**Escopo da configuração.** As interfaces consultadas de [Schedules](https://learn.chatgpt.com/docs/automations) e [Cloud Environments](https://learn.chatgpt.com/docs/environments/cloud-environments) não expõem seletor de perfil ou percentual por rotina. A sessão gerenciada não expõe leitura ou alteração desse valor. Em processos separados de `codex features list` (CLI 0.172.0-alpha.2), `-c model_post_turn_compact_threshold_percent=70` passou na validação e 101 foi rejeitado. A CLI aceita [perfis por invocação](https://learn.chatgpt.com/docs/config-file/config-advanced), mas o [pedido de criação de tarefa Cloud dessa versão](https://github.com/openai/codex/blob/rust-v0.172.0-alpha.2/codex-rs/cloud-tasks-client/src/http.rs#L342-L382) não envia esse percentual. Um valor na raiz de `.codex/config.toml` pode afetar sessões manuais que carreguem o projeto confiável. Mantenha o padrão até validar um controle isolado no executor Cloud. Verifique o disparo com um evento de compactação e um controle sem ajuste.

**Primeiro resultado isolado.** O PO/CTO confirmou a recuperação da regra de resposta, da tarefa concluída, da próxima tarefa e das duas decisões com seus respectivos estados. O ambiente apareceu em `starting`. Ainda é preciso aguardar a inicialização e verificar o checkout no turno agendado. Os dados fictícios não representam decisões do projeto.

**Teste isolado opcional.** A avaliação de percentuais e de retenção após várias compactações não bloqueia Delivery. Use uma conversa descartável no mesmo tipo de ambiente, sem dados reais nem acesso de escrita ao projeto. No primeiro turno, defina uma regra de resposta, um marcador aleatório para a tarefa A concluída e outro para a B pendente. Guarde os valores esperados fora do chat. Execute `/compact` após a resposta e confira a conclusão. No próximo turno agendado, peça a regra e os marcadores sem repetir os valores, confirme o checkout e verifique se a tarefa A permaneceu encerrada. Compare com um controle sem compactação. Registre omissões, tempo e consumo quando disponíveis. Repetir após vários ciclos antes de automatizar. Um teste manual valida retenção, não o disparo automático.

Referências: [Schedules](https://learn.chatgpt.com/docs/automations#schedule-a-task-inside-a-chat), [comandos do app](https://learn.chatgpt.com/docs/reference/slash-commands), [configuração](https://learn.chatgpt.com/docs/config-file/config-reference), [App Server](https://learn.chatgpt.com/docs/app-server#trigger-thread-compaction).

## Worktree por execução

Considere o environment e o checkout potencialmente compartilhados. IDs de instância diferentes ou uma branch local igual não demonstram isolamento. A regra vale para trabalho manual e agendado, inclusive retomadas. É uma instrução operacional, sem bloqueio pelo sistema de arquivos.

1. Para leitura, use `git --no-optional-locks status -sb`, `git ls-remote`, `git show` ou o plugin na revisão verificada. Não crie worktree para consultas. Nunca troque a branch, faça pull, limpe ou edite o checkout inicial.
2. Para escrita autorizada, confirme a autorização e a origem do trabalho. Crie a worktree. Quando o [protocolo de reserva](pilotos-cloud.md#reserva-por-issue) estiver ativo, reserve antes de editar. Até lá, siga as [condições de escrita manual](operacao.md#liberações). Determine o SHA remoto de `dev` para início ou da branch da entrega para retomada. Se necessário, obtenha o objeto com `git fetch --no-write-fetch-head origin <SHA>`. A administração interna do Git usa metadados compartilhados. Não manipule esses arquivos diretamente.
3. Escolha um caminho irmão único e inexistente e uma branch local exclusiva. Execute `git worktree add -b <branch-local-exclusiva> <caminho-novo> <SHA>`. Entre nessa raiz. Confira `pwd -P`, `git rev-parse --show-toplevel`, HEAD e estado limpo antes de escrever. Se houver conflito de caminho ou branch, não force nem use uma árvore existente.
4. Execute comandos, edições, geração de arquivos, dependências, caches, temporários e testes somente na worktree criada nesta execução. Configure diretórios de saída internos e confira os destinos reais, inclusive links simbólicos. Se a ferramenta escrever fora dela, pare. Não contorne o isolamento editando arquivos pelo plugin ou API. Consultas e registros autorizados em issues e PRs continuam sujeitos ao escopo da rotina.
5. Confira novamente o SHA remoto e a responsabilidade pela tarefa. Publique com push normal de `HEAD:refs/heads/<branch-da-entrega>`, preservando a PR em retomadas. Em divergência, pare sem sobrescrever. Remova apenas sua própria worktree após confirmar publicação e árvore limpa, sem forçar. Preserve pendências e informe o caminho se houver falha.

Worktrees separam arquivos e índices. Duas execuções ainda podem escolher a mesma issue. A reserva e a verificação das PRs continuam necessárias.

## Branches e pull requests

Crie a branch vinculada à issue a partir de `dev`. Use o número da issue e um resumo, por exemplo `feat/42-fome` ou `fix/53-duplicacao`. Também são válidos `docs/`, `refactor/` e `chore/`. Reserve `hotfix/` para correções urgentes de produção e reincorpore a correção à `dev`. A primeira branch documental parte de `main`, única branch disponível na abertura da #2.

Uma entrega pode ocupar vários turnos. Defina na issue o resultado esperado do pacote e mantenha a mesma branch remota para seus commits relacionados. Publique incrementos verificáveis com push normal. Registre SHA, validações e pendências a cada etapa. Mantenha `status:in-progress` durante a construção. Na retomada, confirme a ponta remota e use uma nova worktree. Não inclua tarefas independentes no pacote.

Quando os critérios do pacote estiverem atendidos, revise o diff acumulado contra `dev` e rode os testes locais. Se faltarem etapas, continue na mesma branch. Consulte PRs existentes antes de publicar para revisão. Abra uma única PR ou atualize a existente. O CI de PR começa nessa etapa. A aprovação cobre o SHA final do conjunto.

Abra a PR para `dev` com referência à issue, escopo, evidências de aceite, testes, limitações e nota de versão. Confira o diff e o CI do commit atual. Quando a mudança envolver NPCs, indique quais decisões exigem inferência e como chamadas, custo e latência variam com a população. Registre verificações indisponíveis. A ausência de CI impede o merge autônomo.

Após o merge, marque a entrega como `status:integrated` e registre a PR. Uma issue de implantação com várias entregas permanece aberta até concluir seu checklist.

### Proteções de branch

O PO/CTO configurou os rulesets ativos [dev](https://github.com/wilknisoliveira/living-world/rules/31053848) e [main](https://github.com/wilknisoliveira/living-world/rules/31053921) com alvos exatos `refs/heads/dev` e `refs/heads/main`. Ambos exigem PR, branch atualizada e o check **Validar documentação e skills** do GitHub Actions. Bloqueiam exclusão e force push. A regra de `dev` também restringe a recriação da referência.

O GitHub exige zero aprovações formais. Continue aplicando as [aprovações do PO/CTO](#autonomia-e-aprovação) por escopo e SHA. Para verificar as regras efetivas, consulte `GET /repos/wilknisoliveira/living-world/rules/branches/{branch}`. Verifique o resultado do check obrigatório na PR atual. A consulta administrativa de proteção clássica pode retornar 403 mesmo com acesso de leitura aos rulesets.

### Validação de documentação e skills

O [workflow](../.github/workflows/docs.yml) roda em PRs para `dev` e `main`, inclusive em rascunhos, com leitura do conteúdo. Para reproduzir na raiz da worktree exclusiva com Python 3.12 e a referência da base atualizada, use um ambiente virtual dentro dessa worktree e execute os comandos abaixo. Substitua `origin/dev` pela base efetiva da PR.

```sh
python -m pip install --no-cache-dir -r scripts/requirements-ci.txt
python -B scripts/check_docs.py
TMPDIR="$PWD" python -B scripts/test_reserva.py
git diff --check origin/dev...HEAD
git diff --check
git diff --cached --check
```

O [validador](../scripts/check_docs.py) confere frontmatter YAML, nome, descrição e corpo das skills, leituras obrigatórias em AGENTS.md e links Markdown locais em AGENTS.md, README.md, docs, .github e skills. A verificação de âncoras cobre os títulos Markdown usados pelo projeto. URLs externas e testes da aplicação ficam fora dessa verificação. Antes de integrar, confira o resultado de **Validar documentação e skills** no SHA atual da PR.

## Publicação futura

A [direção do produto](https://github.com/wilknisoliveira/living-world/issues/10), o público e o primeiro experimento precedem a escolha de nicho e tecnologia. As ideias de simulação no repositório são hipóteses exploratórias. A [issue #3](https://github.com/wilknisoliveira/living-world/issues/3) definirá a distribuição, incluindo as alternativas de instalador, web ou outro formato. A implementação do deploy depende dessa decisão e de um MVP publicável.

A proposta é uma janela diária de madrugada pelo GitHub Actions, inicialmente às 03h de Brasília. Se houver mudanças, selecione a revisão exata de `dev`, valide-a e publique o artefato correspondente. Verifique a entrega e mantenha `main` alinhada à versão efetivamente publicada. Se houver falha, preserve ou restaure a última versão funcional e registre o incidente. A estratégia de reversão depende do formato de distribuição.

Após sucesso, crie uma tag por data como `v2026.12.30`, acrescentando `.1` para a segunda publicação do dia. Gere uma GitHub Release com novidades, correções, melhorias, links para PRs e indicação das entregas autônomas. Vincule a versão e marque as issues publicadas com `status:released`. Sem mudanças, encerre sem gerar versão.

## Histórico de decisões

- **Cadência do Delivery.** O PO/CTO definiu seis horas entre inícios agendados para reduzir a disputa de capacidade com sessões manuais. O intervalo deixa margem sobre a janela de cinco horas observada pelo PO/CTO. O consumo de outras sessões e os limites do plano podem afetar a disponibilidade. Confira o uso real antes de ajustar novamente.

- **Contexto das rotinas.** O PO/CTO aprovou uma conversa por rotina com compactação nativa. Evitar ajustes percentuais no repositório preserva as configurações de quem trabalha manualmente.

- **Continuidade do Delivery.** O segundo piloto comprovou o acesso ao checkout na mesma conversa. Recuperar o estado pelo GitHub a cada ciclo reduz a dependência de instruções antigas e permite trocar de conversa.

- **Piloto do quadro e da sessão.** A sincronização nos dois sentidos foi validada com nomes correspondentes. Todo indica planejamento e a autorização continua explícita. A rota direta permite ao proprietário retomar o trabalho sem criar um link de compartilhamento.

- **Integração nativa.** A limitação de acesso aos campos do Project é aceitável. Issues e labels sustentam a fila e as aprovações. O status nativo permite acompanhar o progresso sem depender de um intermediário.

- **Documentação para agentes.** A fonte de cada decisão deve permitir a retomada sem reler a conversa. Siga as [regras de documentação](../AGENTS.md#como-documentar-para-as-próximas-sessões) para distribuir instruções, procedimentos e evidências.

- **Abertura da #2.** O projeto adotou o Codex Cloud para operar sem depender do PC pessoal. A publicação automática ficou adiada até definir o produto e o que será distribuído.
