# T026/STATE_MACHINE/02000574: transições medidas (#187)

- Máquina `<LevelUpCoroutine>d__31` de `BWYW.BWYWSkillLevelProgressBarManager` (enumerator_metadata_interface, enumerador, classe).
- Campos: `<>1__state` 0x10, `<>2__current` 0x18, `<>4__this` 0x20, `OnComplete` 0x28, `<position>5__2` 0x30.
- Estados de partida do MoveNext: -2, -1, 0, 1, 2, 3, 4, 5, 6, 7 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Retorno | `<>2__current` | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---|---|---:|
| -2 | finish | ret | inalterado | 0 | — | — | 2 |
| -1 | finish | ret | inalterado | 0 | — | — | 2 |
| 0 | yield | ret | 1 | 1 | call:0x1b88970 | Component.get_transform, Transform.get_position, Component.get_gameObject, Transform.get_localScale (+4) | 1 |
| 0 | throw | noreturn_call | -1 | None | — | Component.get_transform, Transform.get_position, Component.get_gameObject, Transform.get_localScale (+3) | 6 |
| 1 | yield | ret | 2 | 1 | call:0x1b88970 | BWYWSkillLevelProgressBarManager.AnimateProgress, DeliveryProgressBar.ShowProgress, WaitForSeconds..ctor | 1 |
| 1 | throw | noreturn_call | -1 | None | — | BWYWSkillLevelProgressBarManager.AnimateProgress | 3 |
| 2 | yield | ret | 3 | 1 | call:0x1b88970 | Component.get_gameObject, GameObject.SetActive, DeliveryProgressBar.ShowProgress, WaitForSeconds..ctor | 1 |
| 2 | throw | noreturn_call | -1 | None | — | Component.get_gameObject, GameObject.SetActive | 5 |
| 3 | yield | ret | 4 | 1 | call:0x1b88970 | BWYWUtils.IsSkillOneDayBeforeLastDay, BWYWSkillLevel.IncrementLevel, WaitForSeconds..ctor | 1 |
| 3 | throw | noreturn_call | -1 | None | — | BWYWUtils.IsSkillOneDayBeforeLastDay, GameObject.get_gameObject, GameObject.SetActive, BWYWSkillLevelProgressBarManager.AnimateProgress (+5) | 7 |
| 3 | yield | ret | 5 | 1 | call:0x1b88970 | BWYWUtils.IsSkillOneDayBeforeLastDay, GameObject.get_gameObject, GameObject.SetActive, BWYWSkillLevelProgressBarManager.AnimateProgress (+7) | 1 |
| 4 | yield | ret | 5 | 1 | call:0x1b88970 | BWYWUtils.IsSkillOneDayBeforeLastDay, GameObject.get_gameObject, GameObject.SetActive, BWYWSkillLevelProgressBarManager.AnimateProgress (+7) | 1 |
| 4 | throw | noreturn_call | -1 | None | — | BWYWUtils.IsSkillOneDayBeforeLastDay, GameObject.get_gameObject, GameObject.SetActive, BWYWSkillLevelProgressBarManager.AnimateProgress (+5) | 7 |
| 5 | yield | ret | 6 | 1 | call:0x1b88970 | Component.get_gameObject, Component.get_transform, Transform.get_localScale, LeanTween.scale (+2) | 1 |
| 5 | throw | noreturn_call | -1 | None | — | Component.get_gameObject, Component.get_transform | 3 |
| 6 | finish | ret | -1 | 0 | — | BLR (indirect) | 1 |
| 6 | throw | noreturn_call | -1 | None | — | — | 2 |
| 7 (outro) | finish | ret | inalterado | 0 | — | — | 2 |

## Outros métodos da máquina

- `.ctor`: igual em todos os estados (ret, estado não constante, chama Object..ctor).
- `IDisposable.Dispose`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator<System.Object>.get_Current`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator.Reset`: igual em todos os estados (noreturn_call, estado inalterado, chama NotSupportedException..ctor).
- `IEnumerator.get_Current`: igual em todos os estados (ret, estado inalterado).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 38 instruções, a caminhada executou 363 (38 delas no censo, 325 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/BWYW/BWYWSkillLevelProgressBarManager.cs`): campos e deslocamentos iguais aos do dicionário T023.
- Lote 03 anterior: MoveNext no mesmo endereço (sim), mesma janela (sim).
- Tabela de exceções: FDE 0x1d5ee78–0x1d5f424 (igual à janela), 0 trechos protegidos, 0 de 0 landing pads alcançados.

## Desconhecidos

- U1: arestas de exceção lidas da tabela do binário, tomadas uma vez por landing pad em cada estado de partida; se cada chamada protegida de fato lança não é provado
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 14})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote
- U8: chamada indireta BLR no MoveNext (delegate ou despacho virtual)

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
