# T026/STATE_MACHINE/0200002c: transições medidas (#187)

- Máquina `<ThrowFrisbee>d__12` de `LevelCAFrisbeeItemHandler` (enumerator_metadata_interface, enumerador, classe).
- Campos: `<>1__state` 0x10, `<>2__current` 0x18, `<>4__this` 0x20, `<>8__1` 0x28.
- Estados de partida do MoveNext: -2, -1, 0, 1, 2 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Retorno | `<>2__current` | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---|---|---:|
| -2 | finish | ret | inalterado | 0 | — | — | 1 |
| -1 | finish | ret | inalterado | 0 | — | — | 1 |
| 0 | yield | ret | 1 | 1 | call:0x1b88970 | Object..ctor, WaitForSeconds..ctor | 1 |
| 0 | throw | noreturn_call | -1 | None | — | Object..ctor, Object.op_Equality, BLR (indirect), Component.get_transform (+10) | 33 |
| 0 | propagate | noreturn_call | -1 | None | — | Object..ctor | 3 |
| 0 | finish | ret | -1 | 0 | — | Object..ctor, Object.op_Equality, BLR (indirect), Component.get_transform (+11) | 35 |
| 0 | cut | loop_bound | -1 | None | — | Object..ctor, Object.op_Equality, BLR (indirect), Component.get_transform (+10) | 795 |
| 1 | cut | loop_bound | -1 | None | — | Component.get_transform, Transform.get_position, Object.op_Equality, BLR (indirect) (+9) | 7176 |
| 1 | throw | noreturn_call | -1 | None | — | Component.get_transform, Transform.get_position, Object.op_Equality, BLR (indirect) (+9) | 280 |
| 1 | propagate | noreturn_call | -1 | None | — | Component.get_transform, Transform.get_position, Object.op_Equality, BLR (indirect) (+9) | 89 |
| 1 | finish | ret | -1 | 0 | — | Object.op_Equality, Component.get_transform, Transform.get_position, BLR (indirect) (+10) | 304 |
| 1 | finish | ret | -1 | 0 | — | Component.get_transform, Transform.get_position, Object.op_Equality, BLR (indirect) (+10) | 81 |
| 1 | cut | loop_bound | -1 | None | — | Component.get_transform, Transform.get_position, Object.op_Equality, BLR (indirect) (+9) | 690 |
| 2 (outro) | finish | ret | inalterado | 0 | — | — | 1 |

## Outros métodos da máquina

- `.ctor`: igual em todos os estados (ret, estado não constante, chama Object..ctor).
- `IDisposable.Dispose`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator<System.Object>.get_Current`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator.Reset`: igual em todos os estados (noreturn_call, estado inalterado, chama NotSupportedException..ctor).
- `IEnumerator.get_Current`: igual em todos os estados (ret, estado inalterado).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 476 instruções, a caminhada executou 487 (476 delas no censo, 11 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/LevelCAFrisbeeItemHandler.cs`): campos e deslocamentos iguais aos do dicionário T023.
- Tabela de exceções: FDE 0x1c58204–0x1c589a0 (igual à janela), 15 trechos protegidos, 14 de 14 landing pads alcançados.

## Desconhecidos

- U1: arestas de exceção lidas da tabela do binário, tomadas uma vez por landing pad em cada estado de partida; se cada chamada protegida de fato lança não é provado
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 121})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote
- U5: caminhos cortados pelo limite de laço (laço dentro do MoveNext) ({"count": 3})
- U8: chamada indireta BLR no MoveNext (delegate ou despacho virtual)

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
