# Notas — T026/STATE_MACHINE/02001043 (sub-lote 19 do lote 4, T026)

Máquina: `<GetPlayerFromAnonymousLoginAsync>d__13`, typedef 4161, token `0x02001043`,
dono `PWC.Multiplayer.MPLobby`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.
Esta é uma máquina **async Task** (`IAsyncStateMachine` com `AsyncTaskMethodBuilder<Player>`),
não uma coroutine `IEnumerator` nem uma máquina async void: não há `Current`, `yield`,
`Dispose`, `Reset`; a conclusão é entregue via helpers de `SetResult`/`SetException` no
builder. Ela faz login anônimo quando necessário, re-confere o estado de login e
devolve um `Player` recém-construído como `Task`; se continuar sem login após o
login anônimo, lança `InvalidOperationException` inline.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1488 bytes, SHA `3ca93217…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`: **372 instruções** (`0x20d101c..0x20d15ec`), **67 calls, 59 arestas taken strict lineares, 1 RET** (`0x20d1448`). Cruzamento com o censo: **355/355 endereços alcançáveis, 67/67 calls, 42/42 taken strict, RET idêntico** ao `census.json` (SHA `b11aae83…`). Janela `0x20d101c..0x20d15ec`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`, `can_accept_machine=false`. As 17 instruções a mais no desassembly linear são a tabela de branches `0x20d14f8–0x20d1538` (18 entradas de `b #0x20d153c`); só a primeira entrada é alcançável no censo.

2. **Tabela de transições T0–T12** construída sobre esse desassembly:

   - Despacho (T1): `state = [x19+0x0]`; 0 → resume A0 (`0x20d1130`), outro → entrada (`0x20d10e0`). A direção do `cbz` foi **re-medida** neste filho, não copiada de irmãos. Um único await nesta máquina. Três ponteiros de classe pré-carregados: `x21` (tabela de interface), `x22` (guard do `Debug.Log`), `x23` (guard do builder).
   - Checagem de login (T2): `get_Instance` + chamada de interface slot 12 (bool); `tbnz` → já logado pula para T7; senão → login anônimo (T3).
   - Login anônimo (T3): `Debug.Log`, `get_Instance`, chamada de interface slot 23 → `Task` A0; `GetAwaiter`/`get_IsCompleted` (com metadados no censo, ao contrário do irmão 02001042); incompleto → suspende estado 0 (T4).
   - Resume A0 (T5): awaiter sai de `<>u__1`, limpo, estado -1, `GetResult` → T6.
   - Re-checagem (T6): `GetResult` + chamada slot 12 de novo; `tbz` → ainda sem login vai para o throw inline (T9); senão → T7.
   - Log do id (T7): chamada slot 16 + `String.Concat` + `Debug.Log`.
   - Build do Player (T8): chamada slot 16 de novo + alloc/ctor auxiliar + `Player..ctor` (7 parâmetros); estado -2 + helper de `SetResult` (`0x307bb90`).
   - Throw inline (T9): `InvalidOperationException` construído e passado ao helper `0x1b8884c`; se ele retornar, cai no sumidouro `0x20d14ec`.
   - Exceção (T10): landing pad `0x20d153c–0x20d15e8`, filtro `w1==1` + type check `0x1b88dac`; caminho `SetException` ou rethrow; a entrada no pad NÃO é provada (U1).
   - Sumidouros (T11): 6 `cbz` → `BL 0x1b88980`; efeitos desconhecidos (U1). Não há sumidouros de bounds.
   - Epílogo (T12): único `RET` em `0x20d1448`; `w0` não é setado no epílogo.

3. **Cpp2IL** — `owner.cs` (re-verificado): struct `d__13` nas linhas 83–94 (3 campos: `<>1__state` +0x0, `<>t__builder` +0x8 (`AsyncTaskMethodBuilder<Player>`), `<>u__1` +0x20 (`TaskAwaiter`); `MoveNext` linha 89, `SetStateMachine` linha 92); factory `GetPlayerFromAnonymousLoginAsync` nas linhas 161–162 com `[AsyncStateMachine]` — método **estático**, sem `<>4__this`.

