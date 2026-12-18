# Notas — T026/STATE_MACHINE/02001033 (sub-lote 18 do lote 4, T026)

Máquina: `<InitInternal>d__32`, typedef 4145, token `0x02001033`,
dono `PWC.Multiplayer.MPHost`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.
Esta é uma máquina **async Task** (`IAsyncStateMachine`), não uma coroutine `IEnumerator`:
não há `Current`, `yield`, `Dispose` ou `Reset`; a conclusão é entregue via
`AsyncTaskMethodBuilder.SetResult`/`SetException`.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1204 bytes, SHA `5d8748ee…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`: **301 instruções** (`0x20c9cf0..0x20ca1a4`), **56 calls, 36 arestas taken strict, 1 RET** (`0x20ca080`). Cruzamento com o censo: **279/279 endereços alcançáveis, 56/56 calls, 36/36 taken strict, RET idêntico** ao `census.json` (SHA `e738bf74…`). Janela `0x20c9cf0..0x20ca1a4`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. As 22 instruções a mais no desassembly linear são a tabela de branches `0x20ca0a4–0x20ca0fc` (23× `b #0x20ca100`); só a primeira entrada é alcançável no censo.

2. **Tabela de transições T0–T13** construída sobre esse desassembly:

   - Despacho (T1): `state = [x19+0x0]`; 0 → resume A0 (`0x20c9dc8`), 1 → resume A0/A1 (`0x20c9db0`), 2 → resume A2 (`0x20c9d98`), outro → entrada (`0x20c9de0`). Sem jump table no despacho.
   - Entrada (T2): `<>n__0()` (`0x20c9228`) → Task A0; `GetAwaiter`/`get_IsCompleted`; incompleto → suspende estado 0 (T3).
   - Resume A0 (T4): `GetResult`; `AuthenticationService.get_Instance`; varredura da tabela de interface (`0x20c9e2c–0x20c9e70`, fallback `0x1b7ba44`) e `blr x8` em `0x20c9ed4` (método não provado — candidato natural: checagem de sign-in, U2); bit 0 limpo → completa cedo (T5, estado -2 + `SetResult`, sem alocar host).
   - A1 (T6/T7): `AllocateHost` (`0x20c7f24`, filho T026 02001031, pendente) → suspende estado 1.
   - A2 (T8/T9): `BindHostToRelay` + `GetJoinCode` (`0x20c83d4`, filho T026 02001032, pendente) → `Task<String>`; suspende estado 2 com `<>u__2` (+0x30).
   - Resume A2 (T10): `GetResult` → join code; gravado em `MPHost+0x48` (campo não declarado no owner.cs, U10); `IsReady=1` (`[x20,#0x345]`, owner.cs line 101); `OnReadyAction` (`[x20,#0x348]`, owner.cs line 103) invocado via `blr x9` com o join code; estado -2 + `SetResult`.
   - Exceção (T11): landing pad `0x20ca100–0x20ca1a0`, filtro `w1==1` + type check `0x1b88dac`; caminho `SetException` (Task faulted) ou rethrow (`0x1c4d150`/`0x1914dc0`); a entrada no pad NÃO é provada (U1).
   - Sumidouros (T12): 8 `cbz` → `BL 0x1b88980` (`0x20ca084–0x20ca0a0`); efeitos desconhecidos (U1).
   - Epílogo (T13): único `RET` em `0x20ca080`; `w0` não é setado no epílogo.

3. **Cpp2IL** — `owner.cs` (re-verificado): struct `d__32` nas linhas 74–86 (5 campos: `<>1__state` +0x0, `<>t__builder` +0x8, `<>4__this` +0x20, `<>u__1` +0x28, `<>u__2` +0x30; `MoveNext` linha 82, `SetStateMachine` linha 85); factory `InitInternal` nas linhas 188–189 com `[AsyncStateMachine]`; `IsReady` linha 101, `OnReadyAction` linha 103.

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades dos wrappers Start/StopCoroutine como conhecidos-porém-externos; **não se aplicam** a esta máquina Task. O chamador que aguarda o `Task` retornado **não** foi medido (U3).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 279 instr. (censo), 1204 B, 36 taken, 56 calls, 1 RET; 301 instr. lineares | `census.json` + `census.bin` | `e738bf74…` / `5d8748ee…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `8bf126d5…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `ba5e6330…` |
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
- **U2**: alvos sem metadados — `<>n__0`, método via `blr` em `0x20c9ed4`, helpers de `Task<String>` (`0x2fdf860`/`0x2fc1134`/`0x2fc1164`), suspend helpers (`0x24d0ee4`/`0x24d00d8`), helpers de exceção e classes dos 7 guards do prólogo.
- **U3**: semântica do scheduler Task (timing, contexto de continuação, chamador, cancelamento).
- **U4**: corpos dos callees gerenciados (inclui `AllocateHost`, `BindHostToRelay`, `GetJoinCode`, `SetResult`/`SetException`, handler de `OnReadyAction`).
- **U5**: regiões de exceção completas e corpos completos (só MoveNext medido, dentro da janela).
- **U6**: internos dos helpers (`0x1b886e8`, `0x1b886fc`, `0x1b88694`, `0x1b8885c`, `0x1b88980`, `0x1b88dac`, `0x1b7ba44`).
- **U7**: `Dispose`/`Current`/`Reset`/cancelamento — inaplicáveis ou não medidos nesta máquina async.
- **U8**: factory/`.ctor`/`SetStateMachine` além dos stubs .cs; estado inicial -1 presumido, não medido.
- **U9**: dependências T022/T023/T024/T025 (a certificação final depende delas; este trabalho delimitado NÃO espera a conclusão delas).
- **U10**: identidades estáticas (slots dos guards, campo `MPHost+0x48`, tabela de interface).
- **U11**: cobertura global — este contrato cobre exatamente uma máquina.

## Divergências

- Censo é subconjunto do desassembly (279/301): 22 instruções extras são a tabela de branches `0x20ca0a4–0x20ca0fc`, só a primeira entrada alcançável no censo.
- Entrada no landing pad de exceção não provada (só a primeira entrada da tabela tem aresta no censo).
- Campo `MPHost+0x48` (join code) não declarado no owner.cs — presumivelmente na classe base `MPRelayConnectionBase`.
