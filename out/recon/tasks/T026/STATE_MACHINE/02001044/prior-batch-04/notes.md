# Notas — T026/STATE_MACHINE/02001044 (sub-lote 19 do lote 4, T026)

Máquina: `<Init>d__8`, typedef 4162, token `0x02001044`,
dono `PWC.Multiplayer.MPLobby`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.
Esta é uma máquina **async Task** (`IAsyncStateMachine` com `AsyncTaskMethodBuilder`
não-genérico), não uma coroutine `IEnumerator` nem uma máquina async void: não há
`Current`, `yield`, `Dispose`, `Reset`; a conclusão é entregue via helpers de
`SetResult`/`SetException` no builder. Ela tem **dois awaits**: A0 inicializa o
Unity Services e A1 faz login anônimo via o filho irmão 02001043, guardando o
`Player` resultante no campo de instância `_player` antes de completar a `Task`.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (792 bytes, SHA `d511f7a1…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`: **198 instruções** (`0x20d1668..0x20d1980`), **40 calls, 32 arestas taken strict lineares, 1 RET** (`0x20d189c`). Cruzamento com o censo: **187/187 endereços alcançáveis, 40/40 calls, 21/21 taken strict, RET idêntico** ao `census.json` (SHA `02cb8d96…`). Janela `0x20d1668..0x20d1980`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`, `can_accept_machine=false`. As 11 instruções a mais no desassembly linear são a tabela de branches `0x20d18b0–0x20d18d8` (12 entradas de `b #0x20d18dc`); só a primeira entrada é alcançável no censo.

2. **Tabela de transições T0–T10** construída sobre esse desassembly:

   - Despacho (T1): `state = [x19+0x0]`; 0 → resume A0 (`0x20d1718`), 1 → resume A1 (`0x20d1700`), outro → entrada (`0x20d1730`). A direção do `cbz`/`b.ne` foi **re-medida** neste filho, não copiada de irmãos. Dois awaits nesta máquina. Ponteiros pré-carregados: `x20` = `<>4__this` (instância MPLobby), `x21` = classe de guard do builder.
   - Entrada (T2): `UnityServices.InitializeAsync` (com metadados no censo) → `Task` A0; `GetAwaiter`/`get_IsCompleted` (com metadados); incompleto → suspende estado 0 (T3).
   - Resume A0 (T4): awaiter sai de `<>u__1`, limpo, estado -1, `GetResult` → chama a factory do irmão 02001043 (`0x20cf858`, com metadados) → `Task<Player>` A1.
   - Await A1 (T5): trio **sem metadados** (forma apenas): `GetAwaiter` 0x2fdf860, `get_IsCompleted` 0x2fc1134, `GetResult` 0x2fc1164; incompleto → suspende estado 1 (T6).
   - Resume A1 / conclusão (T7): awaiter sai de `<>u__2`, limpo, estado -1, `GetResult` → `Player` guardado em `this._player` (MPLobby+0x28, owner.cs linha 131 — escrita de campo **medida**, não inferida), estado -2 + `SetResult` (com metadados, sem valor de resultado).
   - Exceção (T8): landing pad `0x20d18dc–0x20d197c`, filtro `w1==1` + type check `0x1b88dac`; caminho `SetException` (com metadados) ou rethrow; a entrada no pad NÃO é provada (U1).
   - Sumidouros (T9): 3 `cbz` → `BL 0x1b88980`; efeitos desconhecidos (U1). Não há sumidouros de bounds.
   - Epílogo (T10): único `RET` em `0x20d189c`; `w0` não é setado no epílogo.

3. **Cpp2IL** — `owner.cs` (re-verificado): struct `d__8` nas linhas 97–110 (5 campos: `<>1__state` +0x0, `<>t__builder` +0x8 (`AsyncTaskMethodBuilder` não-genérico), `<>4__this` +0x20 (MPLobby), `<>u__1` +0x28 (`TaskAwaiter`), `<>u__2` +0x30 (`TaskAwaiter<Player>`); `MoveNext` linha 105, `SetStateMachine` linha 108); factory `Init` nas linhas 164–165 com `[AsyncStateMachine]` — método **de instância** (`private Task Init()`), com `<>4__this`.

4. **File offset** — o delta 16384 foi fixado pelos `metadata_targets` **do próprio filho** (7 alvos, todos com vaddr − file_offset = 16384): `InitializeAsync` 0x3b8f7ec → 0x3b8b7ec, `GetAwaiter` 0x33cbf2c → 0x33c7f2c, `get_IsCompleted` 0x3283b04 → 0x327fb04, `GetResult` 0x3283bd0 → 0x327fbd0, `GetPlayerFromAnonymousLoginAsync` 0x20cf858 → 0x20cb858, `SetResult` 0x32849c0 → 0x32809c0, `SetException` 0x3284a64 → 0x3280a64. MoveNext: 0x20d1668 − 16384 = 0x20cd668.

5. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

6. **Scheduler** — `inputs/t026_scheduler.json`: identidades dos wrappers Start/StopCoroutine como conhecidos-porém-externos; **não se aplicam** a esta máquina async Task. O chamador de `Init` **não** foi medido (U3).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 187 instr. (censo), 792 B, 21 taken, 40 calls, 1 RET; 198 instr. lineares | `census.json` + `census.bin` | `02cb8d96…` / `d511f7a1…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `8b491768…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `20ab9eb8…` |
| Wrappers Start/Stop, guards, icalls (não aplicáveis aqui) | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, verificado contra main HEAD 91983211) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-19.json` | `9f761dc8…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Unknowns (resumo)

