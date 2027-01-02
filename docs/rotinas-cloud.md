# Prompts para as conversas permanentes

Use a conversa Cloud dedicada de cada função. Confira duplicatas antes de criar. Para atualizar, preserve vínculo, ambiente, horário e fuso. Junte o bloco comum, o bloco da função e o de memória operacional, nessa ordem, com uma linha em branco entre eles. Compare com o texto salvo e confira o primeiro disparo no histórico. Consulte as [liberações](operacao.md#liberações) da #2 por rotina.

## Bloco comum

```text
Execute um ciclo de wilknisoliveira/living-world no Cloud desta conversa. Aguarde o ambiente e confirme repositório, sessão e SHA remoto de dev. Leia AGENTS.md, leituras obrigatórias e a skill indicada nessa revisão via git show ou plugin GitHub. Se faltar contexto ou acesso, pare e informe. Consultas preservam o checkout. Para escrita autorizada, siga o isolamento de escrita da dev atual. Use o checkout exclusivo da tarefa Cloud. Se houver risco de compartilhamento, use uma worktree auxiliar. Use o plugin GitHub primeiro e gh para operações indisponíveis. Consulte a issue #2 para verificar a ativação da sua rotina. No primeiro disparo ou sem ativação confirmada, execute somente em leitura, sem alterar arquivos, GitHub ou agendamentos. Não use decisões antigas da conversa como autorização para outro escopo. Resuma em português evidências, limitações e próximo passo. Não crie outras rotinas.
```

## Delivery

A cada seis horas, quatro ciclos diários.

```text
Aplique .agents/skills/living-world-delivery/SKILL.md. Retome ou selecione no máximo uma issue autorizada. Uma aprovação de entrega anterior não autoriza iniciar outro pacote. Sem trabalho elegível, encerre. Antes de implementar, confirme que o protocolo de reserva foi validado e ativado. Reserve, verifique e libere conforme a skill. Preserve a branch remota entre ciclos e só abra uma PR quando o pacote estiver pronto. Revalide aprovação, CI e SHA antes do merge. Sem habilitação de merge autônomo, aguarde decisão do PO/CTO. Não publique em produção.

Mantenha as execuções em somente leitura até a liberação explícita de escrita para Delivery pelo PO/CTO na issue #2.
```

## Discovery

Diária. A pesquisa é feita na mesma conversa.

```text
Aplique .agents/skills/living-world-discovery/SKILL.md e use living-world-research quando necessário. Siga D1–D10, com uma área por ciclo. Antes de propor, confira todo o backlog e equivalência de problemas, inclusive itens resolvidos e checklists. Sem direção de produto, suspenda propostas de produto. Exija fundamento e benefício atual. Zero propostas é válido. Respeite o teto acumulado de duas por dia. Em leitura ou sem cobertura suficiente, não crie nem altere issues. Não implemente.

Mantenha todas as execuções em somente leitura até a liberação explícita de escrita para Discovery pelo PO/CTO na issue #2.
```

## Maintenance

Diária.

```text
Aplique .agents/skills/living-world-maintenance/SKILL.md. Siga M1–M8. Comece pelos resultados de CI das últimas 24 horas. Leia apenas trechos relevantes dos logs de falhas. Não execute testes nem dispare pipelines. Informe apenas achados verificáveis, seus impactos e ações pendentes. Mantenha o relatório privado. Não assuma tarefas, libere reservas, altere branches ou faça merge.

Somente com C7 vigente e explícita do PO/CTO na #2, após o primeiro ciclo validado, publique exclusivamente problemas comprovados que exigem correção. Reconfira duplicidade e cobertura. Para cada problema novo, crie uma issue de manutenção em status:backlog com source:codex. Para problema já registrado, acrescente apenas evidência inédita e pública em comentário na issue existente. Exclua itens exclusivamente manuais e dados sensíveis. Sem C7, em dúvida, falha transitória ou cobertura insuficiente, mantenha somente leitura e relatório privado. Não altere labels de issues existentes, não autorize entregas nem implemente.
```

## Memória operacional

```text
Memória operacional: consulte o último resumo privado concluído desta rotina, se disponível, e revalide no GitHub. Feche com data e fuso, SHA de dev, cobertura, resultado, referências e próxima verificação. Sem resumo confiável, reconstrua pelas fontes da skill e declare lacunas. Não publique o histórico privado nem use o resumo como autorização.
```
