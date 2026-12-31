# living-world

Projeto greenfield em fase exploratória. O repositório ainda não contém código da aplicação, manifesto de dependências ou comandos de teste.

## Objetivo

- Explorar um jogo sandbox em que NPCs autônomos usam modelos de linguagem (LLMs) para tomar decisões.
- O desafio central é ampliar a população sem exigir múltiplas chamadas por NPC a cada atualização do mundo.
- Ao avaliar uma solução, explicitar quais decisões exigem inferência e como o volume de chamadas, o custo e a latência variam com a população.

## Required reading

**MANDATORY: read these files before working in this project.**

- [README.md](README.md) identifica o projeto.
- [LICENSE](LICENSE) estabelece os termos de uso e distribuição.
- [Fluxo de trabalho](docs/fluxo-de-trabalho.md) define autorizações, registro de decisões e entregas. A cada turno com uma nova decisão sobre o fluxo, atualize o documento e o checklist da issue de implantação enquanto estiver aberta. Preserve edições de outros participantes.

## Estrutura

- `.agents/skills/` contém as seis skills `aipartner-*` e seus modelos.

## Acesso ao GitHub no Codex

- Prefira o plugin do GitHub como ferramenta principal de acesso ao GitHub.
- Se uma operação não puder ser feita pelo plugin, tente usar a GitHub CLI (`gh`).
- Para verificar o acesso, consulte o perfil autenticado pelo plugin e leia o `README.md` de `wilknisoliveira/living-world`.
- Registre tarefas como issues desse repositório e acompanhe-as no Project **Living World** da conta `wilknisoliveira`. Confirme o vínculo com o quadro antes de informá-lo como concluído.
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
