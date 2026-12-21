# T026/STATE_MACHINE/02000199: transições medidas (#187)

- Máquina `<Init>d__19` de `PazuCore.FullGamePackButton` (enumerator_metadata_interface, enumerador, classe).
- Campos: `<>1__state` 0x10, `<>2__current` 0x18, `<>4__this` 0x20, `<isSubscriptionMode>5__2` 0x28.
- Estados de partida do MoveNext: -2, -1, 0, 1, 2, 3, 4 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Retorno | `<>2__current` | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---|---|---:|
| -2 | finish | ret | inalterado | 0 | — | — | 2 |
| -1 | finish | ret | inalterado | 0 | — | — | 2 |
| 0 | yield | ret | 1 | 1 | call:0x1b88970 | Component.get_transform, Transform.get_localPosition, Transform.set_localPosition, WaitUntil..ctor | 6 |
| 0 | throw | noreturn_call | -1 | None | — | Component.get_transform, Transform.get_localPosition, Transform.set_localPosition, GameObject.SetActive (+3) | 176 |
| 0 | yield | ret | 2 | 1 | null | Component.get_transform, Transform.get_localPosition, Transform.set_localPosition, GameObject.SetActive (+5) | 74 |
| 1 | throw | noreturn_call | -1 | None | — | GameObject.SetActive, Selectable.set_targetGraphic, Component.get_gameObject, Component.get_transform (+2) | 180 |
| 1 | yield | ret | 2 | 1 | null | GameObject.SetActive, Selectable.set_targetGraphic, Component.get_gameObject, Component.get_transform (+4) | 76 |
| 2 | yield | ret | 3 | 1 | call:0x1b88970 | CanvasGroup.set_alpha, WaitForSeconds..ctor | 2 |
| 2 | finish | ret | -1 | 0 | — | CanvasGroup.set_alpha | 2 |
| 2 | throw | noreturn_call | -1 | None | — | — | 4 |
| 3 | finish | ret | -1 | 0 | — | — | 2 |
| 4 (outro) | finish | ret | inalterado | 0 | — | — | 2 |

## Outros métodos da máquina

- `.ctor`: igual em todos os estados (ret, estado não constante, chama Object..ctor).
- `IDisposable.Dispose`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator<System.Object>.get_Current`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator.Reset`: igual em todos os estados (noreturn_call, estado inalterado, chama NotSupportedException..ctor).
- `IEnumerator.get_Current`: igual em todos os estados (ret, estado inalterado).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 78 instruções, a caminhada executou 453 (78 delas no censo, 375 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/PazuCore/FullGamePackButton.cs`): campos e deslocamentos iguais aos do dicionário T023.
- Lote 04 anterior: MoveNext no mesmo endereço (sim), mesma janela (sim).

## Desconhecidos

- U1: arestas de exceção não modeladas; landing pads só aparecem quando alcançados por desvio comum
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 41})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote
- U6: limite de caminhos atingido; resumo parcial nestes estados ({"states": ["0", "1"]})
- U8: chamada indireta BLR no MoveNext (delegate ou despacho virtual)

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
