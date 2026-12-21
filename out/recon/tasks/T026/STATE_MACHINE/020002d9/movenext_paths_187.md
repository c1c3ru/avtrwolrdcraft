# T026/STATE_MACHINE/020002d9: transições medidas (#187)

- Máquina `<AutoScroll>d__17` de `PazuCore.EndSession.EndSessionCardsController` (enumerator_metadata_interface, enumerador, classe).
- Campos: `<>1__state` 0x10, `<>2__current` 0x18, `<>4__this` 0x20, `<interval>5__2` 0x28, `<timer>5__3` 0x2c.
- Estados de partida do MoveNext: -2, -1, 0, 1, 2, 3, 4 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Retorno | `<>2__current` | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---|---|---:|
| -2 | finish | ret | inalterado | 0 | — | — | 2 |
| -1 | finish | ret | inalterado | 0 | — | — | 2 |
| 0 | yield | ret | 1 | 1 | null | Input.GetMouseButton, EventSystem.get_current, Object.op_Inequality | 48 |
| 0 | yield | ret | 2 | 1 | null | Input.GetMouseButton, Time.get_deltaTime, EventSystem.get_current, Object.op_Inequality | 111 |
| 0 | throw | noreturn_call | -1 | None | — | Input.GetMouseButton, EventSystem.get_current, Object.op_Inequality, ListPositionCtrl.GetCenteredBox | 87 |
| 0 | yield | ret | 3 | 1 | null | ListPositionCtrl.GetCenteredBox, ListPositionCtrl.MoveToListBoxIndex | 6 |
| 0 | finish | ret | -1 | 0 | — | Utils.SystemLogError | 4 |
| 1 | yield | ret | 1 | 1 | null | Input.GetMouseButton, EventSystem.get_current, Object.op_Inequality | 32 |
| 1 | yield | ret | 2 | 1 | null | Input.GetMouseButton, Time.get_deltaTime, EventSystem.get_current, Object.op_Inequality | 74 |
| 1 | throw | noreturn_call | -1 | None | — | Input.GetMouseButton, EventSystem.get_current, Object.op_Inequality, ListPositionCtrl.GetCenteredBox | 56 |
| 1 | yield | ret | 3 | 1 | null | ListPositionCtrl.GetCenteredBox, ListPositionCtrl.MoveToListBoxIndex | 4 |
| 2 | yield | ret | 1 | 1 | null | Input.GetMouseButton, EventSystem.get_current, Object.op_Inequality | 32 |
| 2 | yield | ret | 2 | 1 | null | Input.GetMouseButton, Time.get_deltaTime, EventSystem.get_current, Object.op_Inequality | 74 |
| 2 | throw | noreturn_call | -1 | None | — | Input.GetMouseButton, EventSystem.get_current, Object.op_Inequality, ListPositionCtrl.GetCenteredBox | 56 |
| 2 | yield | ret | 3 | 1 | null | ListPositionCtrl.GetCenteredBox, ListPositionCtrl.MoveToListBoxIndex | 4 |
| 3 | yield | ret | 1 | 1 | null | Input.GetMouseButton, EventSystem.get_current, Object.op_Inequality | 32 |
| 3 | yield | ret | 2 | 1 | null | Input.GetMouseButton, Time.get_deltaTime, EventSystem.get_current, Object.op_Inequality | 74 |
| 3 | throw | noreturn_call | -1 | None | — | Input.GetMouseButton, EventSystem.get_current, Object.op_Inequality, ListPositionCtrl.GetCenteredBox | 56 |
| 3 | yield | ret | 3 | 1 | null | ListPositionCtrl.GetCenteredBox, ListPositionCtrl.MoveToListBoxIndex | 4 |
| 4 (outro) | finish | ret | inalterado | 0 | — | — | 2 |

## Outros métodos da máquina

- `.ctor`: igual em todos os estados (ret, estado não constante, chama Object..ctor).
- `IDisposable.Dispose`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator<System.Object>.get_Current`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator.Reset`: igual em todos os estados (noreturn_call, estado inalterado, chama NotSupportedException..ctor).
- `IEnumerator.get_Current`: igual em todos os estados (ret, estado inalterado).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 47 instruções, a caminhada executou 199 (47 delas no censo, 152 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/PazuCore/EndSession/EndSessionCardsController.cs`): campos e deslocamentos iguais aos do dicionário T023.
- Lote 04 anterior: MoveNext no mesmo endereço (sim), mesma janela (sim); desconhecido bloqueante U12 (jump_table): the state dispatch is read from the jump table in libil2cpp.so.

## Desconhecidos

- U1: arestas de exceção não modeladas; landing pads só aparecem quando alcançados por desvio comum
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 17})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote
- U6: limite de caminhos atingido; resumo parcial nestes estados ({"states": ["0"]})

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
