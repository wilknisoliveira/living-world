---
name: living-world-maintenance
description: Investigar evidências de falhas funcionais, técnicas e operacionais do Living World diariamente ou sob demanda. Identificar bloqueios de CI, revisões pendentes, divergências do quadro e tarefas interrompidas.
---

# Manutenção do fluxo

Para leitura, use o checkout compartilhado sem criar worktree. Antes de qualquer escrita de arquivos, crie uma [worktree exclusiva desta execução](../../../docs/fluxo-de-trabalho.md#worktree-por-execução). Nunca escreva fora dela. Se não puder confirmar o isolamento, pare.

Mantenha o relatório privado. Itens exclusivamente manuais não são oportunidades de retomada pela automação. Consulte [responsabilidade](../../../docs/fluxo-de-trabalho.md#responsabilidade-e-início-manual) e [liberações](../../../docs/operacao.md#liberações).

Leia [AGENTS.md](../../../AGENTS.md), as leituras obrigatórias e as [regras de retomada](../../../docs/fluxo-de-trabalho.md#contexto-das-execuções-recorrentes). Confirme ambiente e revisão. Consulte o plugin GitHub primeiro e use `gh` para operações indisponíveis.

## Fontes em ordem

Não execute testes, não dispare ou repita pipelines e não faça varredura do repositório. Registre fontes indisponíveis e alcance real. Falta de acesso não comprova ausência de problemas.

| Ordem | Consulta | Limite |
| --- | --- | --- |
| M1 | GitHub Actions → execuções do repositório nas 24 horas anteriores ao início do ciclo | Liste primeiro horário, conclusão, tentativa e SHA. Para falhas, confira se uma tentativa posterior passou. Leia só o trecho relevante do passo que falhou. |
| M2 | Pull Requests abertas → checks, revisões e conflitos da ponta atual | Confira base, rascunho, issue, duplicidade e aprovação do SHA. Diferencie CI ausente, em curso e falho. Use a lista de PRs separada das issues. |
| M3 | GitHub Issues abertas e Project nº 1 | Pagine `repo:wilknisoliveira/living-world is:issue is:open`. Compare com `project:wilknisoliveira/1` e seu inverso. Cruze [status](../../../docs/fluxo-de-trabalho.md#kanban-nativo), sessão, branch e PR. Confira entregas parciais. |
| M4 | Git → ponta e mensagem de `refs/heads/lw-reservas/*` | Cruze o SHA com a issue e o último push. Siga a [reconciliação](../../../docs/pilotos-cloud.md#interrupções-e-recuperação) apenas para diagnóstico. Não tome nem libere reservas. |
| M5 | Schedules do Living World → último disparo e conversa vinculada | Compare horário previsto e conclusão. Leia apenas os turnos relevantes a falhas ou lacunas. Não publique conteúdo privado. |
| M6 | GitHub → Security → Dependabot alerts | Semanalmente, consulte alertas abertos acessíveis. Use a data do último relatório privado para evitar repetição. Mantenha detalhes sensíveis privados. |
| M7 | Monitoramento da aplicação, quando configurado | Consulte eventos de erro e exceções com versão e frequência. |
| M8 | Observabilidade, quando configurada | Compare desempenho, consumo e custo com referências equivalentes registradas. |

M1–M5 são diários. Enquanto não houver integração documentada para M7 ou M8, pule a fonte. Para aprofundar um sinal, leia somente o diff ou caminho relacionado na revisão afetada. Use Research se necessário. Limite-se a defeitos, regressões e inconsistências. Melhorias de produto pertencem à Discovery.

## Destino

- Informe na conversa privada a cobertura, evidência, impacto e próximo passo. Sem achados, uma linha basta. Falha transitória, resolvida ou inconclusiva fica nesse relatório.
- Para problema comprovado que exija correção, compare issues abertas, encerradas, checklists e PRs por problema e resultado. Em dúvida ou cobertura parcial, mantenha privado.
- Com C7 pendente ou prompt de leitura, apenas indique o destino sugerido. Publicação futura exige liberação explícita na #2 e prompt compatível. Se já houver issue, acrescente apenas evidência inédita autorizada. Se não houver, abra uma única [tarefa](../../../.github/ISSUE_TEMPLATE/tarefa.md) em backlog com origem Codex, esperado, observado, impacto, referência pública segura, reprodução disponível e critério de aceite. Repita a busca antes de publicar.
- Nunca publique segredos, logs brutos ou dados privados. Não altere o quadro, não assuma tarefas, implemente, abra PR ou faça merge.
