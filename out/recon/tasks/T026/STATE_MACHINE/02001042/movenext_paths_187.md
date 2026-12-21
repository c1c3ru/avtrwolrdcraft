# T026/STATE_MACHINE/02001042: transições medidas (#187)

- Máquina `<GetAvailableLobbies>d__10` de `PWC.Multiplayer.MPLobby` (async_metadata_interface, async, struct).
- Campos: `<>1__state` 0x0, `<>t__builder` 0x8, `<>u__1` 0x20.
- Estados de partida do MoveNext: -2, -1, 0, 1 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---:|
| -2 | end_unnamed | ret | -2 | QueryOrder..ctor, LobbyService.get_Instance, QueryLobbiesOptions..ctor, BLR (indirect) | 127 |
| -2 | throw | noreturn_call | inalterado | QueryOrder..ctor, LobbyService.get_Instance, QueryLobbiesOptions..ctor, BLR (indirect) | 86 |
| -2 | suspend | ret | 0 | QueryOrder..ctor, LobbyService.get_Instance, QueryLobbiesOptions..ctor, BLR (indirect) | 40 |
| -2 | cut | loop_bound | inalterado | QueryOrder..ctor, LobbyService.get_Instance, QueryLobbiesOptions..ctor | 3 |
| -1 | end_unnamed | ret | -2 | QueryOrder..ctor, LobbyService.get_Instance, QueryLobbiesOptions..ctor, BLR (indirect) | 127 |
| -1 | throw | noreturn_call | inalterado | QueryOrder..ctor, LobbyService.get_Instance, QueryLobbiesOptions..ctor, BLR (indirect) | 86 |
| -1 | suspend | ret | 0 | QueryOrder..ctor, LobbyService.get_Instance, QueryLobbiesOptions..ctor, BLR (indirect) | 40 |
| -1 | cut | loop_bound | inalterado | QueryOrder..ctor, LobbyService.get_Instance, QueryLobbiesOptions..ctor | 3 |
| 0 | end_unnamed | ret | -2 | — | 8 |
| 0 | throw | noreturn_call | -1 | — | 4 |
| 1 (outro) | end_unnamed | ret | -2 | QueryOrder..ctor, LobbyService.get_Instance, QueryLobbiesOptions..ctor, BLR (indirect) | 127 |
| 1 (outro) | throw | noreturn_call | inalterado | QueryOrder..ctor, LobbyService.get_Instance, QueryLobbiesOptions..ctor, BLR (indirect) | 86 |
| 1 (outro) | suspend | ret | 0 | QueryOrder..ctor, LobbyService.get_Instance, QueryLobbiesOptions..ctor, BLR (indirect) | 40 |
| 1 (outro) | cut | loop_bound | inalterado | QueryOrder..ctor, LobbyService.get_Instance, QueryLobbiesOptions..ctor | 3 |

## Outros métodos da máquina

- `SetStateMachine`: igual em todos os estados (tail_call, estado inalterado, chama tail:managed:0x307bafc).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 340 instruções, a caminhada executou 328 (328 delas no censo, 0 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Multiplayer/MPLobby.cs`): campos e deslocamentos iguais aos do dicionário T023.

## Desconhecidos

- U1: arestas de exceção não modeladas; landing pads só aparecem quando alcançados por desvio comum
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 24})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote
- U5: caminhos cortados pelo limite de laço (laço dentro do MoveNext) ({"count": 3})
- U6: limite de caminhos atingido; resumo parcial nestes estados ({"states": ["-1", "-2", "1"]})
- U11: fim com estado -2 em que a chamada do builder é instância genérica sem nome no índice; conclusão e falha não foram separadas ({"count": 4})
- U12: endereços que o censo alcança e nenhum caminho percorrido executou (atrás de corte de laço ou só por exceção) ({"count": 12})
- U8: chamada indireta BLR no MoveNext (delegate ou despacho virtual)

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
