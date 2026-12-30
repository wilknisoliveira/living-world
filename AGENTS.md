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

## Estrutura

- `.agents/skills/` contém as seis skills `aipartner-*` e seus modelos.

## Acesso ao GitHub no Codex

- O plugin do GitHub está conectado no Codex. Use as ferramentas do plugin quando estiverem disponíveis na sessão e oferecerem a operação necessária.
- A GitHub CLI (`gh`) funciona no ambiente Cloud com a autenticação existente da conta `wilknisoliveira`. Use-a quando as ferramentas do plugin estiverem ausentes ou não oferecerem a operação.
- Confirme a autenticação e o acesso de leitura com `gh api user --jq .login`, `gh issue list --repo wilknisoliveira/living-world --limit 1` e `gh project list --owner wilknisoliveira`. Uma lista vazia indica que a consulta funcionou e não encontrou itens.
- Registre tarefas como issues de `wilknisoliveira/living-world` e acompanhe-as no Project **Living World**, da conta `wilknisoliveira`. Consulte o número do Project com `gh project list --owner wilknisoliveira`.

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
