# T026/STATE_MACHINE/02000274: transições medidas (#187)

- Máquina `<DownloadTexture>d__58` de `PazuCore.Utils` (enumerator_metadata_interface, enumerador, classe).
- Campos: `<>1__state` 0x10, `<>2__current` 0x18, `assign` 0x20, `assignData` 0x28, `uri` 0x30, `<webRequest>5__2` 0x38, `<>7__wrap2` 0x40.
- Estados de partida do MoveNext: -3, -2, -1, 0, 1, 2 (o último é a sonda "outro").

## MoveNext por estado de partida

| Estado | Desfecho | Fim | Estado depois | Retorno | `<>2__current` | Chamadas nomeadas | Caminhos |
|---|---|---|---|---|---|---|---:|
| -3 | finish | ret | inalterado | 0 | — | — | 2 |
| -2 | finish | ret | inalterado | 0 | — | — | 2 |
| -1 | finish | ret | inalterado | 0 | — | — | 2 |
| 0 | yield | ret | 1 | 1 | call:UnityEngine.Networking.UnityWebRequest.SendWebRequest | UnityWebRequestTexture.GetTexture, UnityWebRequest.SendWebRequest | 4 |
| 0 | throw | noreturn_call | -3 | None | — | UnityWebRequestTexture.GetTexture, Utils+<DownloadTexture>d__58.<>m__Finally1 | 12 |
| 0 | finish | ret | -3 | 0 | — | UnityWebRequestTexture.GetTexture | 4 |
| 0 | finish | ret | -1 | 0 | — | Utils.SystemLogError | 2 |
| 1 | finish | ret | -3 | 0 | — | UnityWebRequest.get_result, UnityWebRequestResultExtentionMethods.IsError, Utils+<DownloadTexture>d__58.<>m__Finally1, UnityWebRequest.get_downloadHandler (+8) | 56 |
| 1 | throw | noreturn_call | -3 | None | — | Utils+<DownloadTexture>d__58.<>m__Finally1, UnityWebRequest.get_result, UnityWebRequestResultExtentionMethods.IsError, UnityWebRequest.get_error | 54 |
| 2 (outro) | finish | ret | inalterado | 0 | — | — | 2 |

## Outros métodos da máquina

- `.ctor`: igual em todos os estados (ret, estado não constante, chama Object..ctor).
- `IDisposable.Dispose`: depende do estado: -3 → estado inalterado (Utils+<DownloadTexture>d__58.<>m__Finally1); -2 → estado inalterado; -1 → estado inalterado; 0 → estado inalterado; 1 → estado inalterado (Utils+<DownloadTexture>d__58.<>m__Finally1); 2 → estado inalterado.
- `<>m__Finally1`: igual em todos os estados (unresolved_br, estado -1; loop_bound, estado -1; ret, estado -1).
- `IEnumerator<System.Object>.get_Current`: igual em todos os estados (ret, estado inalterado).
- `IEnumerator.Reset`: igual em todos os estados (noreturn_call, estado inalterado, chama NotSupportedException..ctor).
- `IEnumerator.get_Current`: igual em todos os estados (ret, estado inalterado).

## Conferência

- Censo de fluxo: janela igual, bytes iguais; o censo alcança 307 instruções, a caminhada executou 307 (307 delas no censo, 0 fora dele).
- DiffableCs (`out/cpp2il/DiffableCs/Assembly-CSharp/PazuCore/Utils.cs`): campos e deslocamentos iguais aos do dicionário T023.
- Lote 04 anterior: MoveNext no mesmo endereço (sim); desconhecido bloqueante U5 (jump_table): the state dispatch is read from the jump table in libil2cpp.so.

## Desconhecidos

- U1: arestas de exceção não modeladas; landing pads só aparecem quando alcançados por desvio comum
- U2: condições que dependem de dados além do estado ficam abertas (os dois lados são seguidos) ({"max_open_conditions_on_a_path": 13})
- U3: efeitos dos métodos chamados não foram seguidos
- U4: chamada da fábrica (quem cria e inicia a máquina) não medida neste lote
- U8: chamada indireta BLR no MoveNext (delegate ou despacho virtual)

**evidence_for_review**: corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
