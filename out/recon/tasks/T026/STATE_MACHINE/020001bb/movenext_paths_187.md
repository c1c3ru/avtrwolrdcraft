# T026/STATE_MACHINE/020001bb: transições medidas (#187)

- Máquina `<Start>d__15` de `PazuCore.HomeLayout` (enumerator_metadata_interface, enumerador, classe).
- Campos: `<>1__state` 0x10, `<>2__current` 0x18, `<>4__this` 0x20, `<safeTimer>5__2` 0x28.
- Estados de partida do MoveNext: -2, -1, 0, 1, 2, 3, 4 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Retorno | `<>2__current` | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---|---|---:|
| -2 | finish | ret | inalterado | 0 | — | — | 2 |
| -1 | finish | ret | inalterado | 0 | — | — | 2 |
| 0 | yield | ret | 1 | 1 | null | Utils.get_IsEditor, Object.op_Equality, SceneManager.LoadScene | 8 |
| 0 | yield | ret | 2 | 1 | call:0x1b88970 | Utils.get_IsEditor, WaitWhile..ctor, Object.op_Equality | 36 |
| 0 | finish | ret | -1 | 0 | — | Utils.get_IsEditor, Object.op_Equality | 48 |
| 0 | throw | noreturn_call | -1 | None | — | Utils.get_IsEditor, Object.op_Equality | 102 |
| 0 | yield | ret | 3 | 1 | null | Utils.get_IsEditor, Object.op_Equality | 12 |
| 1 | yield | ret | 2 | 1 | call:0x1b88970 | SceneManager.UnloadSceneAsync, WaitWhile..ctor | 24 |
| 1 | finish | ret | -1 | 0 | — | SceneManager.UnloadSceneAsync | 32 |
| 1 | throw | noreturn_call | -1 | None | — | SceneManager.UnloadSceneAsync | 68 |
| 1 | yield | ret | 3 | 1 | null | SceneManager.UnloadSceneAsync | 8 |
| 2 | finish | ret | -1 | 0 | — | — | 16 |
| 2 | throw | noreturn_call | -1 | None | — | — | 32 |
| 2 | yield | ret | 3 | 1 | null | — | 4 |
| 3 | finish | ret | -1 | 0 | — | Time.get_deltaTime, Utils.SystemLogError | 12 |
| 3 | throw | noreturn_call | -1 | None | — | Time.get_deltaTime, Utils.SystemLogError | 22 |
| 3 | yield | ret | 3 | 1 | null | Time.get_deltaTime | 4 |
| 4 (outro) | finish | ret | inalterado | 0 | — | — | 2 |

## Outros métodos da máquina

- `.ctor`: igual em todos os estados (ret, estado não constante, chama Object..ctor).
- `IDisposable.Dispose`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator<System.Object>.get_Current`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator.Reset`: igual em todos os estados (noreturn_call, estado inalterado, chama NotSupportedException..ctor).
- `IEnumerator.get_Current`: igual em todos os estados (ret, estado inalterado).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 61 instruções, a caminhada executou 251 (61 delas no censo, 190 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/PazuCore/HomeLayout.cs`): campos e deslocamentos iguais aos do dicionário T023.
- Lote 04 anterior: MoveNext no mesmo endereço (sim), mesma janela (sim); desconhecido bloqueante U13 (jump_table): the state dispatch is read from the jump table in libil2cpp.so.

## Desconhecidos

- U1: arestas de exceção não modeladas; landing pads só aparecem quando alcançados por desvio comum
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 14})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
