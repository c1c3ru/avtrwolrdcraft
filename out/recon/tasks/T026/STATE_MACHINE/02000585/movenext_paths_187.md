# T026/STATE_MACHINE/02000585: transições medidas (#187)

- Máquina `<AnimateCoroutine>d__8` de `BWYW.BWYWSkillLevel` (enumerator_metadata_interface, enumerador, classe).
- Campos: `<>1__state` 0x10, `<>2__current` 0x18, `<>4__this` 0x20, `isIncrement` 0x28, `onLevelIncremented` 0x30, `<levelText>5__2` 0x38, `<startScale>5__3` 0x3c, `<startZRotation>5__4` 0x48.
- Estados de partida do MoveNext: -2, -1, 0, 1, 2 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Retorno | `<>2__current` | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---|---|---:|
| -2 | finish | ret | inalterado | 0 | — | — | 1 |
| -1 | finish | ret | inalterado | 0 | — | — | 1 |
| 0 | yield | ret | 1 | 1 | call:0x1b88970 | Object.op_Equality, BLR (indirect), Int32.TryParse, GameObject.get_transform (+6) | 1 |
| 0 | throw | noreturn_call | -1 | None | — | Object.op_Equality, BLR (indirect), Int32.TryParse, GameObject.get_transform (+4) | 5 |
| 0 | finish | ret | -1 | 0 | — | Object.op_Equality, BLR (indirect), Int32.TryParse | 1 |
| 1 | finish | ret | -1 | 0 | — | Int32.ToString, BLR (indirect), UnityEvent.Invoke, GameObject.get_gameObject (+2) | 2 |
| 1 | throw | noreturn_call | -1 | None | — | Int32.ToString, BLR (indirect), UnityEvent.Invoke, GameObject.get_gameObject (+1) | 4 |
| 2 (outro) | finish | ret | inalterado | 0 | — | — | 1 |

## Outros métodos da máquina

- `.ctor`: igual em todos os estados (ret, estado não constante, chama Object..ctor).
- `IDisposable.Dispose`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator<System.Object>.get_Current`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator.Reset`: igual em todos os estados (noreturn_call, estado inalterado, chama NotSupportedException..ctor).
- `IEnumerator.get_Current`: igual em todos os estados (ret, estado inalterado).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 213 instruções, a caminhada executou 213 (213 delas no censo, 0 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/BWYW/BWYWSkillLevel.cs`): campos e deslocamentos iguais aos do dicionário T023.
- Lote 03 anterior: MoveNext no mesmo endereço (sim), mesma janela (sim).
- Tabela de exceções: FDE 0x1d65b78–0x1d65ecc (igual à janela), 0 trechos protegidos, 0 de 0 landing pads alcançados.

## Desconhecidos

- U1: arestas de exceção lidas da tabela do binário, tomadas uma vez por landing pad em cada estado de partida; se cada chamada protegida de fato lança não é provado
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 17})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote
- U8: chamada indireta BLR no MoveNext (delegate ou despacho virtual)

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
