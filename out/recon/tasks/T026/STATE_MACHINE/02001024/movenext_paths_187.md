# T026/STATE_MACHINE/02001024: transições medidas (#187)

- Máquina `<InitInternal>d__16` de `PWC.Multiplayer.MPClient` (async_metadata_interface, async, struct).
- Campos: `<>1__state` 0x0, `<>t__builder` 0x8, `<>4__this` 0x20, `<>u__1` 0x28.
- Estados de partida do MoveNext: -2, -1, 0, 1 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---:|
| -2 | suspend | ret | 0 | MPRelayConnectionBase.InitInternal, Task.GetAwaiter, TaskAwaiter.get_IsCompleted | 4 |
| -2 | complete | ret | -2 | MPRelayConnectionBase.InitInternal, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+3) | 56 |
| -2 | fault | ret | -2 | AsyncTaskMethodBuilder.SetException, MPRelayConnectionBase.InitInternal, Task.GetAwaiter, TaskAwaiter.get_IsCompleted (+3) | 40 |
| -2 | throw | noreturn_call | inalterado | MPRelayConnectionBase.InitInternal, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+2) | 40 |
| -2 | cut | loop_bound | inalterado | MPRelayConnectionBase.InitInternal, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+1) | 2 |
| -1 | suspend | ret | 0 | MPRelayConnectionBase.InitInternal, Task.GetAwaiter, TaskAwaiter.get_IsCompleted | 4 |
| -1 | complete | ret | -2 | MPRelayConnectionBase.InitInternal, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+3) | 56 |
| -1 | fault | ret | -2 | AsyncTaskMethodBuilder.SetException, MPRelayConnectionBase.InitInternal, Task.GetAwaiter, TaskAwaiter.get_IsCompleted (+3) | 40 |
| -1 | throw | noreturn_call | inalterado | MPRelayConnectionBase.InitInternal, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+2) | 40 |
| -1 | cut | loop_bound | inalterado | MPRelayConnectionBase.InitInternal, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+1) | 2 |
| 0 | complete | ret | -2 | TaskAwaiter.GetResult, AuthenticationService.get_Instance, BLR (indirect), AsyncTaskMethodBuilder.SetResult | 56 |
| 0 | fault | ret | -2 | TaskAwaiter.GetResult, AuthenticationService.get_Instance, AsyncTaskMethodBuilder.SetException, BLR (indirect) | 32 |
| 0 | throw | noreturn_call | -1 | TaskAwaiter.GetResult, AuthenticationService.get_Instance, BLR (indirect) | 32 |
| 0 | cut | loop_bound | -1 | TaskAwaiter.GetResult, AuthenticationService.get_Instance | 2 |
| 1 (outro) | suspend | ret | 0 | MPRelayConnectionBase.InitInternal, Task.GetAwaiter, TaskAwaiter.get_IsCompleted | 4 |
| 1 (outro) | complete | ret | -2 | MPRelayConnectionBase.InitInternal, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+3) | 56 |
| 1 (outro) | fault | ret | -2 | AsyncTaskMethodBuilder.SetException, MPRelayConnectionBase.InitInternal, Task.GetAwaiter, TaskAwaiter.get_IsCompleted (+3) | 40 |
| 1 (outro) | throw | noreturn_call | inalterado | MPRelayConnectionBase.InitInternal, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+2) | 40 |
| 1 (outro) | cut | loop_bound | inalterado | MPRelayConnectionBase.InitInternal, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult (+1) | 2 |

## Outros métodos da máquina

- `SetStateMachine`: igual em todos os estados (tail_call, estado inalterado, chama AsyncTaskMethodBuilder.SetStateMachine).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 154 instruções, a caminhada executou 154 (154 delas no censo, 0 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Multiplayer/MPClient.cs`): campos e deslocamentos iguais aos do dicionário T023.
- Lote 04 anterior: MoveNext no mesmo endereço (sim), mesma janela (sim); desconhecido bloqueante U5 (exception_regions): not answered: exception edges are not modeled here (U1).

## Desconhecidos

- U1: arestas de exceção não modeladas; landing pads só aparecem quando alcançados por desvio comum
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 17})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote
- U5: caminhos cortados pelo limite de laço (laço dentro do MoveNext) ({"count": 4})
- U8: chamada indireta BLR no MoveNext (delegate ou despacho virtual)

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
