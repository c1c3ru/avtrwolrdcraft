# T026/STATE_MACHINE/02001060: transições medidas (#187)

- Máquina `<SignUserWithCustomTokenWithAutoRefresh>d__31` de `PWC.Multiplayer.MPRelayConnectionBase` (async_metadata_interface, async, struct).
- Campos: `<>1__state` 0x0, `<>t__builder` 0x8, `<>4__this` 0x20, `<>u__1` 0x28, `<>u__2` 0x30.
- Estados de partida do MoveNext: -2, -1, 0, 1 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---:|
| -2 | suspend | ret | 0 | AuthenticationService.get_Instance, BLR (indirect), Task.GetAwaiter, TaskAwaiter.get_IsCompleted | 6 |
| -2 | complete | ret | -2 | AuthenticationService.get_Instance, BLR (indirect), AsyncTaskMethodBuilder.SetResult, Task.GetAwaiter (+5) | 215 |
| -2 | cut | loop_bound | inalterado | AuthenticationService.get_Instance, BLR (indirect), Task.GetAwaiter, TaskAwaiter.get_IsCompleted (+2) | 5 |
| -2 | throw | noreturn_call | inalterado | AuthenticationService.get_Instance, BLR (indirect), Task.GetAwaiter, TaskAwaiter.get_IsCompleted (+2) | 18 |
| -2 | fault | ret | -2 | AuthenticationService.get_Instance, BLR (indirect), AsyncTaskMethodBuilder.SetException, Task.GetAwaiter (+3) | 12 |
| -1 | suspend | ret | 0 | AuthenticationService.get_Instance, BLR (indirect), Task.GetAwaiter, TaskAwaiter.get_IsCompleted | 6 |
| -1 | complete | ret | -2 | AuthenticationService.get_Instance, BLR (indirect), AsyncTaskMethodBuilder.SetResult, Task.GetAwaiter (+5) | 215 |
| -1 | cut | loop_bound | inalterado | AuthenticationService.get_Instance, BLR (indirect), Task.GetAwaiter, TaskAwaiter.get_IsCompleted (+2) | 5 |
| -1 | throw | noreturn_call | inalterado | AuthenticationService.get_Instance, BLR (indirect), Task.GetAwaiter, TaskAwaiter.get_IsCompleted (+2) | 18 |
| -1 | fault | ret | -2 | AuthenticationService.get_Instance, BLR (indirect), AsyncTaskMethodBuilder.SetException, Task.GetAwaiter (+3) | 12 |
| 0 | complete | ret | -2 | TaskAwaiter.GetResult, Debug.Log, AuthenticationService.get_Instance, AsyncTaskMethodBuilder.SetResult (+3) | 160 |
| 0 | cut | loop_bound | -1 | TaskAwaiter.GetResult, Debug.Log, AuthenticationService.get_Instance | 4 |
| 0 | throw | noreturn_call | -1 | TaskAwaiter.GetResult, Debug.Log, AuthenticationService.get_Instance | 12 |
| 0 | fault | ret | -2 | TaskAwaiter.GetResult, Debug.Log, AuthenticationService.get_Instance, AsyncTaskMethodBuilder.SetException | 8 |
| 1 (outro) | complete | ret | -2 | TaskAwaiter.GetResult, MPRelayConnectionBase.SigninToPazuCloud, AuthenticationService.get_Instance, BLR (indirect) (+4) | 224 |
| 1 (outro) | cut | loop_bound | -1 | TaskAwaiter.GetResult, MPRelayConnectionBase.SigninToPazuCloud, AuthenticationService.get_Instance, BLR (indirect) | 7 |
| 1 (outro) | throw | noreturn_call | -1 | TaskAwaiter.GetResult, MPRelayConnectionBase.SigninToPazuCloud, AuthenticationService.get_Instance, BLR (indirect) | 15 |
| 1 (outro) | fault | ret | -2 | TaskAwaiter.GetResult, MPRelayConnectionBase.SigninToPazuCloud, AuthenticationService.get_Instance, BLR (indirect) (+1) | 10 |

## Outros métodos da máquina

- `SetStateMachine`: igual em todos os estados (tail_call, estado inalterado, chama AsyncTaskMethodBuilder.SetStateMachine).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 487 instruções, a caminhada executou 422 (422 delas no censo, 0 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Multiplayer/MPRelayConnectionBase.cs`): campos e deslocamentos iguais aos do dicionário T023.

## Desconhecidos

- U1: arestas de exceção não modeladas; landing pads só aparecem quando alcançados por desvio comum
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 27})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote
- U5: caminhos cortados pelo limite de laço (laço dentro do MoveNext) ({"count": 4})
- U6: limite de caminhos atingido; resumo parcial nestes estados ({"states": ["-1", "-2", "1"]})
- U12: endereços que o censo alcança e nenhum caminho percorrido executou (atrás de corte de laço ou só por exceção) ({"count": 65})
- U10: imediatos gravados no deslocamento do estado que nenhum caminho percorrido grava (podem ser gravações em outro objeto) ({"values": [2]})
- U8: chamada indireta BLR no MoveNext (delegate ou despacho virtual)

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
