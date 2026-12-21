# T026/STATE_MACHINE/02001031: transições medidas (#187)

- Máquina `<AllocateHost>d__33` de `PWC.Multiplayer.MPHost` (async_metadata_interface, async, struct).
- Campos: `<>1__state` 0x0, `<>t__builder` 0x8, `<>4__this` 0x20, `<maxConnections>5__2` 0x28, `<>u__1` 0x30.
- Estados de partida do MoveNext: -2, -1, 0, 1 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---:|
| -2 | complete | ret | -2 | Debug.Log, String.Concat, RelayService.get_Instance, BLR (indirect) (+3) | 48 |
| -2 | fault | ret | -2 | Debug.Log, String.Concat, RelayService.get_Instance, AsyncTaskMethodBuilder.SetException (+1) | 92 |
| -2 | throw | noreturn_call | inalterado | Debug.Log, String.Concat, RelayService.get_Instance, BLR (indirect) | 92 |
| -2 | suspend | ret | 0 | Debug.Log, String.Concat, RelayService.get_Instance, BLR (indirect) | 22 |
| -2 | cut | loop_bound | inalterado | Debug.Log, String.Concat, RelayService.get_Instance | 2 |
| -1 | complete | ret | -2 | Debug.Log, String.Concat, RelayService.get_Instance, BLR (indirect) (+3) | 48 |
| -1 | fault | ret | -2 | Debug.Log, String.Concat, RelayService.get_Instance, AsyncTaskMethodBuilder.SetException (+1) | 92 |
| -1 | throw | noreturn_call | inalterado | Debug.Log, String.Concat, RelayService.get_Instance, BLR (indirect) | 92 |
| -1 | suspend | ret | 0 | Debug.Log, String.Concat, RelayService.get_Instance, BLR (indirect) | 22 |
| -1 | cut | loop_bound | inalterado | Debug.Log, String.Concat, RelayService.get_Instance | 2 |
| 0 | complete | ret | -2 | String.Format, Debug.Log, AllocatorHandle.op_Implicit, AsyncTaskMethodBuilder.SetResult | 8 |
| 0 | fault | ret | -2 | AsyncTaskMethodBuilder.SetException | 12 |
| 0 | throw | noreturn_call | -1 | — | 12 |
| 1 (outro) | complete | ret | -2 | Debug.Log, String.Concat, RelayService.get_Instance, BLR (indirect) (+3) | 48 |
| 1 (outro) | fault | ret | -2 | Debug.Log, String.Concat, RelayService.get_Instance, AsyncTaskMethodBuilder.SetException (+1) | 92 |
| 1 (outro) | throw | noreturn_call | inalterado | Debug.Log, String.Concat, RelayService.get_Instance, BLR (indirect) | 92 |
| 1 (outro) | suspend | ret | 0 | Debug.Log, String.Concat, RelayService.get_Instance, BLR (indirect) | 22 |
| 1 (outro) | cut | loop_bound | inalterado | Debug.Log, String.Concat, RelayService.get_Instance | 2 |

## Outros métodos da máquina

- `SetStateMachine`: igual em todos os estados (tail_call, estado inalterado, chama AsyncTaskMethodBuilder.SetStateMachine).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 254 instruções, a caminhada executou 254 (254 delas no censo, 0 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Multiplayer/MPHost.cs`): campos e deslocamentos iguais aos do dicionário T023.
- Lote 04 anterior: MoveNext no mesmo endereço (sim), mesma janela (sim); desconhecido bloqueante U5 (exception_regions): not answered: exception edges are not modeled here (U1).

## Desconhecidos

- U1: arestas de exceção não modeladas; landing pads só aparecem quando alcançados por desvio comum
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 18})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote
- U5: caminhos cortados pelo limite de laço (laço dentro do MoveNext) ({"count": 3})
- U6: limite de caminhos atingido; resumo parcial nestes estados ({"states": ["-1", "-2", "1"]})
- U8: chamada indireta BLR no MoveNext (delegate ou despacho virtual)

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
