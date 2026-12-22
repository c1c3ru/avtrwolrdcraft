# Notas — T026/STATE_MACHINE/0200103e (sub-lote 18 do lote 4, T026)

Máquina: `<CleanupDemoLobbyAsync>d__9`, typedef 4156, token `0x0200103e`,
dono `PWC.Multiplayer.MPLobby`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.
Esta é uma máquina **async Task** (`IAsyncStateMachine`), não uma coroutine `IEnumerator`:
não há `Current`, `yield`, `Dispose` ou `Reset`; a conclusão é entregue via
`AsyncTaskMethodBuilder.SetResult`/`SetException`.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1268 bytes, SHA `6c1c2e47…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`: **317 instruções** (`0x20cf940..0x20cfe34`), **62 calls, 39 arestas taken strict, 1 RET** (`0x20cfcac`). Cruzamento com o censo: **295/295 endereços alcançáveis, 62/62 calls, 39/39 taken strict, RET idêntico** ao `census.json` (SHA `0d1758a4…`). Janela `0x20cf940..0x20cfe34`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. As 22 instruções a mais no desassembly linear são a tabela de branches `0x20cfd34–0x20cfd8c` (23× `b #0x20cfd90`); só a primeira entrada é alcançável no censo.

2. **Tabela de transições T0–T10** construída sobre esse desassembly:

   - Despacho (T1): `state = [x19+0x0]`; 0 → resume A0 (`0x20cfa50`), outro → entrada (`0x20cf9f8`). Um único await nesta máquina.
   - Entrada (T2): `AuthenticationService.get_Instance` + chamada de interface (`blr x8` em `0x20cfa80`, retorna string — candidato: PlayerId, U2); `_currentLobby` nulo → completa cedo; `String.Equals([lobby+0x58], string)` falso → completa cedo (T6).
   - Delete (T3): `LobbyService.get_Instance` + chamada de interface (`blr x8` em `0x20cfb44`, com o id do lobby — candidato: DeleteLobbyAsync, U2) → Task A0; `GetAwaiter`/`get_IsCompleted`; incompleto → suspende estado 0 (T4).
   - Resume A0 (T5): `GetResult`; aloca array de 5 elementos (`0x1b887cc`, w1=5) com 5 stores e checagem de bounds; `String.Concat` + `Debug.Log`; estado -2 + `SetResult`. `_currentLobby` NÃO é limpo.
   - Exceção (T7): landing pad `0x20cfd90–0x20cfe30`, filtro `w1==1` + type check `0x1b88dac`; caminho `SetException` ou rethrow; a entrada no pad NÃO é provada (U1).
   - Sumidouros (T8/T9): 10 `cbz` → `BL 0x1b88980`; 5 checagens de bounds → `BL 0x1b88988`; efeitos desconhecidos (U1).
   - Epílogo (T10): único `RET` em `0x20cfcac`; `w0` não é setado no epílogo.

3. **Cpp2IL** — `owner.cs` (re-verificado): struct `d__9` nas linhas 6–18 (4 campos: `<>1__state` +0x0, `<>t__builder` +0x8, `<>4__this` +0x20, `<>u__1` +0x28; `MoveNext` linha 13, `SetStateMachine` linha 16); factory `CleanupDemoLobbyAsync` nas linhas 143–144 com `[AsyncStateMachine]`; `MPLobby._currentLobby` linha 130 (+0x20), `_player` linha 131 (+0x28).

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades dos wrappers Start/StopCoroutine como conhecidos-porém-externos; **não se aplicam** a esta máquina Task. O chamador que aguarda o `Task` retornado **não** foi medido (U3).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 295 instr. (censo), 1268 B, 39 taken, 62 calls, 1 RET; 317 instr. lineares | `census.json` + `census.bin` | `0d1758a4…` / `6c1c2e47…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `a8bf8576…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `20ab9eb8…` |
| Wrappers Start/Stop, guards, icalls (não aplicáveis aqui) | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, verificado contra main HEAD 91983211) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-18.json` | `faae0ca2…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Unknowns (resumo)

- **U1** (bloqueante): entrada no landing pad de exceção, tipo filtrado (`w1==1` + `0x1b88dac`) e semântica dos sumidouros `0x1b88980`/`0x1b88988`.
- **U2**: alvos sem metadados — métodos de interface (`blr` em `0x20cfa80`/`0x20cfb44`), tipo do array de 5 elementos, suspend helper `0x24d0f60`, helpers de exceção e classes dos 10 guards do prólogo.
- **U3**: semântica do scheduler Task (timing, contexto de continuação, chamador, cancelamento).
- **U4**: corpos dos callees gerenciados (`get_Instance` ×2, `String.Equals`/`Concat`, `Debug.Log`, `SetResult`/`SetException`, trio `TaskAwaiter`).
- **U5**: regiões de exceção completas e corpos completos (só MoveNext medido, dentro da janela).
- **U6**: internos dos helpers (`0x1b886e8`, `0x1b886fc`, `0x1b88694`, `0x1b8885c`, `0x1b88980`, `0x1b88988`, `0x1b88dac`, `0x1b7ba44`, `0x1b887cc`).
- **U7**: `Dispose`/`Current`/`Reset`/cancelamento — inaplicáveis ou não medidos nesta máquina async.
- **U8**: factory/`.ctor`/`SetStateMachine` além dos stubs .cs; estado inicial -1 presumido, não medido.
- **U9**: dependências T022/T023/T024/T025 (a certificação final depende delas; este trabalho delimitado NÃO espera a conclusão delas).
- **U10**: identidades estáticas (slots dos guards, valores estáticos do array, campos `Lobby` +0x58/+0x30/+0x10, tabela de interface).
- **U11**: cobertura global — este contrato cobre exatamente uma máquina.

## Divergências

- Censo é subconjunto do desassembly (295/317): 22 instruções extras são a tabela de branches `0x20cfd34–0x20cfd8c`, só a primeira entrada alcançável no censo.
- Entrada no landing pad de exceção não provada (só a primeira entrada da tabela tem aresta no censo).
- Campos `Lobby` (+0x58, +0x30, +0x10) não declarados no owner.cs — o tipo `Lobby` é do Unity.Services.Lobbies.
