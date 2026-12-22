# Notas — T026/STATE_MACHINE/02001042 (sub-lote 19 do lote 4, T026)

Máquina: `<GetAvailableLobbies>d__10`, typedef 4160, token `0x02001042`,
dono `PWC.Multiplayer.MPLobby`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.
Esta é uma máquina **async Task** (`IAsyncStateMachine` com `AsyncTaskMethodBuilder<List<Lobby>>`),
não uma coroutine `IEnumerator` nem uma máquina async void: não há `Current`, `yield`,
`Dispose`, `Reset`; a conclusão é entregue via helpers de `SetResult`/`SetException` no
builder. Ela consulta o serviço de lobbies (3 `QueryOrder`, limite 100) e devolve a
lista de lobbies como `Task`.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1412 bytes, SHA `3c048f86…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`: **353 instruções** (`0x20d0a1c..0x20d0fa0`), **68 calls, 44 arestas taken strict lineares, 1 RET** (`0x20d0e94`). Cruzamento com o censo: **340/340 endereços alcançáveis, 68/68 calls, 31/31 taken strict, RET idêntico** ao `census.json` (SHA `86173f2e…`). Janela `0x20d0a1c..0x20d0fa0`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`, `can_accept_machine=false`. As 13 instruções a mais no desassembly linear são a tabela de branches `0x20d0ebc–0x20d0eec` (14 entradas de `b #0x20d0ef0`); só a primeira entrada é alcançável no censo.

2. **Tabela de transições T0–T9** construída sobre esse desassembly:

   - Despacho (T1): `state = [x19+0x0]`; 0 → resume A0 (`0x20d0ba4`), outro → entrada (`0x20d0b0c`). A direção do `cbz` foi **re-medida** neste filho (resume restaura o awaiter de `<>u__1` e seta estado -1), não copiada de irmãos. Um único await nesta máquina.
   - Entrada (T2): lista de ordens com 3 `QueryOrder` (`.ctor` com (1,3), (0,4), (0,1); `x3` zerado nas três); append com `version++`/`size++` e caminho de crescimento `0x2cf071c` quando o array enche.
   - Opções + chamada (T3): `LobbyService.get_Instance` → `QueryLobbiesOptions` (campo +0x10 = 100; +0x20 = lista vazia; +0x28 = lista de ordens); chamada virtual/interface (`BLR x8` após varredura da tabela de interface) → `Task` A0; `GetAwaiter`/`get_IsCompleted`; incompleto → suspende estado 0 (T4).
   - Resume A0 (T5): awaiter sai de `<>u__1`, limpo, estado -1, `GetResult` → T6.
   - Continuação (T6): `GetResult` → lista em `[response,#0x10]`; estado -2 (store com pós-incremento, `x19` avança para o builder); helper de `SetResult` (`0x307bb90`).
   - Exceção (T7): landing pad `0x20d0ef0–0x20d0f9c`, filtro `w1==1` + type check `0x1b88dac`; caminho `SetException` ou rethrow; a entrada no pad NÃO é provada (U1).
   - Sumidouros (T8): 8 `cbz` → `BL 0x1b88980`; efeitos desconhecidos (U1). Não há sumidouros de bounds (os appends usam o caminho de crescimento `b.hs`).
   - Epílogo (T9): único `RET` em `0x20d0e94`; `w0` não é setado no epílogo.

3. **Cpp2IL** — `owner.cs` (re-verificado): struct `d__10` nas linhas 69–80 (3 campos: `<>1__state` +0x0, `<>t__builder` +0x8 (`AsyncTaskMethodBuilder<List<Lobby>>`), `<>u__1` +0x20 (`TaskAwaiter<QueryResponse>`); `MoveNext` linha 75, `SetStateMachine` linha 78); factory `GetAvailableLobbies` nas linhas 158–159 com `[AsyncStateMachine]` — método de **instância**, mas a struct **não** tem `<>4__this` (o corpo não captura `this`).

