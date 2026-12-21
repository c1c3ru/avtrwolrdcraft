# T026/STATE_MACHINE/0200042e: transições medidas (#187)

- Máquina `<Start>d__16` de `PazuCore.AF.Feed.FeedView` (enumerator_metadata_interface, enumerador, classe).
- Campos: `<>1__state` 0x10, `<>2__current` 0x18, `<>4__this` 0x20, `<>7__wrap1` 0x28.
- Estados de partida do MoveNext: -2, -1, 0, 1, 2, 3, 4 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Retorno | `<>2__current` | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---|---|---:|
| -2 | finish | ret | inalterado | 0 | — | — | 2 |
| -1 | finish | ret | inalterado | 0 | — | — | 2 |
| 0 | yield | ret | 1 | 1 | null | FeedDataManager.GetNewDataFromServer | 4 |
| 0 | yield | ret | 3 | 1 | null | FeedDataManager.GetNewDataFromServer | 4 |
| 0 | finish | ret | -1 | 0 | — | — | 28 |
| 0 | cut | loop_bound | -1 | None | — | — | 32 |
| 0 | throw | noreturn_call | -1 | None | — | — | 28 |
| 1 | yield | ret | 2 | 1 | call:0x1b88970 | WaitWhile..ctor | 12 |
| 2 | cut | loop_bound | -1 | None | — | FeedView.CalculateTexturesLoadingAreaBounds, Convert.ToInt32, Transform.GetChild, FeedItemView.SetModel (+1) | 97 |
| 2 | finish | ret | -1 | 0 | — | FeedView.CalculateTexturesLoadingAreaBounds, Convert.ToInt32, Transform.GetChild, FeedItemView.SetModel (+1) | 81 |
| 2 | throw | noreturn_call | -1 | None | — | FeedView.CalculateTexturesLoadingAreaBounds, Convert.ToInt32, Transform.GetChild, FeedItemView.SetModel (+1) | 78 |
| 3 | cut | loop_bound | -1 | None | — | FeedView.CalculateTexturesLoadingAreaBounds, Convert.ToInt32, Transform.GetChild, FeedItemView.SetModel (+1) | 97 |
| 3 | finish | ret | -1 | 0 | — | FeedView.CalculateTexturesLoadingAreaBounds, Convert.ToInt32, Transform.GetChild, FeedItemView.SetModel (+1) | 81 |
| 3 | throw | noreturn_call | -1 | None | — | FeedView.CalculateTexturesLoadingAreaBounds, Convert.ToInt32, Transform.GetChild, FeedItemView.SetModel (+1) | 78 |
| 4 (outro) | yield | ret | 4 | 1 | call:0x1b88970 | FeedTextureComponent.OnItemReady, WaitForSeconds..ctor | 2 |
| 4 (outro) | finish | ret | -3 | 0 | — | FeedTextureComponent.OnItemReady, FeedView+<Start>d__16.<>m__Finally1 | 44 |
| 4 (outro) | cut | loop_bound | -3 | None | — | FeedTextureComponent.OnItemReady | 48 |
| 4 (outro) | throw | noreturn_call | -3 | None | — | FeedView+<Start>d__16.<>m__Finally1, FeedTextureComponent.OnItemReady | 42 |

## Outros métodos da máquina

- `.ctor`: igual em todos os estados (ret, estado não constante, chama Object..ctor).
- `IDisposable.Dispose`: depende do estado: -2 → estado inalterado; -1 → estado inalterado; 0 → estado inalterado; 1 → estado inalterado; 2 → estado inalterado; 3 → estado inalterado; 4 → estado inalterado (FeedView+<Start>d__16.<>m__Finally1).
- `<>m__Finally1`: igual em todos os estados (tail_call, estado -1, chama tail:managed:0x29c0b1c).
- `IEnumerator<System.Object>.get_Current`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator.Reset`: igual em todos os estados (noreturn_call, estado inalterado, chama NotSupportedException..ctor).
- `IEnumerator.get_Current`: igual em todos os estados (ret, estado inalterado).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 96 instruções, a caminhada executou 455 (96 delas no censo, 359 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/PazuCore/AF/Feed/FeedView.cs`): campos e deslocamentos iguais aos do dicionário T023.
- Lote 04 anterior: MoveNext no mesmo endereço (sim), mesma janela (sim); desconhecido bloqueante U12 (jump_table): the state dispatch is read from the jump table in libil2cpp.so.

## Desconhecidos

- U1: arestas de exceção não modeladas; landing pads só aparecem quando alcançados por desvio comum
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 73})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote
- U5: caminhos cortados pelo limite de laço (laço dentro do MoveNext) ({"count": 4})
- U6: limite de caminhos atingido; resumo parcial nestes estados ({"states": ["2", "3"]})
- U10: imediatos gravados no deslocamento do estado que nenhum caminho percorrido grava (podem ser gravações em outro objeto) ({"values": [-3]})

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
