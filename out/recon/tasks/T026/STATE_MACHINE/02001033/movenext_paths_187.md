# T026/STATE_MACHINE/02001033: transições medidas (#187)

- Máquina `<InitInternal>d__32` de `PWC.Multiplayer.MPHost` (async_metadata_interface, async, struct).
- Campos: `<>1__state` 0x0, `<>t__builder` 0x8, `<>4__this` 0x20, `<>u__1` 0x28, `<>u__2` 0x30.
- Estados de partida do MoveNext: -2, -1, 0, 1, 2, 3 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---:|
| -2 | complete | ret | -2 | MPHost.<>n__0, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+6) | 49 |
| -2 | fault | ret | -2 | AsyncTaskMethodBuilder.SetException, MPHost.<>n__0, Task.GetAwaiter, TaskAwaiter.get_IsCompleted (+6) | 86 |
| -2 | throw | noreturn_call | inalterado | MPHost.<>n__0, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+5) | 86 |
| -2 | suspend | ret | 2 | MPHost.<>n__0, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+5) | 16 |
| -2 | suspend | ret | 1 | MPHost.<>n__0, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+3) | 16 |
| -2 | cut | loop_bound | inalterado | MPHost.<>n__0, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+1) | 1 |
| -2 | suspend | ret | 0 | MPHost.<>n__0, Task.GetAwaiter, TaskAwaiter.get_IsCompleted | 2 |
| -1 | complete | ret | -2 | MPHost.<>n__0, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+6) | 49 |
| -1 | fault | ret | -2 | AsyncTaskMethodBuilder.SetException, MPHost.<>n__0, Task.GetAwaiter, TaskAwaiter.get_IsCompleted (+6) | 86 |
| -1 | throw | noreturn_call | inalterado | MPHost.<>n__0, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+5) | 86 |
| -1 | suspend | ret | 2 | MPHost.<>n__0, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+5) | 16 |
| -1 | suspend | ret | 1 | MPHost.<>n__0, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+3) | 16 |
| -1 | cut | loop_bound | inalterado | MPHost.<>n__0, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+1) | 1 |
| -1 | suspend | ret | 0 | MPHost.<>n__0, Task.GetAwaiter, TaskAwaiter.get_IsCompleted | 2 |
| 0 | complete | ret | -2 | TaskAwaiter.GetResult, AuthenticationService.get_Instance, BLR (indirect), AsyncTaskMethodBuilder.SetResult (+5) | 52 |
| 0 | fault | ret | -2 | TaskAwaiter.GetResult, AuthenticationService.get_Instance, AsyncTaskMethodBuilder.SetException, BLR (indirect) (+5) | 85 |
| 0 | throw | noreturn_call | -1 | TaskAwaiter.GetResult, AuthenticationService.get_Instance, BLR (indirect), MPHost.AllocateHost (+4) | 84 |
| 0 | suspend | ret | 2 | TaskAwaiter.GetResult, AuthenticationService.get_Instance, BLR (indirect), MPHost.AllocateHost (+4) | 18 |
| 0 | suspend | ret | 1 | TaskAwaiter.GetResult, AuthenticationService.get_Instance, BLR (indirect), MPHost.AllocateHost (+2) | 16 |
| 0 | cut | loop_bound | -1 | TaskAwaiter.GetResult, AuthenticationService.get_Instance | 1 |
| 1 | complete | ret | -2 | TaskAwaiter.GetResult, MPHost.BindHostToRelay, MPHost.GetJoinCode, AsyncTaskMethodBuilder.SetResult (+1) | 8 |
| 1 | fault | ret | -2 | TaskAwaiter.GetResult, AsyncTaskMethodBuilder.SetException, MPHost.BindHostToRelay, MPHost.GetJoinCode | 12 |
| 1 | throw | noreturn_call | -1 | TaskAwaiter.GetResult, MPHost.BindHostToRelay, MPHost.GetJoinCode | 12 |
| 1 | suspend | ret | 2 | TaskAwaiter.GetResult, MPHost.BindHostToRelay, MPHost.GetJoinCode | 4 |
| 2 | complete | ret | -2 | AsyncTaskMethodBuilder.SetResult, BLR (indirect) | 8 |
| 2 | fault | ret | -2 | AsyncTaskMethodBuilder.SetException | 4 |
| 2 | throw | noreturn_call | -1 | — | 4 |
| 3 (outro) | complete | ret | -2 | MPHost.<>n__0, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+6) | 49 |
| 3 (outro) | fault | ret | -2 | AsyncTaskMethodBuilder.SetException, MPHost.<>n__0, Task.GetAwaiter, TaskAwaiter.get_IsCompleted (+6) | 86 |
| 3 (outro) | throw | noreturn_call | inalterado | MPHost.<>n__0, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+5) | 86 |
| 3 (outro) | suspend | ret | 2 | MPHost.<>n__0, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+5) | 16 |
| 3 (outro) | suspend | ret | 1 | MPHost.<>n__0, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+3) | 16 |
| 3 (outro) | cut | loop_bound | inalterado | MPHost.<>n__0, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+1) | 1 |
| 3 (outro) | suspend | ret | 0 | MPHost.<>n__0, Task.GetAwaiter, TaskAwaiter.get_IsCompleted | 2 |

## Outros métodos da máquina

- `SetStateMachine`: igual em todos os estados (tail_call, estado inalterado, chama AsyncTaskMethodBuilder.SetStateMachine).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 279 instruções, a caminhada executou 279 (279 delas no censo, 0 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Multiplayer/MPHost.cs`): campos e deslocamentos iguais aos do dicionário T023.
- Lote 04 anterior: MoveNext no mesmo endereço (sim), mesma janela (sim); desconhecido bloqueante U1 (exception_regions): not answered: exception edges are not modeled here (U1).

## Desconhecidos

- U1: arestas de exceção não modeladas; landing pads só aparecem quando alcançados por desvio comum
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 23})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote
- U5: caminhos cortados pelo limite de laço (laço dentro do MoveNext) ({"count": 4})
- U6: limite de caminhos atingido; resumo parcial nestes estados ({"states": ["-1", "-2", "0", "3"]})
- U8: chamada indireta BLR no MoveNext (delegate ou despacho virtual)

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
