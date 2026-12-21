# T026/STATE_MACHINE/0200036d: transições medidas (#187)

- Máquina `<PrepareIntegrityToken>d__42` de `PazuCore.PazuCloud.PazuCloudManager` (enumerator_metadata_interface, enumerador, classe).
- Campos: `<>1__state` 0x10, `<>2__current` 0x18, `onFinish` 0x20, `<>4__this` 0x28, `<integrityTokenProviderOperation>5__2` 0x30, `<integrityTokenProvider>5__3` 0x38, `<integrityTokenOperation>5__4` 0x40.
- Estados de partida do MoveNext: -2, -1, 0, 1, 2, 3, 4, 5 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Retorno | `<>2__current` | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---|---|---:|
| -2 | finish | ret | inalterado | 0 | — | — | 2 |
| -1 | finish | ret | inalterado | 0 | — | — | 2 |
| 0 | finish | ret | -1 | 0 | — | Utils.get_IsEditor, Utils.SystemLog, BLR (indirect) | 4 |
| 0 | yield | ret | 1 | 1 | value | Utils.get_IsEditor, StandardIntegrityManager..ctor, PrepareIntegrityTokenRequest..ctor, StandardIntegrityManager.PrepareIntegrityToken | 2 |
| 0 | throw | noreturn_call | -1 | None | — | Utils.get_IsEditor, StandardIntegrityManager..ctor, PrepareIntegrityTokenRequest..ctor | 2 |
| 1 | yield | ret | 2 | 1 | call:0x1b88970 | WaitUntil..ctor | 12 |
| 1 | finish | ret | -1 | 0 | — | Enum.ToString, String.Concat, Debug.LogError, BLR (indirect) | 8 |
| 1 | throw | noreturn_call | -1 | None | — | Enum.ToString, String.Concat, Debug.LogError | 6 |
| 2 | yield | ret | 3 | 1 | call:0x1b88970 | WaitUntil..ctor | 12 |
| 3 | yield | ret | 4 | 1 | value | User.GetDeviceToken, PazuCloudManager.CalculateSHA256, StandardIntegrityTokenRequest..ctor, StandardIntegrityTokenProvider.Request | 4 |
| 3 | throw | noreturn_call | -1 | None | — | User.GetDeviceToken, PazuCloudManager.CalculateSHA256, StandardIntegrityTokenRequest..ctor | 4 |
| 4 | finish | ret | -1 | 0 | — | Enum.ToString, String.Concat, Debug.LogError, BLR (indirect) | 12 |
| 4 | throw | noreturn_call | -1 | None | — | Enum.ToString, String.Concat, Debug.LogError | 10 |
| 5 (outro) | finish | ret | inalterado | 0 | — | — | 2 |

## Outros métodos da máquina

- `.ctor`: igual em todos os estados (ret, estado não constante, chama Object..ctor).
- `IDisposable.Dispose`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator<System.Object>.get_Current`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator.Reset`: igual em todos os estados (noreturn_call, estado inalterado, chama NotSupportedException..ctor).
- `IEnumerator.get_Current`: igual em todos os estados (ret, estado inalterado).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 80 instruções, a caminhada executou 327 (80 delas no censo, 247 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/PazuCore/PazuCloud/PazuCloudManager.cs`): campos e deslocamentos iguais aos do dicionário T023.
- Lote 04 anterior: MoveNext no mesmo endereço (sim).

## Desconhecidos

- U1: arestas de exceção não modeladas; landing pads só aparecem quando alcançados por desvio comum
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 6})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote
- U8: chamada indireta BLR no MoveNext (delegate ou despacho virtual)

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
