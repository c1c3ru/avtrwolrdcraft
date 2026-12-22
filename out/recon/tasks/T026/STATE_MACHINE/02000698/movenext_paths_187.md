# T026/STATE_MACHINE/02000698: transições medidas (#187)

- Máquina `<OnWeatherChangeCoroutine>d__13` de `Game.World.LevelWeatherInteractionHandler` (enumerator_metadata_interface, enumerador, classe).
- Campos: `<>1__state` 0x10, `<>2__current` 0x18, `weatherType` 0x20, `<>4__this` 0x28.
- Estados de partida do MoveNext: -2, -1, 0, 1, 2 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Retorno | `<>2__current` | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---|---|---:|
| -2 | finish | ret | inalterado | 0 | — | — | 1 |
| -1 | finish | ret | inalterado | 0 | — | — | 1 |
| 0 | yield | ret | 1 | 1 | call:0x1b88970 | UnityEvent.Invoke, WaitForSeconds..ctor | 1 |
| 0 | throw | noreturn_call | -1 | None | — | — | 2 |
| 1 | finish | ret | -1 | 0 | — | UnityEvent.Invoke | 3 |
| 1 | throw | noreturn_call | -1 | None | — | — | 1 |
| 2 (outro) | finish | ret | inalterado | 0 | — | — | 1 |

## Outros métodos da máquina

- `.ctor`: igual em todos os estados (ret, estado não constante, chama Object..ctor).
- `IDisposable.Dispose`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator<System.Object>.get_Current`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator.Reset`: igual em todos os estados (noreturn_call, estado inalterado, chama NotSupportedException..ctor).
- `IEnumerator.get_Current`: igual em todos os estados (ret, estado inalterado).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 69 instruções, a caminhada executou 104 (69 delas no censo, 35 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/Game/World/LevelWeatherInteractionHandler.cs`): campos e deslocamentos iguais aos do dicionário T023.
- Lote 02 anterior: MoveNext no mesmo endereço (sim), mesma janela (sim); desconhecido bloqueante U1 (jump_table): the state dispatch is read from the jump table in libil2cpp.so; every bounded switch on other data is read entry by entry from its table (switch_tables).
- Tabela de exceções: FDE 0x1db485c–0x1db49fc (igual à janela), 0 trechos protegidos, 0 de 0 landing pads alcançados.

## Switch em 0x1db48d0 (tabela 0xb5596e, índice `x8`)

| Entrada | Alvo | Campo carregado |
|---:|---|---|
| 0 | 0x1db4984 | `_onClearEndEvent` (0x28) |
| 1 | 0x1db4994 | `_onRainEndEvent` (0x38) |
| 2 | 0x1db48e8 | — |
| 3 | 0x1db48e8 | — |
| 4 | 0x1db48e8 | — |
| 5 | 0x1db48e8 | — |
| 6 | 0x1db48d4 | `_onSnowEndEvent` (0x48) |
| 7 | 0x1db48d4 | `_onSnowEndEvent` (0x48) |
| 8 | 0x1db49a4 | `_onHalloweenEndEvent` (0x58) |

## Switch em 0x1db4970 (tabela 0xb55965, índice `x8`)

| Entrada | Alvo | Campo carregado |
|---:|---|---|
| 0 | 0x1db49b4 | `_onClearStartEvent` (0x20) |
| 1 | 0x1db49c4 | `_onRainStartEvent` (0x30) |
| 2 | 0x1db49ec | — |
| 3 | 0x1db49ec | — |
| 4 | 0x1db49ec | — |
| 5 | 0x1db49ec | — |
| 6 | 0x1db4974 | `_onSnowStartEvent` (0x40) |
| 7 | 0x1db4974 | `_onSnowStartEvent` (0x40) |
| 8 | 0x1db49d4 | `_onHalloweenEndEvent` (0x58) |

## Desconhecidos

- U1: arestas de exceção lidas da tabela do binário, tomadas uma vez por landing pad em cada estado de partida; se cada chamada protegida de fato lança não é provado
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 6})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
