# T026: transições medidas das 14 máquinas que entraram no escopo (#187)

Ferramenta: `tools/recon_t026_conditional_paths.py --set scope_required`
(`--check --set scope_required` falha se as saídas mudarem). Testes:
`tools/test_recon_t026_conditional_paths.py`.

Saídas: `movenext_paths_187.json` e `movenext_paths_187.md` na pasta de cada
máquina (nenhum arquivo dos lotes anteriores foi alterado) e o resumo em
`reports/recon/t026_scope_required_paths_187.json`.

## Quais são

As 12 `required_candidate` da revisão de escopo (PR #288) e as 2 que as
decisões de 2026-12-22 puseram no escopo (PR #291): `020000cd` e `02000536`.
As 14 são enumeradores (corrotinas).

## O que mudou na medição

É a mesma caminhada das 28 (PR #289), com três acréscimos, ligados só neste
conjunto (as saídas das 28 e das 5 async não mudam; os `--check` continuam
limpos):

- **Arestas de exceção:** a tabela de exceções do binário (PR #290) é lida para
  cada `MoveNext`. Aqui a aresta é tomada uma vez por landing pad em cada
  estado de partida. Só `0200002c` tem trechos protegidos: 15 trechos e 14
  landing pads, todos alcançados.
- **Junção de caminhos:** num alvo de desvio, um caminho na mesma configuração
  de outro já percorrido dali (estado, últimas escritas, registradores, pilha,
  flags e landing pads tomados) só repetiria a continuação dele; ele para ali e
  é contado em `merged_paths`. As classes de desfecho não mudam; só a contagem
  de caminhos e as chamadas feitas antes da junção passam a contar o primeiro
  caminho. Isso tirou o corte por limite de caminhos de `0200002c` e
  `0200056f`.
- **`cset`:** o retorno calculado por `cmp` + `cset` agora é resolvido quando a
  comparação é sobre constantes (era assim que `020000cd` devolvia o valor).

## Resultado

| Máquina | Tipo | Estados alcançados | Desfechos do `MoveNext` (linhas da tabela) |
|---|---|---|---|
| `02000028` | LevelCADogBallHandler.<ThrowDogBall>d__11 | -2, -1, 0 | finish 4, throw 1 |
| `0200002c` | LevelCAFrisbeeItemHandler.<ThrowFrisbee>d__12 | -2, -1, 0, 1 | cut 3, finish 6, propagate 2, throw 2, yield 1 |
| `020000cd` | LevelLockPositionItemHandler.<FollowCoroutine>d__10 | -2, -1, 0, 1 | finish 3, throw 2, yield 2 |
| `0200051d` | StarsAnimationUtils.<SpawnStarsAndMoveToRandomPositions>d__5 | -2, -1, 0, 1, 2 | finish 4, throw 2, yield 4 |
| `02000536` | StarsPassViewManager.<FinalizeInitCoroutine>d__38 | -2, -1, 0, 1 | finish 4, throw 1, yield 1 |
| `02000537` | StarsPassViewManager.<Start>d__36 | -2, -1, 0, 1 | finish 4, throw 1, yield 1 |
| `02000539` | StarsPassStoreReady.<WaitUntilStoreReady>d__0 | -2, -1, 0, 1, 2 | finish 6, throw 3, yield 5 |
| `0200053d` | StarsPassDataManager.<Start>d__3 | -2, -1, 0, 1 | finish 4, throw 1, yield 1 |
| `0200053f` | StarsPassManager.<Start>d__3 | -2, -1, 0, 1 | finish 4, throw 1, yield 1 |
| `0200056f` | BWYWMenuManager.<Init>d__67 | -2, -1, 0, 1, 2, 3 | finish 7, throw 4, yield 8 |
| `02000574` | BWYWSkillLevelProgressBarManager.<LevelUpCoroutine>d__31 | -2 a 6 | finish 4, throw 7, yield 7 |
| `02000579` | PWCSkillManager.<Init>d__20 | -2, -1, 0, 1, 2 | finish 6, throw 3, yield 5 |
| `02000581` | BWYWProgressStickerManager.<Start>d__10 | -2, -1, 0, 1 | finish 5, throw 2, yield 2 |
| `02000585` | BWYWSkillLevel.<AnimateCoroutine>d__8 | -2, -1, 0, 1 | finish 5, throw 2, yield 1 |

- Censo de fluxo: janela e bytes iguais nas 14, e a caminhada executa todas as
  instruções que o censo alcança. DiffableCs: campos iguais ao dicionário T023
  nas 14. Lote 03: mesmo endereço e mesma janela do `MoveNext` nas 11 que têm
  pasta.
- Nenhum estado fica cortado pelo limite de caminhos. Os cortes que restam são
  de laço (`0200002c`, U5).
- Dois casos que a tabela deixa claros: `02000028` (ThrowDogBall) nunca entrega
  valor, o estado 0 roda até o fim; `020000cd` (FollowCoroutine) entrega `null`
  a cada passo e volta ao estado 1 sem fim próprio, chamando `ChangePosition`,
  até ser parada de fora.

## Desconhecidos

Os mesmos das 28 (U2 condições sobre dados, U3 efeitos dos chamados, U4 quem
cria a máquina, U5 corte de laço, U8 chamada indireta). O U1 aqui diz que a
aresta de exceção foi lida da tabela, mas que não está provado que cada chamada
protegida de fato lança.

## Limites

Evidência para revisão independente (`evidence_for_review`). Não certifica
ciclo de vida, não aceita o pai T026 e não muda a fila: as 14 seguem `pending`.
`game_executed=false`.