- **U1** (bloqueante): entrada no landing pad de exceção, tipo filtrado (`w1==1` + `0x1b88dac`), semântica do sumidouro `0x1b88980`.
- **U2**: alvos sem metadados — trio A1 (0x2fdf860 / 0x2fc1134 / 0x2fc1164), suspend helpers 0x24d0154/0x24d0fdc, helpers de exceção, classes dos 7 guards.
- **U3**: semântica do scheduler async Task (timing, contexto, chamador, duração da init e do login, destruição do host).
- **U4**: corpos dos callees gerenciados (`InitializeAsync`, trio A0, factory do irmão + sua MoveNext, trio A1, `SetResult`/`SetException`).
- **U5**: regiões de exceção completas e corpos completos (só MoveNext medido, dentro da janela). O próprio censo marca `body_status UNKNOWN_not_recovered_by_inventory` e `can_accept_machine=false`.
- **U6**: internos dos helpers (`0x1b886e8`, `0x1b886fc`, `0x1b88694`, `0x1b8885c`, `0x1b88980`, `0x1b88dac`, `0x24d0154`/`0x24d0fdc`, trio A1, helpers de exceção).
- **U7**: `Dispose`/`Current`/`Reset`/cancelamento — inaplicáveis ou não medidos nesta máquina async.
- **U8**: factory/`.ctor`/`SetStateMachine` além dos stubs .cs; estado inicial -1 presumido, não medido; factory do irmão também não medida nesta rodada (só o call site).
- **U9**: dependências T022/T023/T024/T025 (a certificação final depende delas; este trabalho delimitado NÃO espera a conclusão delas).
- **U10**: identidades estáticas (slots dos guards, valores estáticos passados como x1 ao trio A1, classe de x21, classe do guard de `InitializeAsync`).
- **U11**: cobertura global — este contrato cobre exatamente uma máquina.

## Divergências

- Censo é subconjunto do desassembly (187/198): 11 instruções extras são a tabela de branches `0x20d18b0–0x20d18d8`, só a primeira entrada alcançável no censo.
- Entrada no landing pad de exceção não provada (só a primeira entrada da tabela tem aresta no censo).
- O próprio censo recusa a certificação completa (`can_accept_machine=false`, `body_status UNKNOWN_not_recovered_by_inventory`); o desassembly completo da janela não anula esse flag (U5).

## Ressalvas para a revisão

- Este contrato é um **pending_candidate** (U1 bloqueante): a entrada no landing pad, o tipo filtrado e a semântica do sumidouro não estão provados; o trio A1 e os dois suspend helpers são identificados por forma apenas, sem metadados. A revisão independente decide done vs pending; **não** marcar done só com este contrato.
- A função de início sozinha **não** certifica o ciclo de vida async: agendamento, retomada, observação da Task e destruição do host vivem fora deste recorte.
- **Factory, .ctor e SetStateMachine NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, `Dispose`/`Current`/`Reset` nem existem nesta máquina async.
- A certificação final depende de T024/T025 (U9).
