# T026/STATE_MACHINE/02001045: transições medidas (#187)

- Máquina `<JoinLobby>d__12` de `PWC.Multiplayer.MPLobby` (async_metadata_interface, async, struct).
- Campos: `<>1__state` 0x0, `<>t__builder` 0x8, `lobby` 0x28, `<>4__this` 0x30, `<>u__1` 0x38.
- Estados de partida do MoveNext: -2, -1, 0, 1 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---:|
| -2 | complete | ret | -2 | LobbyService.get_Instance, JoinLobbyByIdOptions..ctor, BLR (indirect), String.Concat (+2) | 16 |
| -2 | fault | ret | -2 | LobbyService.get_Instance, AsyncVoidMethodBuilder.SetException, JoinLobbyByIdOptions..ctor, BLR (indirect) | 78 |
| -2 | throw | noreturn_call | inalterado | LobbyService.get_Instance, JoinLobbyByIdOptions..ctor, BLR (indirect) | 154 |
| -2 | suspend | ret | 0 | LobbyService.get_Instance, JoinLobbyByIdOptions..ctor, BLR (indirect) | 7 |
| -2 | cut | loop_bound | inalterado | LobbyService.get_Instance, JoinLobbyByIdOptions..ctor | 1 |
| -1 | complete | ret | -2 | LobbyService.get_Instance, JoinLobbyByIdOptions..ctor, BLR (indirect), String.Concat (+2) | 16 |
| -1 | fault | ret | -2 | LobbyService.get_Instance, AsyncVoidMethodBuilder.SetException, JoinLobbyByIdOptions..ctor, BLR (indirect) | 78 |
| -1 | throw | noreturn_call | inalterado | LobbyService.get_Instance, JoinLobbyByIdOptions..ctor, BLR (indirect) | 154 |
| -1 | suspend | ret | 0 | LobbyService.get_Instance, JoinLobbyByIdOptions..ctor, BLR (indirect) | 7 |
| -1 | cut | loop_bound | inalterado | LobbyService.get_Instance, JoinLobbyByIdOptions..ctor | 1 |
| 0 | complete | ret | -2 | String.Concat, Debug.Log, AsyncVoidMethodBuilder.SetResult | 4 |
| 0 | fault | ret | -2 | AsyncVoidMethodBuilder.SetException | 18 |
| 0 | throw | noreturn_call | -1 | — | 36 |
| 1 (outro) | complete | ret | -2 | LobbyService.get_Instance, JoinLobbyByIdOptions..ctor, BLR (indirect), String.Concat (+2) | 16 |
| 1 (outro) | fault | ret | -2 | LobbyService.get_Instance, AsyncVoidMethodBuilder.SetException, JoinLobbyByIdOptions..ctor, BLR (indirect) | 78 |
| 1 (outro) | throw | noreturn_call | inalterado | LobbyService.get_Instance, JoinLobbyByIdOptions..ctor, BLR (indirect) | 154 |
| 1 (outro) | suspend | ret | 0 | LobbyService.get_Instance, JoinLobbyByIdOptions..ctor, BLR (indirect) | 7 |
| 1 (outro) | cut | loop_bound | inalterado | LobbyService.get_Instance, JoinLobbyByIdOptions..ctor | 1 |

## Outros métodos da máquina

- `SetStateMachine`: igual em todos os estados (tail_call, estado inalterado, chama AsyncVoidMethodBuilder.SetStateMachine).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 269 instruções, a caminhada executou 269 (269 delas no censo, 0 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Multiplayer/MPLobby.cs`): campos e deslocamentos iguais aos do dicionário T023.

## Desconhecidos

- U1: arestas de exceção não modeladas; landing pads só aparecem quando alcançados por desvio comum
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 26})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote
- U5: caminhos cortados pelo limite de laço (laço dentro do MoveNext) ({"count": 3})
- U6: limite de caminhos atingido; resumo parcial nestes estados ({"states": ["-1", "-2", "1"]})
- U8: chamada indireta BLR no MoveNext (delegate ou despacho virtual)

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
