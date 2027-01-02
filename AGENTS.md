# living-world

Projeto greenfield em fase exploratória. O repositório ainda não contém código da aplicação, manifesto de dependências ou testes de aplicação.

## Início de sessão

Antes da primeira resposta de conteúdo sobre o Living World, inclusive em discussão de produto sem código, siga estes passos. Repita ao retomar após interrupção ou compactação.

1. Confirme o repositório, a branch e o HEAD do checkout inicial sem alterá-lo. Obtenha o SHA atual de `refs/heads/dev` com `git ls-remote origin refs/heads/dev` ou pelo plugin GitHub. A branch local e `origin/dev` podem estar defasadas.
2. Leia uma vez o `AGENTS.md` e as leituras obrigatórias no SHA remoto confirmado, pelo plugin com `ref=<SHA>` ou `git show <SHA>:<caminho>`. Consulte a skill aplicável nessa revisão. Se não puder confirmar a revisão, informe a limitação e não assuma tarefas nem escreva. Não sincronize o checkout compartilhado para obter contexto.
3. Para pedidos manuais, procure no GitHub a issue correspondente pelo objetivo, mesmo sem número no pedido. Verifique escopo, restrições e responsável antes de agir. Siga a [entrada e continuidade](docs/fluxo-de-trabalho.md#entrada-e-continuidade) da revisão confirmada. Informe brevemente a issue encontrada e o SHA de dev consultado.

## Objetivo

- Explorar um jogo sandbox em que NPCs autônomos usam modelos de linguagem (LLMs) para tomar decisões.
- O desafio central é ampliar a população sem exigir múltiplas chamadas por NPC a cada atualização do mundo.
- Ao avaliar uma solução, explicitar quais decisões exigem inferência e como o volume de chamadas, o custo e a latência variam com a população.

## Required reading

**MANDATORY: read these files before working in this project.**

- [README.md](README.md) identifica o projeto.
- [LICENSE](LICENSE) estabelece os termos de uso e distribuição.
- [Fluxo de trabalho](docs/fluxo-de-trabalho.md) define autorizações, registro de decisões e entregas.

## Isolamento de escrita

Trate o checkout inicial como compartilhado e somente leitura. Antes de criar, editar ou excluir qualquer arquivo, crie uma nova worktree Git exclusiva desta execução e confirme sua raiz. Toda escrita de arquivos fica dentro dela, inclusive em uso manual, scripts e testes. Nunca reutilize a worktree de outra execução. Sem isolamento verificável, pare. Siga o [procedimento de worktrees](docs/fluxo-de-trabalho.md#worktree-por-execução).

## Responsabilidade

Confira as [restrições de início manual](docs/fluxo-de-trabalho.md#responsabilidade-e-início-manual) e as [liberações por rotina](docs/operacao.md#liberações). A #10 exige iniciativa direta do PO/CTO. Consultar uma issue não transfere responsabilidade.

## Reserva antes de implementar

Em implementações manuais e agendadas, siga a [skill de Delivery](.agents/skills/living-world-delivery/SKILL.md) e a [reserva por issue](docs/pilotos-cloud.md#reserva-por-issue). Consulte a ativação na #2. Com C2 ativo, reserve antes de implementar, inclusive em sessão manual. Em caso de disputa, pare.

## Entregas em vários turnos

Agrupe commits relacionados na mesma [branch de trabalho](docs/fluxo-de-trabalho.md#branches-e-pull-requests). Registre a referência remota e o próximo passo na issue. Ao retomar, crie outra worktree a partir do SHA publicado. Abra uma única PR quando o pacote estiver pronto para revisão. Encerrar um turno não exige abrir PR.

## Como documentar para as próximas sessões

- Mantenha `AGENTS.md` curto, com regras gerais e links para a fonte de cada decisão. Use o README para apresentar o projeto.
- Escreva `docs/` para agentes que retomam o trabalho sem acesso à conversa. Use títulos pesquisáveis, termos exatos do código e regras curtas. Registre a decisão, quando se aplica, suas restrições e como verificar o resultado. Distinga hipóteses, decisões e comportamento validado.
- A cada turno com uma decisão duradoura, atualize a seção pertinente no mesmo trabalho. Substitua instruções obsoletas e preserve edições alheias. Inclua justificativas, exemplos ou diagramas apenas quando resolverem uma ambiguidade operacional.
- Coloque procedimentos reutilizáveis em `.agents/skills/<nome>/SKILL.md`. Referencie a regra em `docs/` em vez de duplicá-la.
- Registre andamento, bloqueios e evidências na issue. Para mudanças no fluxo, atualize também o checklist de implantação enquanto estiver aberto.

## Estrutura

- `.agents/skills/` contém as seis skills manuais `aipartner-*` e as [rotinas do Living World](docs/fluxo-de-trabalho.md#rotinas-previstas-no-codex-cloud).
- Para validar documentação e skills, siga o [procedimento de CI](docs/fluxo-de-trabalho.md#validação-de-documentação-e-skills).

## Acesso ao GitHub no Codex

- Prefira o plugin do GitHub como ferramenta principal de acesso ao GitHub.
- Se uma operação não puder ser feita pelo plugin, tente usar a GitHub CLI (`gh`).
- Para verificar o acesso, consulte o perfil autenticado pelo plugin e leia o `README.md` de `wilknisoliveira/living-world`.
- Registre tarefas e autorizações nas issues. Use as labels do [fluxo de trabalho](docs/fluxo-de-trabalho.md#fila-e-autorizações) e confira o vínculo visual com `repo:wilknisoliveira/living-world is:issue project:wilknisoliveira/1`. O status nativo pode mudar automaticamente e, sozinho, não constitui aprovação.
- Se a operação continuar indisponível, informe a limitação e indique o que ficou pendente.

## Hipóteses para o protótipo (a validar)

- Simular uma vila sem interface gráfica, com 20 NPCs, cinco profissões, necessidades, recursos, relações e ciclo de dia e noite.
- Executar rotinas localmente e reservar a LLM para decisões de planejamento, conversas e situações inéditas.
- Processar pedidos de forma assíncrona, com limites de tokens e concorrência, e manter a simulação funcionando sem a LLM.
- Validar ações propostas antes de alterar o mundo e limitar o contexto de cada NPC ao que presenciou ou aprendeu.
- Testar populações de 20, 100, 500 e 1.000 NPCs e observar como a vila reage à escassez de um recurso.

## Open questions

- Qual será o papel do jogador na primeira experiência jogável?
- A primeira entrega será uma simulação sem interface em C#/.NET ou já usará um motor de jogo?
- O mundo será local ou online persistente, e quais limites de custo e latência definirão o sucesso do protótipo?
