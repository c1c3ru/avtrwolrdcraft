# T026/STATE_MACHINE/02000539: transições medidas (#187)

- Máquina `<WaitUntilStoreReady>d__0` de `StarsPass.StarsPassStoreReady` (enumerator_metadata_interface, enumerador, classe).
- Campos: `<>1__state` 0x10, `<>2__current` 0x18, `forceRefresh` 0x20.
- Estados de partida do MoveNext: -2, -1, 0, 1, 2, 3 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Retorno | `<>2__current` | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---|---|---:|
| -2 | finish | ret | inalterado | 0 | — | — | 1 |
| -1 | finish | ret | inalterado | 0 | — | — | 1 |
| 0 | finish | ret | -1 | 0 | — | Utils.get_IsEditor, StoreManager.InvalidateCurrentData, StoreManager.IsDataReady, StoreManager.GetStoreData | 2 |
| 0 | yield | ret | 2 | 1 | null | Utils.get_IsEditor, StoreManager.InvalidateCurrentData, StoreManager.IsDataReady, StoreManager.GetStoreData | 1 |
| 0 | throw | noreturn_call | -1 | None | — | Utils.get_IsEditor, StoreManager.InvalidateCurrentData, StoreManager.IsDataReady, StoreManager.GetStoreData | 2 |
| 0 | yield | ret | 1 | 1 | null | Utils.get_IsEditor, Object.op_Equality | 1 |
| 1 | yield | ret | 1 | 1 | null | Object.op_Equality | 1 |
| 1 | finish | ret | -1 | 0 | — | Object.op_Equality, StoreManager.InvalidateCurrentData, StoreManager.IsDataReady, StoreManager.GetStoreData | 2 |
| 1 | yield | ret | 2 | 1 | null | Object.op_Equality, StoreManager.InvalidateCurrentData, StoreManager.IsDataReady, StoreManager.GetStoreData | 1 |
| 1 | throw | noreturn_call | -1 | None | — | Object.op_Equality, StoreManager.InvalidateCurrentData, StoreManager.IsDataReady, StoreManager.GetStoreData | 2 |
| 2 | finish | ret | -1 | 0 | — | StoreManager.IsDataReady | 1 |
| 2 | yield | ret | 2 | 1 | null | StoreManager.IsDataReady | 1 |
| 2 | throw | noreturn_call | -1 | None | — | — | 2 |
| 3 (outro) | finish | ret | inalterado | 0 | — | — | 1 |

## Outros métodos da máquina

- `.ctor`: igual em todos os estados (ret, estado não constante, chama Object..ctor).
- `IDisposable.Dispose`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator<System.Object>.get_Current`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator.Reset`: igual em todos os estados (noreturn_call, estado inalterado, chama NotSupportedException..ctor).
- `IEnumerator.get_Current`: igual em todos os estados (ret, estado inalterado).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 139 instruções, a caminhada executou 139 (139 delas no censo, 0 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/StarsPass/StarsPassStoreReady.cs`): campos e deslocamentos iguais aos do dicionário T023.
- Lote 03 anterior: MoveNext no mesmo endereço (sim), mesma janela (sim).
- Tabela de exceções: FDE 0x1d4e0ac–0x1d4e2d8 (igual à janela), 0 trechos protegidos, 0 de 0 landing pads alcançados.

## Desconhecidos

- U1: arestas de exceção lidas da tabela do binário, tomadas uma vez por landing pad em cada estado de partida; se cada chamada protegida de fato lança não é provado
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 17})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
