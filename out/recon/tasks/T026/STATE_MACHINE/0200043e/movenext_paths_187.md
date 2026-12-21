# T026/STATE_MACHINE/0200043e: transições medidas (#187)

- Máquina `<PlayAnimation>d__8` de `PazuCore.AF.ActionBar.RateUsButton` (enumerator_metadata_interface, enumerador, classe).
- Campos: `<>1__state` 0x10, `<>2__current` 0x18, `<>4__this` 0x20.
- Estados de partida do MoveNext: -2, -1, 0, 1, 2, 3, 4 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Retorno | `<>2__current` | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---|---|---:|
| -2 | finish | ret | inalterado | 0 | — | — | 2 |
| -1 | finish | ret | inalterado | 0 | — | — | 2 |
| 0 | yield | ret | 1 | 1 | call:0x1b88970 | WaitForSeconds..ctor | 2 |
| 1 | yield | ret | 2 | 1 | call:0x1b88970 | Transform.get_localPosition, Transform.set_localPosition, Component.get_gameObject, iTween.Hash (+2) | 32 |
| 1 | throw | noreturn_call | -1 | None | — | Transform.get_localPosition, Transform.set_localPosition, Component.get_gameObject | 78 |
| 2 | yield | ret | 3 | 1 | call:0x1b88970 | Component.get_gameObject, Action..ctor, iTween.Hash, iTween.ScaleTo (+1) | 79 |
| 2 | throw | noreturn_call | -1 | None | — | Component.get_gameObject, Action..ctor | 177 |
| 3 | yield | ret | 2 | 1 | call:0x1b88970 | Transform.get_localPosition, Transform.set_localPosition, Component.get_gameObject, iTween.Hash (+2) | 32 |
| 3 | throw | noreturn_call | -1 | None | — | Transform.get_localPosition, Transform.set_localPosition, Component.get_gameObject | 78 |
| 4 (outro) | finish | ret | inalterado | 0 | — | — | 2 |

## Outros métodos da máquina

- `.ctor`: igual em todos os estados (ret, estado não constante, chama Object..ctor).
- `IDisposable.Dispose`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator<System.Object>.get_Current`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator.Reset`: igual em todos os estados (noreturn_call, estado inalterado, chama NotSupportedException..ctor).
- `IEnumerator.get_Current`: igual em todos os estados (ret, estado inalterado).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 72 instruções, a caminhada executou 468 (72 delas no censo, 396 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/PazuCore/AF/ActionBar/RateUsButton.cs`): campos e deslocamentos iguais aos do dicionário T023.
- Lote 04 anterior: MoveNext no mesmo endereço (sim), mesma janela (sim); desconhecido bloqueante U12 (jump_table): the state dispatch is read from the jump table in libil2cpp.so.

## Desconhecidos

- U1: arestas de exceção não modeladas; landing pads só aparecem quando alcançados por desvio comum
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 26})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote
- U6: limite de caminhos atingido; resumo parcial nestes estados ({"states": ["2"]})
- U10: imediatos gravados no deslocamento do estado que nenhum caminho percorrido grava (podem ser gravações em outro objeto) ({"values": [1124204544]})

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
