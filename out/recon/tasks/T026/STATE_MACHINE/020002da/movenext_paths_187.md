# T026/STATE_MACHINE/020002da: transições medidas (#187)

- Máquina `<WaitForInit>d__16` de `PazuCore.EndSession.EndSessionCardsController` (enumerator_metadata_interface, enumerador, classe).
- Campos: `<>1__state` 0x10, `<>2__current` 0x18, `<>4__this` 0x20.
- Estados de partida do MoveNext: -2, -1, 0, 1, 2, 3, 4, 5, 6 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Retorno | `<>2__current` | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---|---|---:|
| -2 | finish | ret | inalterado | 0 | — | — | 2 |
| -1 | finish | ret | inalterado | 0 | — | — | 2 |
| 0 | yield | ret | 1 | 1 | call:0x1b88970 | WaitUntil..ctor | 2 |
| 1 | yield | ret | 2 | 1 | call:0x1b88970 | WaitForSeconds..ctor | 2 |
| 2 | yield | ret | 3 | 1 | call:0x1b88970 | WaitUntil..ctor | 30 |
| 2 | yield | ret | 4 | 1 | null | Component.get_gameObject, Component.get_transform, Transform.get_localPosition, iTween.Hash (+1) | 68 |
| 2 | throw | noreturn_call | -1 | None | — | Component.get_gameObject, Component.get_transform, Transform.get_localPosition | 158 |
| 3 | yield | ret | 4 | 1 | null | Component.get_gameObject, Component.get_transform, Transform.get_localPosition, iTween.Hash (+1) | 32 |
| 3 | throw | noreturn_call | -1 | None | — | Component.get_gameObject, Component.get_transform, Transform.get_localPosition | 76 |
| 4 | yield | ret | 5 | 1 | call:0x1b88970 | WaitForSeconds..ctor | 2 |
| 5 | finish | ret | -1 | 0 | — | ListPositionCtrl.GetCenteredBox, Object.op_Inequality, EndSessionCardsController.AutoScroll, MonoBehaviour.StartCoroutine | 14 |
| 5 | throw | noreturn_call | -1 | None | — | ListPositionCtrl.GetCenteredBox, Object.op_Inequality | 18 |
| 6 (outro) | finish | ret | inalterado | 0 | — | — | 2 |

## Outros métodos da máquina

- `.ctor`: igual em todos os estados (ret, estado não constante, chama Object..ctor).
- `IDisposable.Dispose`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator<System.Object>.get_Current`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator.Reset`: igual em todos os estados (noreturn_call, estado inalterado, chama NotSupportedException..ctor).
- `IEnumerator.get_Current`: igual em todos os estados (ret, estado inalterado).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 78 instruções, a caminhada executou 415 (78 delas no censo, 337 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/PazuCore/EndSession/EndSessionCardsController.cs`): campos e deslocamentos iguais aos do dicionário T023.
- Lote 04 anterior: MoveNext no mesmo endereço (sim), mesma janela (sim); desconhecido bloqueante U12 (jump_table): the state dispatch is read from the jump table in libil2cpp.so.

## Desconhecidos

- U1: arestas de exceção não modeladas; landing pads só aparecem quando alcançados por desvio comum
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 24})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote
- U6: limite de caminhos atingido; resumo parcial nestes estados ({"states": ["2"]})

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
