# T026/STATE_MACHINE/02000483: transições medidas (#187)

- Máquina `<GetProductInfo>d__5` de `PazuCore.PazuCoreAddressables.AFC.AFCPriceText` (enumerator_metadata_interface, enumerador, classe).
- Campos: `<>1__state` 0x10, `<>2__current` 0x18, `<>4__this` 0x20, `<productName>5__2` 0x28, `<originalLocalizedText>5__3` 0x30, `<loadingString>5__4` 0x38, `<counter>5__5` 0x40, `<showLoadingDots>5__6` 0x44, `<waitForPrice>5__7` 0x48.
- Estados de partida do MoveNext: -2, -1, 0, 1, 2, 3 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Retorno | `<>2__current` | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---|---|---:|
| -2 | finish | ret | inalterado | 0 | — | — | 2 |
| -1 | finish | ret | inalterado | 0 | — | — | 2 |
| 0 | finish | ret | -1 | 0 | — | User.IsFreeTrialAvailable, Purchaser.GetIOSSubscriptionProductName, Utils.get_IsEditor, Object.op_Equality (+11) | 88 |
| 0 | throw | noreturn_call | -1 | None | — | User.IsFreeTrialAvailable, Purchaser.GetIOSSubscriptionProductName, Utils.get_IsEditor, Object.op_Equality (+11) | 160 |
| 0 | yield | ret | 1 | 1 | value | User.IsFreeTrialAvailable, Purchaser.GetIOSSubscriptionProductName, Utils.get_IsEditor, Purchaser.GetProductLocalPrice (+6) | 4 |
| 0 | yield | ret | 2 | 1 | value | User.IsFreeTrialAvailable, Purchaser.GetIOSSubscriptionProductName, Utils.get_IsEditor, Purchaser.GetProductLocalPrice (+6) | 4 |
| 1 | cut | unresolved_br | -1 | None | — | — | 2 |
| 1 | yield | ret | 1 | 1 | value | Object.op_Equality, Purchaser.GetProductLocalPrice, String.IsNullOrWhiteSpace, String.Replace (+1) | 6 |
| 1 | throw | noreturn_call | -1 | None | — | Object.op_Equality, Purchaser.GetProductLocalPrice, String.IsNullOrWhiteSpace, PlayerPrefs.SetString (+5) | 157 |
| 1 | yield | ret | 2 | 1 | value | Object.op_Equality, Purchaser.GetProductLocalPrice, String.IsNullOrWhiteSpace | 6 |
| 1 | finish | ret | -1 | 0 | — | Object.op_Equality, Purchaser.GetProductLocalPrice, String.IsNullOrWhiteSpace, PlayerPrefs.SetString (+5) | 85 |
| 2 | yield | ret | 1 | 1 | value | Object.op_Equality, Purchaser.GetProductLocalPrice, String.IsNullOrWhiteSpace, String.Replace (+1) | 6 |
| 2 | throw | noreturn_call | -1 | None | — | Object.op_Equality, Purchaser.GetProductLocalPrice, String.IsNullOrWhiteSpace, PlayerPrefs.SetString (+5) | 159 |
| 2 | yield | ret | 2 | 1 | value | Object.op_Equality, Purchaser.GetProductLocalPrice, String.IsNullOrWhiteSpace | 6 |
| 2 | finish | ret | -1 | 0 | — | Object.op_Equality, Purchaser.GetProductLocalPrice, String.IsNullOrWhiteSpace, PlayerPrefs.SetString (+5) | 85 |
| 3 (outro) | finish | ret | inalterado | 0 | — | — | 2 |

## Outros métodos da máquina

- `.ctor`: igual em todos os estados (ret, estado não constante, chama Object..ctor).
- `IDisposable.Dispose`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator<System.Object>.get_Current`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator.Reset`: igual em todos os estados (noreturn_call, estado inalterado, chama NotSupportedException..ctor).
- `IEnumerator.get_Current`: igual em todos os estados (ret, estado inalterado).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 378 instruções, a caminhada executou 378 (378 delas no censo, 0 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/PazuCore/PazuCoreAddressables/AFC/AFCPriceText.cs`): campos e deslocamentos iguais aos do dicionário T023.
- Lote 04 anterior: MoveNext no mesmo endereço (sim), mesma janela (sim); desconhecido bloqueante U1 (jump_table): the state dispatch is read from the jump table in libil2cpp.so; a BR indexed by data other than the state stays unresolved (U7).

## Desconhecidos

- U1: arestas de exceção não modeladas; landing pads só aparecem quando alcançados por desvio comum
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 18})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote
- U6: limite de caminhos atingido; resumo parcial nestes estados ({"states": ["0", "1", "2"]})
- U7: desvio indireto BR sem alvo resolvido ({"count": 1})
- U8: chamada indireta BLR no MoveNext (delegate ou despacho virtual)

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
