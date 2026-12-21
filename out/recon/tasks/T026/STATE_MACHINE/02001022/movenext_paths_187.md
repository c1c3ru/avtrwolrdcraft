# T026/STATE_MACHINE/02001022: transições medidas (#187)

- Máquina `<HandleChangeSceneRequest>d__8` de `PWC.Multiplayer.MPChangeSceneRequestsHandler` (enumerator_metadata_interface, enumerador, classe).
- Campos: `<>1__state` 0x10, `<>2__current` 0x18, `<>4__this` 0x20, `<data>5__2` 0x28, `<innerTimer>5__3` 0x30.
- Estados de partida do MoveNext: -2, -1, 0, 1, 2, 3, 4, 5 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Retorno | `<>2__current` | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---|---|---:|
| -2 | finish | ret | inalterado | 0 | — | — | 2 |
| -1 | finish | ret | inalterado | 0 | — | — | 2 |
| 0 | yield | ret | 1 | 1 | null | — | 2 |
| 0 | finish | ret | -1 | 0 | — | — | 2 |
| 0 | throw | noreturn_call | -1 | None | — | — | 4 |
| 1 | throw | noreturn_call | -1 | None | — | MPChangeSceneRequestsHandler.ContinueWithSceneChangeRequest, MPChangeSceneRequestsHandler.StartSceneForPlayer, Time.get_time, MPManager.IsPlayerInScene (+1) | 163 |
| 1 | yield | ret | 3 | 1 | null | MPChangeSceneRequestsHandler.ContinueWithSceneChangeRequest, MPChangeSceneRequestsHandler.StartSceneForPlayer, MPManager.IsPlayerInScene, Time.get_time (+1) | 46 |
| 1 | yield | ret | 4 | 1 | null | MPChangeSceneRequestsHandler.ContinueWithSceneChangeRequest, MPChangeSceneRequestsHandler.StartSceneForPlayer, MPManager.IsPlayerInScene, Time.get_time (+1) | 46 |
| 1 | yield | ret | 2 | 1 | null | MPChangeSceneRequestsHandler.ContinueWithSceneChangeRequest, Time.get_time | 1 |
| 2 | throw | noreturn_call | -1 | None | — | Time.get_time, MPChangeSceneRequestsHandler.StartSceneForPlayer, MPManager.IsPlayerInScene, Debug.Log | 162 |
| 2 | yield | ret | 3 | 1 | null | Time.get_time, MPChangeSceneRequestsHandler.StartSceneForPlayer, MPManager.IsPlayerInScene, Debug.Log | 46 |
| 2 | yield | ret | 4 | 1 | null | Time.get_time, MPChangeSceneRequestsHandler.StartSceneForPlayer, MPManager.IsPlayerInScene, Debug.Log | 46 |
| 2 | yield | ret | 2 | 1 | null | Time.get_time | 2 |
| 3 | yield | ret | 4 | 1 | null | Time.get_deltaTime, String.Concat, Debug.Log, MPManager.IsPlayerInScene | 16 |
| 3 | throw | noreturn_call | -1 | None | — | Time.get_deltaTime, String.Concat, Debug.Log, MPManager.IsPlayerInScene | 46 |
| 3 | yield | ret | 3 | 1 | null | Time.get_deltaTime, MPManager.IsPlayerInScene | 8 |
| 4 | yield | ret | 1 | 1 | null | — | 2 |
| 4 | finish | ret | -1 | 0 | — | — | 2 |
| 4 | throw | noreturn_call | -1 | None | — | — | 4 |
| 5 (outro) | finish | ret | inalterado | 0 | — | — | 2 |

## Outros métodos da máquina

- `.ctor`: igual em todos os estados (ret, estado não constante, chama Object..ctor).
- `IDisposable.Dispose`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator<System.Object>.get_Current`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator.Reset`: igual em todos os estados (noreturn_call, estado inalterado, chama NotSupportedException..ctor).
- `IEnumerator.get_Current`: igual em todos os estados (ret, estado inalterado).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 52 instruções, a caminhada executou 239 (52 delas no censo, 187 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Multiplayer/MPChangeSceneRequestsHandler.cs`): campos e deslocamentos iguais aos do dicionário T023.
- Lote 04 anterior: MoveNext no mesmo endereço (sim), mesma janela (sim); desconhecido bloqueante U1 (jump_table): the state dispatch is read from the jump table in libil2cpp.so.

## Desconhecidos

- U1: arestas de exceção não modeladas; landing pads só aparecem quando alcançados por desvio comum
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 18})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote
- U6: limite de caminhos atingido; resumo parcial nestes estados ({"states": ["1", "2"]})

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
