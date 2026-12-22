# Notas — T026/STATE_MACHINE/02001040 (sub-lote 18 do lote 4, T026)

Máquina: `<CreateLobby>d__11`, typedef 4158, token `0x02001040`,
dono `PWC.Multiplayer.MPLobby`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.
Esta é uma máquina **async void** (`IAsyncStateMachine` com `AsyncVoidMethodBuilder`),
não uma coroutine `IEnumerator` nem uma máquina Task: não há `Current`, `yield`,
`Dispose`, `Reset` nem `Task` para aguardar; a conclusão é entregue via
`AsyncVoidMethodBuilder.SetResult`/`SetException`.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1224 bytes, SHA `a9564d32…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`: **306 instruções** (`0x20d0224..0x20d06ec`), **61 calls, 28 arestas taken strict, 1 RET** (`0x20d05d0`). Cruzamento com o censo: **285/285 endereços alcançáveis, 61/61 calls, 28/28 taken strict, RET idêntico** ao `census.json` (SHA `6e516ec8…`). Janela `0x20d0224..0x20d06ec`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. As 21 instruções a mais no desassembly linear são a tabela de branches `0x20d0608–0x20d065c` (22 entradas de `b #0x20d0660`); só a primeira entrada é alcançável no censo.

2. **Tabela de transições T0–T8** construída sobre esse desassembly:

   - Despacho (T1): `state = [x19+0x0]`; 0 → resume A0 (`0x20d03dc`), outro → entrada (`0x20d02fc`). Um único await nesta máquina.
   - Entrada (T2): `LobbyService.get_Instance`; constrói `CreateLobbyOptions` (lobbyData → +0x30, `isPrivate` convertido por `0x2e58b9c` → +0x10, `_player` → +0x28); chamada de interface (`blr x8` em `0x20d0414`, com lobbyName/maxPlayers/options — candidato: CreateLobbyAsync, U2) → `Task<Lobby>` A0; incompleto → suspende estado 0 (T3).
   - Resume A0 (T4): `GetResult` → Lobby criado; gravado em `_currentLobby` (+0x20); array de 5 elementos + `String.Concat` + `Debug.Log` (mesmo formato de 0200103e; só o estático do elemento 0 difere); estado -2 + `SetResult`.
   - Exceção (T5): landing pad `0x20d0660–0x20d06e8`, filtro `w1==1` + type check `0x1b88dac`; caminho `SetException` ou rethrow; a entrada no pad NÃO é provada (U1).
   - Sumidouros (T6/T7): 8 `cbz` → `BL 0x1b88980`; 5 checagens de bounds → `BL 0x1b88988`; efeitos desconhecidos (U1).
   - Epílogo (T8): único `RET` em `0x20d05d0`; `w0` não é setado no epílogo.

3. **Cpp2IL** — `owner.cs` (re-verificado): struct `d__11` nas linhas 36–52 (8 campos: `<>1__state` +0x0, `<>t__builder` +0x8 (`AsyncVoidMethodBuilder`), `lobbyName` +0x28, `maxPlayers` +0x30, `lobbyData` +0x38, `isPrivate` +0x40, `<>4__this` +0x48, `<>u__1` +0x50 (`TaskAwaiter<Lobby>`); `MoveNext` linha 47, `SetStateMachine` linha 50); factory `CreateLobby` nas linhas 149–150 com `[AsyncStateMachine]`; `MPLobby._currentLobby` linha 130 (+0x20), `_player` linha 131 (+0x28).

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades dos wrappers Start/StopCoroutine como conhecidos-porém-externos; **não se aplicam** a esta máquina async void. O chamador de `CreateLobby` **não** foi medido (U3).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 285 instr. (censo), 1224 B, 28 taken, 61 calls, 1 RET; 306 instr. lineares | `census.json` + `census.bin` | `6e516ec8…` / `a9564d32…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `6887272c…` (capstone 5.0.7) |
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
- **U2**: alvos sem metadados — método de interface (`blr` em `0x20d0414`), helpers de `Task<Lobby>`, conversor de `isPrivate` `0x2e58b9c`, suspend helper `0x24de59c`, helpers de exceção e classes dos 13 guards do prólogo.
- **U3**: semântica do scheduler async void (sem Task para observar; timing, contexto, chamador, destruição do host).
- **U4**: corpos dos callees gerenciados (`get_Instance`, `CreateLobbyOptions..ctor`, `String.Concat`, `Debug.Log`, `SetResult`/`SetException`, trio de awaiter).
- **U5**: regiões de exceção completas e corpos completos (só MoveNext medido, dentro da janela).
- **U6**: internos dos helpers (`0x1b886e8`, `0x1b886fc`, `0x1b88694`, `0x1b8885c`, `0x1b88980`, `0x1b88988`, `0x1b88dac`, `0x1b7ba44`, `0x1b88970`, `0x1b887cc`).
- **U7**: `Dispose`/`Current`/`Reset`/cancelamento — inaplicáveis ou não medidos nesta máquina async void.
- **U8**: factory/`.ctor`/`SetStateMachine` além dos stubs .cs; estado inicial -1 presumido, não medido.
- **U9**: dependências T022/T023/T024/T025 (a certificação final depende delas; este trabalho delimitado NÃO espera a conclusão delas).
- **U10**: identidades estáticas (slots dos guards, valores estáticos do array, campos `Lobby` +0x30/+0x10, tabela de interface).
- **U11**: cobertura global — este contrato cobre exatamente uma máquina.

## Divergências

- Censo é subconjunto do desassembly (285/306): 21 instruções extras são a tabela de branches `0x20d0608–0x20d065c`, só a primeira entrada alcançável no censo.
- Entrada no landing pad de exceção não provada (só a primeira entrada da tabela tem aresta no censo).
- Campos `Lobby` (+0x30, +0x10) não declarados no owner.cs — o tipo `Lobby` é do Unity.Services.Lobbies. O array de log tem o mesmo formato de 0200103e.
