# Notas — T026/STATE_MACHINE/02001041 (sub-lote 18 do lote 4, T026)

Máquina: `<DeleteInstance>d__7`, typedef 4159, token `0x02001041`,
dono `PWC.Multiplayer.MPLobby`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.
Esta é uma máquina **async void** (`IAsyncStateMachine` com `AsyncVoidMethodBuilder`),
não uma coroutine `IEnumerator` nem uma máquina Task: não há `Current`, `yield`,
`Dispose`, `Reset` nem `Task` para aguardar; a conclusão é entregue via
`AsyncVoidMethodBuilder.SetResult`/`SetException`. É a metade de teardown do
singleton `MPLobby`: aguarda a limpeza do demo lobby (irmão 0200103e), destrói o
GameObject do `Instance` e limpa o campo estático `Instance`.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (792 bytes, SHA `364089fa…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`: **198 instruções** (`0x20d06f8..0x20d0a10`), **36 calls, 21 arestas taken strict, 1 RET** (`0x20d0914`). Cruzamento com o censo: **189/189 endereços alcançáveis, 36/36 calls, 21/21 taken strict, RET idêntico** ao `census.json` (SHA `6cd70c60…`). Janela `0x20d06f8..0x20d0a10`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`, `can_accept_machine=false`. As 9 instruções a mais no desassembly linear são a tabela de branches `0x20d095c–0x20d0980` (10 entradas de `b #0x20d0984`); só a primeira entrada é alcançável no censo.

2. **Tabela de transições T0–T9** construída sobre esse desassembly:

   - Despacho (T1): `state = [x19+0x0]`; 0 → resume A0 (`0x20d07ec`), outro → entrada (`0x20d0770`). Um único await nesta máquina.
   - Entrada (T2): `Instance` carregado pela cadeia estática (`[x21]`, `[x8,#0xb8]`, `[x8]`); `Object.op_Equality(Instance, null)`; nulo → `Debug.LogError` + completa (SetResult); não nulo → T3.
   - Chamada + await (T3): `CleanupDemoLobbyAsync` (irmão 0200103e, `BL 0x20cf4c0`) → `Task` A0; `GetAwaiter`/`get_IsCompleted`; incompleto → suspende estado 0 (T4).
   - Resume A0 (T5): awaiter sai de `<>u__1`, limpo, estado -1, `GetResult` → T6.
   - Pós-await (T6): `get_gameObject(Instance)` → `Object.Destroy(gameObject)`; `Instance = null` (`str xzr` + write barrier); estado -2 + `SetResult`.
   - Exceção (T7): landing pad `0x20d0984–0x20d0a0c`, filtro `w1==1` + type check `0x1b88dac`; caminho `SetException` ou rethrow; a entrada no pad NÃO é provada (U1).
   - Sumidouros (T8): 3 `cbz` → `BL 0x1b88980`; efeitos desconhecidos (U1). Não há sumidouros de bounds nesta máquina (nenhum array é construído aqui).
   - Epílogo (T9): único `RET` em `0x20d0914`; `w0` não é setado no epílogo.

3. **Cpp2IL** — `owner.cs` (re-verificado): struct `d__7` nas linhas 55–65 (3 campos: `<>1__state` +0x0, `<>t__builder` +0x8 (`AsyncVoidMethodBuilder`), `<>u__1` +0x28 (`TaskAwaiter`); `MoveNext` linha 61, `SetStateMachine` linha 64); factory `DeleteInstance` nas linhas 152–153 com `[AsyncStateMachine]` — método **estático**, sem `<>4__this`; `MPLobby.<Instance>k__BackingField` linha 129 (estático), `_currentLobby` linha 130 (+0x20), `_player` linha 131 (+0x28).

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades dos wrappers Start/StopCoroutine como conhecidos-porém-externos; **não se aplicam** a esta máquina async void. O chamador de `DeleteInstance` **não** foi medido (U3).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 189 instr. (censo), 792 B, 21 taken, 36 calls, 1 RET; 198 instr. lineares | `census.json` + `census.bin` | `6cd70c60…` / `364089fa…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `d3b63bc4…` (capstone 5.0.7) |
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

- **U1** (bloqueante): entrada no landing pad de exceção, tipo filtrado (`w1==1` + `0x1b88dac`) e semântica do sumidouro `0x1b88980`.
- **U2**: alvos sem metadados — suspend helper `0x24e1230`, helpers de exceção, classes dos guards, e por que o quarto guard de `[0x41cb000+0x210]` usa o flag `0xbb1` enquanto os outros três usam `0xbb0`.
- **U3**: semântica do scheduler async void (sem Task para observar; timing, contexto, chamador, destruição do host; timing do `Destroy`; recriação posterior via `CreateInstance`).
- **U4**: corpos dos callees gerenciados (`CleanupDemoLobbyAsync`, trio de awaiter, `op_Equality`, `LogError`, `get_gameObject`, `Destroy`, `SetResult`/`SetException`).
- **U5**: regiões de exceção completas e corpos completos (só MoveNext medido, dentro da janela). O próprio censo marca `body_status UNKNOWN_not_recovered_by_inventory` e `can_accept_machine=false`.
- **U6**: internos dos helpers (`0x1b886e8`, `0x1b886fc`, `0x1b88694`, `0x1b8885c`, `0x1b88980`, `0x1b88dac`, `0x3f939e0`/`0x3f939f0`/`0x3f93aa0`/`0x3f93ab0`/`0x1c4d150`/`0x1914dc0`, `0x24e1230`).
- **U7**: `Dispose`/`Current`/`Reset`/cancelamento — inaplicáveis ou não medidos nesta máquina async void.
- **U8**: factory/`.ctor`/`SetStateMachine` além dos stubs .cs; estado inicial -1 presumido, não medido.
- **U9**: dependências T022/T023/T024/T025 (a certificação final depende delas; este trabalho delimitado NÃO espera a conclusão delas) + dependência direta do irmão 0200103e (`CleanupDemoLobbyAsync`).
- **U10**: identidades estáticas (slots dos guards, mecânica da cadeia do `Instance`, conteúdo da mensagem de `LogError`, method pointer do builder).
- **U11**: cobertura global — este contrato cobre exatamente uma máquina.

## Divergências

- Censo é subconjunto do desassembly (189/198): 9 instruções extras são a tabela de branches `0x20d095c–0x20d0980`, só a primeira entrada alcançável no censo.
- Entrada no landing pad de exceção não provada (só a primeira entrada da tabela tem aresta no censo).
- O próprio censo recusa a certificação completa (`can_accept_machine=false`, `body_status UNKNOWN_not_recovered_by_inventory`); o desassembly completo da janela não anula esse flag (U5).
- O guard de `[0x41cb000+0x210]` aparece 4 vezes com dois flag bytes diferentes (`0xbb0` em três sites, `0xbb1` no quarto, antes de limpar o `Instance`).
