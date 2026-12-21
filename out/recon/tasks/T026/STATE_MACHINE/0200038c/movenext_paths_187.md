# T026/STATE_MACHINE/0200038c: transições medidas (#187)

- Máquina `<UpdateCloudIfNeeded>d__5` de `PazuCore.PazuCloud.ChangeTracking.PazuCloudChangeTrackingManager` (enumerator_metadata_interface, enumerador, classe).
- Campos: `<>1__state` 0x10, `<>2__current` 0x18, `<>4__this` 0x20.
- Estados de partida do MoveNext: -2, -1, 0, 1, 2, 3, 4 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Retorno | `<>2__current` | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---|---|---:|
| -2 | finish | ret | inalterado | 0 | — | — | 2 |
| -1 | finish | ret | inalterado | 0 | — | — | 2 |
| 0 | finish | ret | -1 | 0 | — | — | 2 |
| 0 | yield | ret | 2 | 1 | call:PazuCore.PazuCloud.ChangeTracking.PazuCloudChangeTrackingManager.CheckDeviceInfo | User.CanUseCloud, PazuCloudChangeTrackingManager.CheckDeviceInfo | 4 |
| 0 | throw | noreturn_call | -1 | None | — | User.CanUseCloud | 6 |
| 0 | yield | ret | 1 | 1 | null | User.CanUseCloud | 4 |
| 1 | yield | ret | 2 | 1 | call:PazuCore.PazuCloud.ChangeTracking.PazuCloudChangeTrackingManager.CheckDeviceInfo | User.CanUseCloud, PazuCloudChangeTrackingManager.CheckDeviceInfo | 4 |
| 1 | throw | noreturn_call | -1 | None | — | User.CanUseCloud | 4 |
| 1 | yield | ret | 1 | 1 | null | User.CanUseCloud | 4 |
| 2 | yield | ret | 3 | 1 | call:PazuCore.PazuCloud.ChangeTracking.PazuCloudChangeTrackingManager.CheckDownload | PazuCloudChangeTrackingManager.CheckDownload | 2 |
| 2 | throw | noreturn_call | -1 | None | — | — | 2 |
| 3 | finish | ret | -1 | 0 | — | User.OnCloudSyncedWithClientChanges | 4 |
| 3 | throw | noreturn_call | -1 | None | — | User.OnCloudSyncedWithClientChanges | 4 |
| 4 (outro) | finish | ret | inalterado | 0 | — | — | 2 |

## Outros métodos da máquina

- `.ctor`: igual em todos os estados (ret, estado não constante, chama Object..ctor).
- `IDisposable.Dispose`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator<System.Object>.get_Current`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator.Reset`: igual em todos os estados (noreturn_call, estado inalterado, chama NotSupportedException..ctor).
- `IEnumerator.get_Current`: igual em todos os estados (ret, estado inalterado).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 26 instruções, a caminhada executou 88 (26 delas no censo, 62 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/PazuCore/PazuCloud/ChangeTracking/PazuCloudChangeTrackingManager.cs`): campos e deslocamentos iguais aos do dicionário T023.
- Lote 04 anterior: MoveNext no mesmo endereço (sim), mesma janela (sim).

## Desconhecidos

- U1: arestas de exceção não modeladas; landing pads só aparecem quando alcançados por desvio comum
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 6})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
