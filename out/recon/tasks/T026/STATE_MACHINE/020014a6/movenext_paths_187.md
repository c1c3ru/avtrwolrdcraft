# T026/STATE_MACHINE/020014a6: transições medidas (#187)

- Máquina `<Slide>d__69` de `PWC.Level.LevelSkateboardItemHandlerBase` (enumerator_metadata_interface, enumerador, classe).
- Campos: `<>1__state` 0x10, `<>2__current` 0x18, `<>4__this` 0x20, `<angle>5__2` 0x28, `<isStartSlide>5__3` 0x2c.
- Estados de partida do MoveNext: -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Retorno | `<>2__current` | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---|---|---:|
| -2 | finish | ret | inalterado | 0 | — | — | 1 |
| -1 | finish | ret | inalterado | 0 | — | — | 1 |
| 0 | finish | ret | -1 | 0 | — | LevelSkateboardItemHandlerBase.ShowCAMenu, LevelItem.SetSortingOrder, Component.get_transform, Transform.SetParent (+12) | 2 |
| 0 | yield | ret | 2 | 1 | call:0x1b88970 | LevelSkateboardItemHandlerBase.ShowCAMenu, LevelItem.SetSortingOrder, Component.get_transform, Transform.SetParent (+11) | 1 |
| 0 | throw | noreturn_call | -1 | None | — | LevelSkateboardItemHandlerBase.ShowCAMenu, LevelItem.SetSortingOrder, Component.get_transform, Transform.SetParent (+14) | 25 |
| 0 | yield | ret | 3 | 1 | call:0x1b88970 | LevelSkateboardItemHandlerBase.ShowCAMenu, LevelItem.SetSortingOrder, Component.get_transform, Transform.SetParent (+11) | 1 |
| 0 | yield | ret | 4 | 1 | call:UnityEngine.MonoBehaviour.StartCoroutine | LevelSkateboardItemHandlerBase.ShowCAMenu, LevelItem.SetSortingOrder, Component.get_transform, Transform.SetParent (+13) | 1 |
| 0 | yield | ret | 6 | 1 | call:UnityEngine.MonoBehaviour.StartCoroutine | LevelSkateboardItemHandlerBase.ShowCAMenu, LevelItem.SetSortingOrder, Component.get_transform, Transform.SetParent (+11) | 1 |
| 0 | yield | ret | 5 | 1 | call:UnityEngine.MonoBehaviour.StartCoroutine | LevelSkateboardItemHandlerBase.ShowCAMenu, LevelItem.SetSortingOrder, Component.get_transform, Transform.SetParent (+13) | 1 |
| 0 | yield | ret | 1 | 1 | null | LevelSkateboardItemHandlerBase.ShowCAMenu, LevelItem.SetSortingOrder, Component.get_transform, Transform.SetParent (+10) | 1 |
| 1 | yield | ret | 1 | 1 | null | LevelItem.GetPDSceneObjectGuid, Component.get_transform, Transform.get_position, LevelRamp.GetNextPointWhileFalling (+5) | 1 |
| 1 | throw | noreturn_call | -1 | None | — | LevelItem.GetPDSceneObjectGuid, Component.get_transform, Transform.get_position, LevelRamp.GetNextPointWhileFalling (+10) | 22 |
| 1 | finish | ret | -1 | 0 | — | LevelItem.GetPDSceneObjectGuid, Component.get_transform, Transform.get_position, LevelRamp.GetNextPointWhileFalling (+8) | 2 |
| 1 | yield | ret | 2 | 1 | call:0x1b88970 | LevelItem.GetPDSceneObjectGuid, Component.get_transform, Transform.get_position, LevelRamp.GetNextPointWhileFalling (+7) | 1 |
| 1 | yield | ret | 3 | 1 | call:0x1b88970 | LevelItem.GetPDSceneObjectGuid, Component.get_transform, Transform.get_position, LevelRamp.GetNextPointWhileFalling (+7) | 1 |
| 1 | yield | ret | 4 | 1 | call:UnityEngine.MonoBehaviour.StartCoroutine | LevelItem.GetPDSceneObjectGuid, Component.get_transform, Transform.get_position, LevelRamp.GetNextPointWhileFalling (+9) | 1 |
| 1 | yield | ret | 6 | 1 | call:UnityEngine.MonoBehaviour.StartCoroutine | LevelItem.GetPDSceneObjectGuid, Component.get_transform, Transform.get_position, LevelRamp.GetNextPointWhileFalling (+7) | 1 |
| 1 | yield | ret | 5 | 1 | call:UnityEngine.MonoBehaviour.StartCoroutine | LevelItem.GetPDSceneObjectGuid, Component.get_transform, Transform.get_position, LevelRamp.GetNextPointWhileFalling (+9) | 1 |
| 2 | finish | ret | -1 | 0 | — | BLR (indirect), Object.op_Equality, Object.op_Inequality, LevelSkateboardItemHandlerBase.ExitFromRamp | 2 |
| 2 | throw | noreturn_call | -1 | None | — | BLR (indirect), Object.op_Equality | 5 |
| 3 | finish | ret | -1 | 0 | — | BLR (indirect), Object.op_Equality, Object.op_Inequality, LevelSkateboardItemHandlerBase.ExitFromRamp | 2 |
| 3 | throw | noreturn_call | -1 | None | — | BLR (indirect), Object.op_Equality | 5 |
| 4 | yield | ret | 7 | 1 | call:UnityEngine.MonoBehaviour.StartCoroutine | BLR (indirect), LevelSkateboardItemHandlerBase.Slide, MonoBehaviour.StartCoroutine | 1 |
| 4 | throw | noreturn_call | -1 | None | — | — | 3 |
| 5 | yield | ret | 7 | 1 | call:UnityEngine.MonoBehaviour.StartCoroutine | BLR (indirect), LevelSkateboardItemHandlerBase.Slide, MonoBehaviour.StartCoroutine | 1 |
| 5 | throw | noreturn_call | -1 | None | — | — | 3 |
| 6 | yield | ret | 7 | 1 | call:UnityEngine.MonoBehaviour.StartCoroutine | BLR (indirect), LevelSkateboardItemHandlerBase.Slide, MonoBehaviour.StartCoroutine | 1 |
| 6 | throw | noreturn_call | -1 | None | — | — | 3 |
| 7 | finish | ret | -1 | 0 | — | — | 1 |
| 8 (outro) | finish | ret | inalterado | 0 | — | — | 1 |