4. **File offset** — o delta 16384 foi fixado pelos `metadata_targets` **do próprio filho** (5 alvos, todos com vaddr − file_offset = 16384): `QueryOrder..ctor` 0x3bbb0f8 → 0x3bb70f8 (3 vezes), `LobbyService.get_Instance` 0x3baa44c → 0x3ba644c, `QueryLobbiesOptions..ctor` 0x3baaf20 → 0x3ba6f20. MoveNext: 0x20d0a1c − 16384 = 0x20cca1c.

5. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

6. **Scheduler** — `inputs/t026_scheduler.json`: identidades dos wrappers Start/StopCoroutine como conhecidos-porém-externos; **não se aplicam** a esta máquina async Task. O chamador de `GetAvailableLobbies` **não** foi medido (U3).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 340 instr. (censo), 1412 B, 31 taken, 68 calls, 1 RET; 353 instr. lineares | `census.json` + `census.bin` | `86173f2e…` / `3c048f86…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `cb115625…` (capstone 5.0.7) |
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

- **U1** (bloqueante): entrada no landing pad de exceção, tipo filtrado (`w1==1` + `0x1b88dac`) e semântica do sumidouro `0x1b88980`.
- **U2**: alvos sem metadados — suspend helper `0x23f6138`, trio de awaiter, `SetResult`/`SetException`, helper de ctor `0x2cefee8`, crescimento de lista `0x2cf071c`, dispatch de interface e `BLR`, helpers de exceção, classes dos 15 guards.
- **U3**: semântica do scheduler async Task (timing, contexto, chamador, duração da consulta de rede, destruição do host).
- **U4**: corpos dos callees gerenciados (`QueryOrder..ctor`, `get_Instance`, `QueryLobbiesOptions..ctor`, chamada virtual, trio de awaiter, `SetResult`/`SetException`).
- **U5**: regiões de exceção completas e corpos completos (só MoveNext medido, dentro da janela). O próprio censo marca `body_status UNKNOWN_not_recovered_by_inventory` e `can_accept_machine=false`.
- **U6**: internos dos helpers (`0x1b886e8`, `0x1b886fc`, `0x1b88694`, `0x1b8885c`, `0x1b88970`, `0x1b88980`, `0x1b88dac`, `0x1b7ba44`, `0x2cefee8`, `0x2cf071c`, `0x2fdf860`/`0x2fc1134`/`0x2fc1164`, `0x23f6138`, `0x307bb90`/`0x307bdc0`, helpers de exceção).
- **U7**: `Dispose`/`Current`/`Reset`/cancelamento — inaplicáveis ou não medidos nesta máquina async.
- **U8**: factory/`.ctor`/`SetStateMachine` além dos stubs .cs; estado inicial -1 presumido, não medido.
- **U9**: dependências T022/T023/T024/T025 (a certificação final depende delas; este trabalho delimitado NÃO espera a conclusão delas).
- **U10**: identidades estáticas (slots dos guards, classe de `[0x41cb000+0x238]`, nomes dos campos de `QueryLobbiesOptions`, significado dos argumentos do `.ctor` de `QueryOrder`, campo +0x10 da resposta).
- **U11**: cobertura global — este contrato cobre exatamente uma máquina.

## Divergências

- Censo é subconjunto do desassembly (340/353): 13 instruções extras são a tabela de branches `0x20d0ebc–0x20d0eec`, só a primeira entrada alcançável no censo.
- Entrada no landing pad de exceção não provada (só a primeira entrada da tabela tem aresta no censo).
- O próprio censo recusa a certificação completa (`can_accept_machine=false`, `body_status UNKNOWN_not_recovered_by_inventory`); o desassembly completo da janela não anula esse flag (U5).

## Ressalvas para a revisão

- Este contrato é um **pending_candidate** (U1 bloqueante): a entrada no landing pad, o tipo filtrado e a semântica do sumidouro não estão provados. A revisão independente decide done vs pending; **não** marcar done só com este contrato.
- A função de início sozinha **não** certifica o ciclo de vida async: agendamento, retomada, observação da Task e destruição do host vivem fora deste recorte.
- **Factory, .ctor e SetStateMachine NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, `Dispose`/`Current`/`Reset` nem existem nesta máquina async.
- A certificação final depende de T024/T025 (U9).
