# T026/STATE_MACHINE/0200056f: transições medidas (#187)

- Máquina `<Init>d__67` de `BWYW.BWYWMenuManager` (enumerator_metadata_interface, enumerador, classe).
- Campos: `<>1__state` 0x10, `<>2__current` 0x18, `<>4__this` 0x20.
- Estados de partida do MoveNext: -2, -1, 0, 1, 2, 3, 4 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Retorno | `<>2__current` | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---|---|---:|
| -2 | finish | ret | inalterado | 0 | — | — | 2 |
| -1 | finish | ret | inalterado | 0 | — | — | 2 |
| 0 | yield | ret | 1 | 1 | null | Utils.get_IsEditor, Object.op_Equality, SceneManager.LoadScene | 1 |
| 0 | yield | ret | 2 | 1 | null | Utils.get_IsEditor, User.CanUseCloud, Object.op_Equality | 2 |
| 0 | finish | ret | -1 | 0 | — | Utils.get_IsEditor, Object.op_Equality, User.CanUseCloud, KeychainManager.IsReady (+16) | 2 |
| 0 | throw | noreturn_call | -1 | None | — | Utils.get_IsEditor, User.CanUseCloud, KeychainManager.IsReady, Object.op_Equality (+11) | 19 |
| 0 | yield | ret | 3 | 1 | null | Utils.get_IsEditor, User.CanUseCloud, KeychainManager.IsReady, Object.op_Equality | 2 |
| 1 | yield | ret | 2 | 1 | null | User.CanUseCloud | 1 |
| 1 | finish | ret | -1 | 0 | — | User.CanUseCloud, KeychainManager.IsReady, SoundManager.GetCurrentClipPlayingName, String.op_Inequality (+14) | 2 |
| 1 | throw | noreturn_call | -1 | None | — | User.CanUseCloud, KeychainManager.IsReady, SoundManager.GetCurrentClipPlayingName, String.op_Inequality (+9) | 18 |
| 1 | yield | ret | 3 | 1 | null | User.CanUseCloud, KeychainManager.IsReady | 1 |
| 2 | yield | ret | 2 | 1 | null | User.CanUseCloud | 1 |
| 2 | finish | ret | -1 | 0 | — | User.CanUseCloud, KeychainManager.IsReady, SoundManager.GetCurrentClipPlayingName, String.op_Inequality (+14) | 2 |
| 2 | throw | noreturn_call | -1 | None | — | User.CanUseCloud, KeychainManager.IsReady, SoundManager.GetCurrentClipPlayingName, String.op_Inequality (+9) | 18 |
| 2 | yield | ret | 3 | 1 | null | User.CanUseCloud, KeychainManager.IsReady | 1 |
| 3 | finish | ret | -1 | 0 | — | KeychainManager.IsReady, SoundManager.GetCurrentClipPlayingName, String.op_Inequality, SoundManager.Play (+13) | 2 |
| 3 | throw | noreturn_call | -1 | None | — | KeychainManager.IsReady, SoundManager.GetCurrentClipPlayingName, String.op_Inequality, SoundManager.Play (+8) | 18 |
| 3 | yield | ret | 3 | 1 | null | KeychainManager.IsReady | 1 |
| 4 (outro) | finish | ret | inalterado | 0 | — | — | 2 |

## Outros métodos da máquina

- `.ctor`: igual em todos os estados (ret, estado não constante, chama Object..ctor).
- `IDisposable.Dispose`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator<System.Object>.get_Current`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator.Reset`: igual em todos os estados (noreturn_call, estado inalterado, chama NotSupportedException..ctor).
- `IEnumerator.get_Current`: igual em todos os estados (ret, estado inalterado).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 73 instruções, a caminhada executou 350 (73 delas no censo, 277 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/BWYW/BWYWMenuManager.cs`): campos e deslocamentos iguais aos do dicionário T023.
- Lote 03 anterior: MoveNext no mesmo endereço (sim), mesma janela (sim).
- Tabela de exceções: FDE 0x1d5df40–0x1d5e4b8 (igual à janela), 0 trechos protegidos, 0 de 0 landing pads alcançados.

## Desconhecidos

- U1: arestas de exceção lidas da tabela do binário, tomadas uma vez por landing pad em cada estado de partida; se cada chamada protegida de fato lança não é provado
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 35})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
