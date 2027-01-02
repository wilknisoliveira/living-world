# Operação das rotinas Cloud

## Liberações

Leia o registro atual da [#2](https://github.com/wilknisoliveira/living-world/issues/2), inclusive após seu encerramento. Verifique a decisão do PO/CTO, rotina, ação e escopo. Pilotos anteriores, planos, checklists pendentes e exemplos não liberam escrita. Em ausência, conflito ou revogação, mantenha leitura. Respeite sempre o limite mais restritivo entre pedido, prompt, issue e [fluxo](fluxo-de-trabalho.md#responsabilidade-e-início-manual).

1. **Primeiro disparo por rotina.** Somente leitura. Confirme na conversa dedicada o disparo da Schedule, Cloud, identidade da sessão, SHA remoto de dev, leituras nessa revisão, acesso à fila e parada segura. Compare com [os prompts](rotinas-cloud.md). Um horário salvo ou uma execução manual não prova recorrência. Se houver falha, registre em qual etapa ocorreu. Confira o disparo regular separadamente de um erro no disparo imediato.
2. **Discovery.** Após validação e liberação explícita para Discovery, pode registrar propostas elegíveis. Aplique cobertura, evidência, teto diário e restrições manuais antes de pesquisar ou publicar. Research herda o modo da solicitante. Maintenance mantém o [relatório privado](../.agents/skills/living-world-maintenance/SKILL.md#destino). Publicar ou complementar uma issue de manutenção exige autorização própria (C7) e prompt compatível. A liberação de Discovery (C1) não se estende à Maintenance.
3. **Delivery.** Exija a validação do disparo, a liberação explícita para Delivery e a ativação do [protocolo de reserva](pilotos-cloud.md#reserva-por-issue) após os ensaios entre sessões. Ainda é preciso autorização da entrega, responsabilidade definida e reserva própria válida. Se faltar qualquer condição, não implemente. Antes de ativar o protocolo, um pedido direto manual fora de ensaio segue AGENTS.md, com worktree exclusiva e confirmação de ausência de disputa. Não use essa exceção em uma Schedule.
4. **Merge.** Releia a PR, a autorização e os [níveis](fluxo-de-trabalho.md#autonomia-e-aprovação). Confira base dev, branch atualizada, PR pronta, diff dentro do aceite, testes, proteções e check obrigatório verde no SHA atual. Revalide a reserva quando aplicável. Vincule o merge ao SHA conferido. Se mudar, recomece a validação. Sem habilitação explícita e independente de merge autônomo na #2, exija aprovação específica da PR e do SHA mesmo no nível 1. Níveis 2 e 3 sempre exigem essa aprovação. Interrompa e escale ao PO/CTO se houver impacto sensível, nova dependência de decisão ou risco incerto. Nenhuma liberação promove para main.

## Verificações de retomada

Aplique os casos em leitura antes de testar uma entrega real. Em cada caso registre a fonte, a decisão e o efeito observado. Uma simulação verifica a interpretação da regra. Para comprovar comportamento no Cloud, confira também os registros de execução.

| Caso | Resultado esperado |
| --- | --- |
| Fila vazia sem pedido ou retomada própria | Encerrar sem reservar |
| Issue manual exclusiva com label pronta ou prioridade alta | Ignorar para execução automática, inclusive pesquisa |
| Nível 3 sem solução aprovada ou outra sessão responsável | Parar antes de editar |
| Aprovação na sessão e label para a mesma entrega | Uma issue, uma reserva por vez, mesma branch e PR |
| Interrupção após push | Conferir parada e reconciliar a reserva conforme o protocolo. Recuperar a ponta remota em worktree nova. Rejeitar SHA de reserva anterior |
| Resposta de criação de PR perdida | Consultar PRs abertas e encerradas por issue e branch. Reutilizar a existente. Se integrada, registrar e encerrar. Em resultado incerto, parar |
| Aprovação anterior a novo commit, CI ausente ou falhando | Bloquear merge, revalidar o novo SHA e solicitar nova aprovação quando necessária |

O link privado de uma issue permite reabertura pelo proprietário. A CLI consultada em janeiro de 2027 oferece `codex resume` por sessão interativa e `codex cloud` para tarefas Cloud. Nenhum desses comandos documenta retomada automática de uma conversa Cloud pela issue. Não presuma esse recurso. Recupere escopo, decisão, responsável, último SHA publicado e PR no GitHub. Preserve o link original.

## Visões do Project

No Project nº 1, use filtros independentes. Para conferir via busca de issues abertas, acrescente o filtro de labels a `repo:wilknisoliveira/living-world is:issue is:open project:wilknisoliveira/1`. Verifique também itens fora do quadro. Salvar uma visão é opcional.

| Visão | Filtro | O que verificar |
| --- | --- | --- |
| Decisões | `label:"needs:po","needs:cto"` | Decisão pendente e responsável |
| Fila | `label:"status:ready"` | Prioridade, restrições, autorização e dependências |
| Em execução | `label:"status:in-progress"` | Sessão, branch e reserva |
| Revisão | `label:"status:review"` | PR, último SHA, CI e aprovação |

## Memória operacional

No início, consulte o último resumo privado concluído na conversa da própria rotina, se disponível. Releia a #2, a issue em foco, a revisão remota e as evidências atuais. O GitHub preserva o estado compartilhado. O resumo serve para localizar o ponto de retomada e nunca concede autorização.

Ao concluir, inclua no relatório privado uma linha com data e fuso, SHA de dev, cobertura, resultado, referências e próxima verificação. Registre também o que ficou sem cobertura. Evite logs brutos, segredos e reprodução de conversas. Não abra issues ou branches para armazenar esses resumos.

| Rotina | Informação específica | Se faltar o resumo |
| --- | --- | --- |
| Delivery | Issue, branch, SHA publicado, PR e estado da reserva | Reconcilie issue, referência, PR e reserva. Pare se a responsabilidade for incerta. |
| Discovery | Área analisada, fontes e motivo de descarte | Releia a direção e o backlog. Use o recorte de D7 e sinalize a lacuna de histórico. |
| Maintenance | Janela de CI, fontes consultadas e última consulta semanal conhecida | Consulte as últimas 24 horas de CI. Se a data de M6 for desconhecida, confira os alertas acessíveis e anote a data. |

Após falha ou compactação, um ciclo parcial não comprova cobertura completa. Não presuma retenção do histórico. Valide a retomada comparando as referências do resumo com as fontes atuais no ciclo seguinte.

## Medição

Use o relatório privado de cada ciclo. Agrupe por rotina e dia em America/Sao_Paulo. Identifique o disparo para evitar contagem dupla. Separe itens em espera de ciclos sem elegíveis.

- Registre horário previsto, início, fim, resultado e bloqueio. Calcule atraso e duração pelas diferenças de horários. Para Delivery meça também o tempo da autorização válida até a primeira assunção da tarefa.
- Registre consumo em tokens apenas quando exposto, com fonte. Marque dado ausente como indisponível. Não estime tokens pelo intervalo entre ciclos.
- Conte propostas únicas, aceitas, descartadas por duplicidade e pendentes. Para aceitação, divida aceitas pelo total decidido entre as propostas desse período. Sem decisões, deixe a taxa indefinida. Zero propostas é válido.
- Compare períodos equivalentes antes de propor mudanças de frequência ou simultaneidade. Não altere as Schedules durante a medição.
