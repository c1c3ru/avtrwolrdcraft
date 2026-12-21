# T026/STATE_MACHINE/0200103e: transições medidas (#187)

- Máquina `<CleanupDemoLobbyAsync>d__9` de `PWC.Multiplayer.MPLobby` (async_metadata_interface, async, struct).
- Campos: `<>1__state` 0x0, `<>t__builder` 0x8, `<>4__this` 0x20, `<>u__1` 0x28.
- Estados de partida do MoveNext: -2, -1, 0, 1 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---:|
| -2 | complete | ret | -2 | AuthenticationService.get_Instance, BLR (indirect), String.Equals, LobbyService.get_Instance (+6) | 24 |
| -2 | fault | ret | -2 | AuthenticationService.get_Instance, BLR (indirect), String.Equals, LobbyService.get_Instance (+4) | 111 |
| -2 | throw | noreturn_call | inalterado | AuthenticationService.get_Instance, BLR (indirect), String.Equals, LobbyService.get_Instance (+3) | 110 |
| -2 | suspend | ret | 0 | AuthenticationService.get_Instance, BLR (indirect), String.Equals, LobbyService.get_Instance (+2) | 10 |
| -2 | cut | loop_bound | inalterado | AuthenticationService.get_Instance, BLR (indirect), String.Equals, LobbyService.get_Instance | 1 |
| -1 | complete | ret | -2 | AuthenticationService.get_Instance, BLR (indirect), String.Equals, LobbyService.get_Instance (+6) | 24 |
| -1 | fault | ret | -2 | AuthenticationService.get_Instance, BLR (indirect), String.Equals, LobbyService.get_Instance (+4) | 111 |
| -1 | throw | noreturn_call | inalterado | AuthenticationService.get_Instance, BLR (indirect), String.Equals, LobbyService.get_Instance (+3) | 110 |
| -1 | suspend | ret | 0 | AuthenticationService.get_Instance, BLR (indirect), String.Equals, LobbyService.get_Instance (+2) | 10 |
| -1 | cut | loop_bound | inalterado | AuthenticationService.get_Instance, BLR (indirect), String.Equals, LobbyService.get_Instance | 1 |
| 0 | complete | ret | -2 | TaskAwaiter.GetResult, String.Concat, Debug.Log, AsyncTaskMethodBuilder.SetResult | 8 |
| 0 | fault | ret | -2 | TaskAwaiter.GetResult, AsyncTaskMethodBuilder.SetException | 36 |
| 0 | throw | noreturn_call | -1 | TaskAwaiter.GetResult | 36 |
| 1 (outro) | complete | ret | -2 | AuthenticationService.get_Instance, BLR (indirect), String.Equals, LobbyService.get_Instance (+6) | 24 |
| 1 (outro) | fault | ret | -2 | AuthenticationService.get_Instance, BLR (indirect), String.Equals, LobbyService.get_Instance (+4) | 111 |
| 1 (outro) | throw | noreturn_call | inalterado | AuthenticationService.get_Instance, BLR (indirect), String.Equals, LobbyService.get_Instance (+3) | 110 |
| 1 (outro) | suspend | ret | 0 | AuthenticationService.get_Instance, BLR (indirect), String.Equals, LobbyService.get_Instance (+2) | 10 |
| 1 (outro) | cut | loop_bound | inalterado | AuthenticationService.get_Instance, BLR (indirect), String.Equals, LobbyService.get_Instance | 1 |

## Outros métodos da máquina

- `SetStateMachine`: igual em todos os estados (tail_call, estado inalterado, chama AsyncTaskMethodBuilder.SetStateMachine).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 295 instruções, a caminhada executou 289 (289 delas no censo, 0 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Multiplayer/MPLobby.cs`): campos e deslocamentos iguais aos do dicionário T023.

## Desconhecidos

- U1: arestas de exceção não modeladas; landing pads só aparecem quando alcançados por desvio comum
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 33})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote
- U5: caminhos cortados pelo limite de laço (laço dentro do MoveNext) ({"count": 3})
- U6: limite de caminhos atingido; resumo parcial nestes estados ({"states": ["-1", "-2", "1"]})
- U12: endereços que o censo alcança e nenhum caminho percorrido executou (atrás de corte de laço ou só por exceção) ({"count": 6})
- U8: chamada indireta BLR no MoveNext (delegate ou despacho virtual)

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