4. **File offset** — o delta 16384 foi fixado pelos `metadata_targets` **do próprio filho** (13 alvos, todos com vaddr − file_offset = 16384): `get_Instance` 0x3b699ec → 0x3b659ec (5 vezes), `Debug.Log` 0x3ca5578 → 0x3ca1578 (2 vezes), `Task.GetAwaiter` 0x33cbf2c → 0x33c7f2c, `get_IsCompleted` 0x3283b04 → 0x327fb04, `GetResult` 0x3283bd0 → 0x327fbd0, `String.Concat` 0x31d3914 → 0x31cf914, `Player..ctor` 0x3bba144 → 0x3bb6144, `InvalidOperationException..ctor` 0x3356d30 → 0x3352d30. MoveNext: 0x20d101c − 16384 = 0x20cd01c.

5. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

6. **Scheduler** — `inputs/t026_scheduler.json`: identidades dos wrappers Start/StopCoroutine como conhecidos-porém-externos; **não se aplicam** a esta máquina async Task. O chamador de `GetPlayerFromAnonymousLoginAsync` **não** foi medido (U3).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 355 instr. (censo), 1488 B, 42 taken, 67 calls, 1 RET; 372 instr. lineares | `census.json` + `census.bin` | `b11aae83…` / `3ca93217…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `e60c7c49…` (capstone 5.0.7) |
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

- **U1** (bloqueante): entrada no landing pad de exceção, tipo filtrado (`w1==1` + `0x1b88dac`), semântica do sumidouro `0x1b88980` e se o throw inline (T9) alcança o pad.
- **U2**: alvos sem metadados — suspend helper `0x23fe288`, `SetResult`/`SetException`, helper de ctor `0x28f8fa8`, helper de throw `0x1b8884c`, os 5 métodos de interface (slots 12, 23, 12, 16, 16), helpers de exceção, classes dos 10 guards.
- **U3**: semântica do scheduler async Task (timing, contexto, chamador, duração do login, destruição do host).
- **U4**: corpos dos callees gerenciados (`get_Instance`, `Debug.Log`, `String.Concat`, `Player..ctor`, `InvalidOperationException..ctor`, trio de awaiter, 5 métodos de interface, `SetResult`/`SetException`).
- **U5**: regiões de exceção completas e corpos completos (só MoveNext medido, dentro da janela). O próprio censo marca `body_status UNKNOWN_not_recovered_by_inventory` e `can_accept_machine=false`.
- **U6**: internos dos helpers (`0x1b886e8`, `0x1b886fc`, `0x1b88694`, `0x1b8885c`, `0x1b88970`, `0x1b88980`, `0x1b88dac`, `0x1b8884c`, `0x1b7ba44`, `0x28f8fa8`, `0x23fe288`, `0x307bb90`/`0x307bdc0`, helpers de exceção).
- **U7**: `Dispose`/`Current`/`Reset`/cancelamento — inaplicáveis ou não medidos nesta máquina async.
- **U8**: factory/`.ctor`/`SetStateMachine` além dos stubs .cs; estado inicial -1 presumido, não medido.
- **U9**: dependências T022/T023/T024/T025 (a certificação final depende delas; este trabalho delimitado NÃO espera a conclusão delas).
- **U10**: identidades estáticas (slots dos guards, identidades dos métodos de interface, conteúdos das strings de log e da mensagem de exceção, nomes dos 7 parâmetros do `Player..ctor`).
- **U11**: cobertura global — este contrato cobre exatamente uma máquina.

## Divergências

- Censo é subconjunto do desassembly (355/372): 17 instruções extras são a tabela de branches `0x20d14f8–0x20d1538`, só a primeira entrada alcançável no censo.
- Entrada no landing pad de exceção não provada (só a primeira entrada da tabela tem aresta no censo).
- O próprio censo recusa a certificação completa (`can_accept_machine=false`, `body_status UNKNOWN_not_recovered_by_inventory`); o desassembly completo da janela não anula esse flag (U5).

## Ressalvas para a revisão

- Este contrato é um **pending_candidate** (U1 bloqueante): a entrada no landing pad, o tipo filtrado, a semântica do sumidouro e o alcance do throw inline não estão provados. A revisão independente decide done vs pending; **não** marcar done só com este contrato.
- A função de início sozinha **não** certifica o ciclo de vida async: agendamento, retomada, observação da Task e destruição do host vivem fora deste recorte.
- **Factory, .ctor e SetStateMachine NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, `Dispose`/`Current`/`Reset` nem existem nesta máquina async.
- A certificação final depende de T024/T025 (U9).