## Outros métodos da máquina

- `.ctor`: igual em todos os estados (ret, estado não constante, chama Object..ctor).
- `IDisposable.Dispose`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator<System.Object>.get_Current`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator.Reset`: igual em todos os estados (noreturn_call, estado inalterado, chama NotSupportedException..ctor).
- `IEnumerator.get_Current`: igual em todos os estados (ret, estado inalterado).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 48 instruções, a caminhada executou 513 (48 delas no censo, 465 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Level/LevelSkateboardItemHandlerBase.cs`): campos e deslocamentos iguais aos do dicionário T023.
- Tabela de exceções: FDE 0x2254114–0x2254918 (igual à janela), 0 trechos protegidos, 0 de 0 landing pads alcançados.

## Switch em 0x22541b0 (tabela 0xb5670e, índice `x8`)

| Entrada | Alvo | Campo carregado |
|---:|---|---|
| 0 | 0x22542a0 | — |
| 1 | 0x2254490 | — |
| 2 | 0x22541b4 | — |
| 3 | 0x22541b4 | — |
| 4 | 0x2254618 | — |
| 5 | 0x2254638 | — |
| 6 | 0x2254658 | — |
| 7 | 0x22546b8 | — |

## Chamadas virtuais (BLR)

Slot do tipo declarado, lido do censo de vtable T024; a classe real em tempo de execução pode sobrescrever o método.

| BLR | Receptor | Tipo declarado | Slot | Método |
|---|---|---|---:|---|
| 0x22541d8 | _skateboardAnimationItemHandler | PWC.Level.LevelSkateboardAnimationItemHandlerBase | 6 | PWC.Level.LevelSkateboardAnimationItemHandlerBase.PlaySuitableIdle |
| 0x2254298 | <>4__this | PWC.Level.LevelSkateboardItemHandlerBase | 14 | PWC.Level.LevelSkateboardItemHandlerBase.JumpOnLandArea |
| 0x225467c | _skateboardAnimationItemHandler | PWC.Level.LevelSkateboardAnimationItemHandlerBase | 6 | PWC.Level.LevelSkateboardAnimationItemHandlerBase.PlaySuitableIdle |
| 0x2254714 | _skateboardAnimationItemHandler | PWC.Level.LevelSkateboardAnimationItemHandlerBase | 4 | PWC.Level.LevelSkateboardAnimationItemHandlerBase.PlayRailAnimation |
| 0x225479c | _skateboardAnimationItemHandler | PWC.Level.LevelSkateboardAnimationItemHandlerBase | 4 | PWC.Level.LevelSkateboardAnimationItemHandlerBase.PlayRailAnimation |
| 0x2254814 | _skateboardAnimationItemHandler | PWC.Level.LevelSkateboardAnimationItemHandlerBase | 5 | PWC.Level.LevelSkateboardAnimationItemHandlerBase.PlayMogglesAnimation |
| 0x2254868 | _skateboardAnimationItemHandler | PWC.Level.LevelSkateboardAnimationItemHandlerBase | 5 | PWC.Level.LevelSkateboardAnimationItemHandlerBase.PlayMogglesAnimation |

## Desconhecidos

- U1: arestas de exceção lidas da tabela do binário, tomadas uma vez por landing pad em cada estado de partida; se cada chamada protegida de fato lança não é provado
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 36})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote
- U8: chamadas virtuais BLR nomeadas pelo slot do tipo declarado (censo de vtable T024); a classe real em tempo de execução pode sobrescrever o método ({"count": 7})

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
