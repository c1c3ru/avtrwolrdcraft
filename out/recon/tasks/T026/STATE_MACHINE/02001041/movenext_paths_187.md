# T026/STATE_MACHINE/02001041: transições medidas (#187)

- Máquina `<DeleteInstance>d__7` de `PWC.Multiplayer.MPLobby` (async_metadata_interface, async, struct).
- Campos: `<>1__state` 0x0, `<>t__builder` 0x8, `<>u__1` 0x28.
- Estados de partida do MoveNext: -2, -1, 0, 1 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---:|
| -2 | complete | ret | -2 | Object.op_Equality, AsyncVoidMethodBuilder.SetResult, MPLobby.CleanupDemoLobbyAsync, Task.GetAwaiter (+5) | 108 |
| -2 | fault | ret | -2 | Object.op_Equality, AsyncVoidMethodBuilder.SetException, MPLobby.CleanupDemoLobbyAsync, Task.GetAwaiter (+2) | 46 |
| -2 | throw | noreturn_call | inalterado | Object.op_Equality, MPLobby.CleanupDemoLobbyAsync, Task.GetAwaiter, TaskAwaiter.get_IsCompleted (+1) | 91 |
| -2 | suspend | ret | 0 | Object.op_Equality, MPLobby.CleanupDemoLobbyAsync, Task.GetAwaiter, TaskAwaiter.get_IsCompleted | 11 |
| -1 | complete | ret | -2 | Object.op_Equality, AsyncVoidMethodBuilder.SetResult, MPLobby.CleanupDemoLobbyAsync, Task.GetAwaiter (+5) | 108 |
| -1 | fault | ret | -2 | Object.op_Equality, AsyncVoidMethodBuilder.SetException, MPLobby.CleanupDemoLobbyAsync, Task.GetAwaiter (+2) | 46 |
| -1 | throw | noreturn_call | inalterado | Object.op_Equality, MPLobby.CleanupDemoLobbyAsync, Task.GetAwaiter, TaskAwaiter.get_IsCompleted (+1) | 91 |
| -1 | suspend | ret | 0 | Object.op_Equality, MPLobby.CleanupDemoLobbyAsync, Task.GetAwaiter, TaskAwaiter.get_IsCompleted | 11 |
| 0 | complete | ret | -2 | TaskAwaiter.GetResult, Component.get_gameObject, Object.Destroy, AsyncVoidMethodBuilder.SetResult | 16 |
| 0 | fault | ret | -2 | TaskAwaiter.GetResult, AsyncVoidMethodBuilder.SetException | 4 |
| 0 | throw | noreturn_call | -1 | TaskAwaiter.GetResult | 8 |
| 1 (outro) | complete | ret | -2 | Object.op_Equality, AsyncVoidMethodBuilder.SetResult, MPLobby.CleanupDemoLobbyAsync, Task.GetAwaiter (+5) | 108 |
| 1 (outro) | fault | ret | -2 | Object.op_Equality, AsyncVoidMethodBuilder.SetException, MPLobby.CleanupDemoLobbyAsync, Task.GetAwaiter (+2) | 46 |
| 1 (outro) | throw | noreturn_call | inalterado | Object.op_Equality, MPLobby.CleanupDemoLobbyAsync, Task.GetAwaiter, TaskAwaiter.get_IsCompleted (+1) | 91 |
| 1 (outro) | suspend | ret | 0 | Object.op_Equality, MPLobby.CleanupDemoLobbyAsync, Task.GetAwaiter, TaskAwaiter.get_IsCompleted | 11 |

## Outros métodos da máquina

- `SetStateMachine`: igual em todos os estados (tail_call, estado inalterado, chama AsyncVoidMethodBuilder.SetStateMachine).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 189 instruções, a caminhada executou 189 (189 delas no censo, 0 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Multiplayer/MPLobby.cs`): campos e deslocamentos iguais aos do dicionário T023.

## Desconhecidos

- U1: arestas de exceção não modeladas; landing pads só aparecem quando alcançados por desvio comum
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 12})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote
- U6: limite de caminhos atingido; resumo parcial nestes estados ({"states": ["-1", "-2", "1"]})

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
