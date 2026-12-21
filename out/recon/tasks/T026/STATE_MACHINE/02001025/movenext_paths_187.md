# T026/STATE_MACHINE/02001025: transições medidas (#187)

- Máquina `<JoinHost>d__17` de `PWC.Multiplayer.MPClient` (async_metadata_interface, async, struct).
- Campos: `<>1__state` 0x0, `<>t__builder` 0x8, `<>4__this` 0x28, `onFinish` 0x30, `joinCode` 0x38, `<>u__1` 0x40.
- Estados de partida do MoveNext: -2, -1, 0, 1 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---:|
| -2 | complete | ret | -2 | String.IsNullOrEmpty, AsyncVoidMethodBuilder.SetResult, BLR (indirect), RelayService.get_Instance (+7) | 172 |
| -2 | fault | ret | -2 | String.IsNullOrEmpty, RelayService.get_Instance, BLR (indirect), AsyncVoidMethodBuilder.SetException | 22 |
| -2 | throw | noreturn_call | inalterado | String.IsNullOrEmpty, RelayService.get_Instance, BLR (indirect) | 55 |
| -2 | suspend | ret | 0 | String.IsNullOrEmpty, RelayService.get_Instance, BLR (indirect) | 6 |
| -2 | cut | loop_bound | inalterado | String.IsNullOrEmpty, RelayService.get_Instance | 1 |
| -1 | complete | ret | -2 | String.IsNullOrEmpty, AsyncVoidMethodBuilder.SetResult, BLR (indirect), RelayService.get_Instance (+7) | 172 |
| -1 | fault | ret | -2 | String.IsNullOrEmpty, RelayService.get_Instance, BLR (indirect), AsyncVoidMethodBuilder.SetException | 22 |
| -1 | throw | noreturn_call | inalterado | String.IsNullOrEmpty, RelayService.get_Instance, BLR (indirect) | 55 |
| -1 | suspend | ret | 0 | String.IsNullOrEmpty, RelayService.get_Instance, BLR (indirect) | 6 |
| -1 | cut | loop_bound | inalterado | String.IsNullOrEmpty, RelayService.get_Instance | 1 |
| 0 | complete | ret | -2 | AsyncVoidMethodBuilder.SetResult, String.Concat, BLR (indirect), MPUtils.ShowErrorMessageIfNoMessageActive (+5) | 36 |
| 0 | fault | ret | -2 | AsyncVoidMethodBuilder.SetException | 4 |
| 0 | throw | noreturn_call | -1 | — | 10 |
| 1 (outro) | complete | ret | -2 | String.IsNullOrEmpty, AsyncVoidMethodBuilder.SetResult, BLR (indirect), RelayService.get_Instance (+7) | 172 |
| 1 (outro) | fault | ret | -2 | String.IsNullOrEmpty, RelayService.get_Instance, BLR (indirect), AsyncVoidMethodBuilder.SetException | 22 |
| 1 (outro) | throw | noreturn_call | inalterado | String.IsNullOrEmpty, RelayService.get_Instance, BLR (indirect) | 55 |
| 1 (outro) | suspend | ret | 0 | String.IsNullOrEmpty, RelayService.get_Instance, BLR (indirect) | 6 |
| 1 (outro) | cut | loop_bound | inalterado | String.IsNullOrEmpty, RelayService.get_Instance | 1 |

## Outros métodos da máquina

- `SetStateMachine`: igual em todos os estados (tail_call, estado inalterado, chama AsyncVoidMethodBuilder.SetStateMachine).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 370 instruções, a caminhada executou 345 (345 delas no censo, 0 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Multiplayer/MPClient.cs`): campos e deslocamentos iguais aos do dicionário T023.
- Lote 04 anterior: MoveNext no mesmo endereço (sim), mesma janela (sim); desconhecido bloqueante U5 (exception_regions): not answered: exception edges are not modeled here (U1).

## Desconhecidos

- U1: arestas de exceção não modeladas; landing pads só aparecem quando alcançados por desvio comum
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 22})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote
- U5: caminhos cortados pelo limite de laço (laço dentro do MoveNext) ({"count": 3})
- U6: limite de caminhos atingido; resumo parcial nestes estados ({"states": ["-1", "-2", "1"]})
- U12: endereços que o censo alcança e nenhum caminho percorrido executou (atrás de corte de laço ou só por exceção) ({"count": 25})
- U8: chamada indireta BLR no MoveNext (delegate ou despacho virtual)

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
