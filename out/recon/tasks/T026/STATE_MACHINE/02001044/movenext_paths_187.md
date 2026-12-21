# T026/STATE_MACHINE/02001044: transições medidas (#187)

- Máquina `<Init>d__8` de `PWC.Multiplayer.MPLobby` (async_metadata_interface, async, struct).
- Campos: `<>1__state` 0x0, `<>t__builder` 0x8, `<>4__this` 0x20, `<>u__1` 0x28, `<>u__2` 0x30.
- Estados de partida do MoveNext: -2, -1, 0, 1, 2 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---:|
| -2 | complete | ret | -2 | UnityServices.InitializeAsync, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+2) | 8 |
| -2 | fault | ret | -2 | UnityServices.InitializeAsync, AsyncTaskMethodBuilder.SetException, Task.GetAwaiter, TaskAwaiter.get_IsCompleted (+2) | 24 |
| -2 | throw | noreturn_call | inalterado | UnityServices.InitializeAsync, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+1) | 24 |
| -2 | suspend | ret | 1 | UnityServices.InitializeAsync, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+1) | 8 |
| -2 | suspend | ret | 0 | UnityServices.InitializeAsync, Task.GetAwaiter, TaskAwaiter.get_IsCompleted | 8 |
| -1 | complete | ret | -2 | UnityServices.InitializeAsync, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+2) | 8 |
| -1 | fault | ret | -2 | UnityServices.InitializeAsync, AsyncTaskMethodBuilder.SetException, Task.GetAwaiter, TaskAwaiter.get_IsCompleted (+2) | 24 |
| -1 | throw | noreturn_call | inalterado | UnityServices.InitializeAsync, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+1) | 24 |
| -1 | suspend | ret | 1 | UnityServices.InitializeAsync, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+1) | 8 |
| -1 | suspend | ret | 0 | UnityServices.InitializeAsync, Task.GetAwaiter, TaskAwaiter.get_IsCompleted | 8 |
| 0 | complete | ret | -2 | TaskAwaiter.GetResult, MPLobby.GetPlayerFromAnonymousLoginAsync, AsyncTaskMethodBuilder.SetResult | 4 |
| 0 | fault | ret | -2 | TaskAwaiter.GetResult, MPLobby.GetPlayerFromAnonymousLoginAsync, AsyncTaskMethodBuilder.SetException | 8 |
| 0 | throw | noreturn_call | -1 | TaskAwaiter.GetResult, MPLobby.GetPlayerFromAnonymousLoginAsync | 8 |
| 0 | suspend | ret | 1 | TaskAwaiter.GetResult, MPLobby.GetPlayerFromAnonymousLoginAsync | 4 |
| 1 | complete | ret | -2 | AsyncTaskMethodBuilder.SetResult | 4 |
| 1 | fault | ret | -2 | AsyncTaskMethodBuilder.SetException | 4 |
| 1 | throw | noreturn_call | -1 | — | 4 |
| 2 (outro) | complete | ret | -2 | UnityServices.InitializeAsync, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+2) | 8 |
| 2 (outro) | fault | ret | -2 | UnityServices.InitializeAsync, AsyncTaskMethodBuilder.SetException, Task.GetAwaiter, TaskAwaiter.get_IsCompleted (+2) | 24 |
| 2 (outro) | throw | noreturn_call | inalterado | UnityServices.InitializeAsync, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+1) | 24 |
| 2 (outro) | suspend | ret | 1 | UnityServices.InitializeAsync, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+1) | 8 |
| 2 (outro) | suspend | ret | 0 | UnityServices.InitializeAsync, Task.GetAwaiter, TaskAwaiter.get_IsCompleted | 8 |

## Outros métodos da máquina

- `SetStateMachine`: igual em todos os estados (tail_call, estado inalterado, chama AsyncTaskMethodBuilder.SetStateMachine).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 187 instruções, a caminhada executou 187 (187 delas no censo, 0 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Multiplayer/MPLobby.cs`): campos e deslocamentos iguais aos do dicionário T023.

## Desconhecidos

- U1: arestas de exceção não modeladas; landing pads só aparecem quando alcançados por desvio comum
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 10})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
