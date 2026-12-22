# T026/STATE_MACHINE/02000028: transições medidas (#187)

- Máquina `<ThrowDogBall>d__11` de `LevelCADogBallHandler` (enumerator_metadata_interface, enumerador, classe).
- Campos: `<>1__state` 0x10, `<>2__current` 0x18, `<>4__this` 0x20.
- Estados de partida do MoveNext: -2, -1, 0, 1 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Retorno | `<>2__current` | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---|---|---:|
| -2 | finish | ret | inalterado | 0 | — | — | 2 |
| -1 | finish | ret | inalterado | 0 | — | — | 2 |
| 0 | finish | ret | -1 | 0 | — | Object..ctor, Object.op_Equality, LevelAnimal.ReturnToIdleAnimation, BLR (indirect) (+11) | 3 |
| 0 | throw | noreturn_call | -1 | None | — | Object..ctor, Object.op_Equality, LevelAnimal.ReturnToIdleAnimation, BLR (indirect) (+10) | 15 |
| 1 (outro) | finish | ret | inalterado | 0 | — | — | 2 |

## Outros métodos da máquina

- `.ctor`: igual em todos os estados (ret, estado não constante, chama Object..ctor).
- `IDisposable.Dispose`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator<System.Object>.get_Current`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator.Reset`: igual em todos os estados (noreturn_call, estado inalterado, chama NotSupportedException..ctor).
- `IEnumerator.get_Current`: igual em todos os estados (ret, estado inalterado).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 248 instruções, a caminhada executou 248 (248 delas no censo, 0 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/LevelCADogBallHandler.cs`): campos e deslocamentos iguais aos do dicionário T023.
- Tabela de exceções: FDE 0x1c57330–0x1c57710 (igual à janela), 0 trechos protegidos, 0 de 0 landing pads alcançados.

## Desconhecidos

- U1: arestas de exceção lidas da tabela do binário, tomadas uma vez por landing pad em cada estado de partida; se cada chamada protegida de fato lança não é provado
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 21})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote
- U8: chamada indireta BLR no MoveNext (delegate ou despacho virtual)

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
