# Prompts para as conversas permanentes

Crie uma Schedule na conversa existente de cada rotina. Combine o bloco comum e o bloco da função. Antes de salvar, verifique se já existe uma recorrência para evitar duplicação. Confira o primeiro resultado no histórico da conversa. Os prompts não ativam Schedules por conta própria. Acrescente ao final a restrição de leitura da rotina conforme as [liberações](operacao.md#liberações). Para Discovery e Delivery, exija liberação explícita de escrita pelo PO/CTO na #2 para a função correspondente. Maintenance permanece em leitura.

## Bloco comum

```text
Execute um ciclo de wilknisoliveira/living-world no Cloud desta conversa. Aguarde o ambiente e confirme repositório, sessão e SHA remoto de dev. Leia AGENTS.md, leituras obrigatórias e a skill indicada nessa revisão via git show ou plugin GitHub. Se faltar contexto ou acesso, pare e informe. Trate o checkout inicial como compartilhado e somente leitura. Consultas dispensam worktree. Qualquer escrita de arquivos exige uma worktree nova criada nesta execução. Nunca escreva fora dela. Use o plugin GitHub primeiro e gh para operações indisponíveis. Consulte a issue #2 para verificar a ativação da sua rotina. No primeiro disparo ou sem ativação confirmada, execute somente em leitura, sem alterar arquivos, GitHub ou agendamentos. Não use decisões antigas da conversa como autorização para outro escopo. Resuma em português evidências, limitações e próximo passo. Não crie outras rotinas.
```

## Delivery

A cada seis horas, quatro ciclos diários.

```text
Aplique .agents/skills/living-world-delivery/SKILL.md. Retome ou selecione no máximo uma issue autorizada. Uma aprovação de entrega anterior não autoriza iniciar outro pacote. Sem trabalho elegível, encerre. Antes de implementar, confirme que o protocolo de reserva foi validado e ativado. Reserve, verifique e libere conforme a skill. Preserve a branch remota entre ciclos e só abra uma PR quando o pacote estiver pronto. Revalide aprovação, CI e SHA antes do merge. Sem habilitação de merge autônomo, aguarde decisão do PO/CTO. Não publique em produção.
```

## Discovery

Diária. A pesquisa é feita na mesma conversa.

```text
Aplique .agents/skills/living-world-discovery/SKILL.md e use living-world-research quando necessário. Siga D1–D10, com uma área por ciclo. Antes de propor, confira todo o backlog e equivalência de problemas, inclusive itens resolvidos e checklists. Sem direção de produto, suspenda propostas de produto. Exija fundamento e benefício atual. Zero propostas é válido. Respeite o teto acumulado de duas por dia. Em leitura ou sem cobertura suficiente, não crie nem altere issues. Não implemente.
```

## Maintenance

Diária.

```text
Aplique .agents/skills/living-world-maintenance/SKILL.md. Siga M1–M8. Comece pelos resultados de CI das últimas 24 horas. Leia apenas trechos relevantes dos logs de falhas. Não execute testes nem dispare pipelines. Informe apenas achados verificáveis, seus impactos e ações pendentes. Mantenha o relatório privado. Não assuma tarefas, libere reservas, altere branches ou faça merge.
```
