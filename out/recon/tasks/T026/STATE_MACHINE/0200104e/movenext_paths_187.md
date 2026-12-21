# T026/STATE_MACHINE/0200104e: transições medidas (#187)

- Máquina `<WaitingForPlayers>d__89` de `PWC.Multiplayer.MPManager` (enumerator_metadata_interface, enumerador, classe).
- Campos: `<>1__state` 0x10, `<>2__current` 0x18, `<>4__this` 0x20.
- Estados de partida do MoveNext: -2, -1, 0, 1, 2 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Retorno | `<>2__current` | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---|---|---:|
| -2 | finish | ret | inalterado | 0 | — | — | 2 |
| -1 | finish | ret | inalterado | 0 | — | — | 2 |
| 0 | yield | ret | 1 | 1 | null | — | 12 |
| 0 | finish | ret | -1 | 0 | — | MPManager.ContinueGame | 24 |
| 0 | throw | noreturn_call | -1 | None | — | — | 24 |
| 0 | cut | loop_bound | -1 | None | — | — | 4 |
| 1 | yield | ret | 1 | 1 | null | Int32.ToString, String.Concat, Debug.LogWarning | 48 |
| 1 | finish | ret | -1 | 0 | — | Int32.ToString, String.Concat, Debug.LogWarning, MPManager.ContinueGame | 96 |
| 1 | throw | noreturn_call | -1 | None | — | Int32.ToString, String.Concat, Debug.LogWarning | 95 |
| 1 | cut | loop_bound | -1 | None | — | Int32.ToString, String.Concat, Debug.LogWarning | 17 |
| 2 (outro) | finish | ret | inalterado | 0 | — | — | 2 |

## Outros métodos da máquina

- `.ctor`: igual em todos os estados (ret, estado não constante, chama Object..ctor).
- `IDisposable.Dispose`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator<System.Object>.get_Current`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator.Reset`: igual em todos os estados (noreturn_call, estado inalterado, chama NotSupportedException..ctor).
- `IEnumerator.get_Current`: igual em todos os estados (ret, estado inalterado).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 171 instruções, a caminhada executou 171 (171 delas no censo, 0 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Multiplayer/MPManager.cs`): campos e deslocamentos iguais aos do dicionário T023.

## Desconhecidos

- U1: arestas de exceção não modeladas; landing pads só aparecem quando alcançados por desvio comum
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 25})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote
- U5: caminhos cortados pelo limite de laço (laço dentro do MoveNext) ({"count": 2})
- U6: limite de caminhos atingido; resumo parcial nestes estados ({"states": ["1"]})

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
