# Notas — T026/STATE_MACHINE/0200103f (sub-lote 18 do lote 4, T026)

Máquina: `<CreateInstance>d__6`, typedef 4157, token `0x0200103f`,
dono `PWC.Multiplayer.MPLobby`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.
Esta é uma máquina **async void** (`IAsyncStateMachine` com `AsyncVoidMethodBuilder`),
não uma coroutine `IEnumerator` nem uma máquina Task: não há `Current`, `yield`,
`Dispose`, `Reset` nem `Task` para aguardar; a conclusão é entregue via
`AsyncVoidMethodBuilder.SetResult`/`SetException`.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (892 bytes, SHA `75501834…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`: **223 instruções** (`0x20cfe9c..0x20d0218`), **40 calls, 21 arestas taken strict, 1 RET** (`0x20d0118`). Cruzamento com o censo: **213/213 endereços alcançáveis, 40/40 calls, 21/21 taken strict, RET idêntico** ao `census.json` (SHA `8e13b431…`). Janela `0x20cfe9c..0x20d0218`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. As 10 instruções a mais no desassembly linear são a tabela de branches `0x20d0160–0x20d0188` (10× `b #0x20d018c`); só a primeira entrada é alcançável no censo.

2. **Tabela de transições T0–T8** construída sobre esse desassembly:

   - Despacho (T1): `state = [x19+0x0]`; 0 → resume A0 (`0x20cffb4`), outro → entrada (`0x20cff24`). Um único await nesta máquina.
   - Entrada (T2): checagem de singleton — `Instance` lido via `[0x41cb000+0x210]`; `Object.op_Inequality(Instance, null)`; existente → `LogError` + completa (T5); ausente → cria (T3).
   - Criação (T3): aloca `GameObject` (`0x1b88970`, nome de `[0x41cb000+0x2c0]`), `.ctor`, helper `0x2573e50` → componente `MPLobby`; grava em `Instance` (+ write barrier); `MPLobby.Init` (`0x20cf3d8`, filho T026 02001044, pendente) → Task A0; incompleto → suspende estado 0 (T4).
   - Resume A0 (T5): `GetResult`; `onReadyAction` (`+0x28`) invocado via `blr x9` com o `Instance` quando não-nulo; estado -2 + `SetResult` (`AsyncVoidMethodBuilder`).
   - Exceção (T6): landing pad `0x20d018c–0x20d0214`, filtro `w1==1` + type check `0x1b88dac`; caminho `SetException` ou rethrow; a entrada no pad NÃO é provada (U1). Tabela com 11 entradas (vs 22 nos irmãos).
   - Sumidouros (T7): 3 `cbz` → `BL 0x1b88980`; efeitos desconhecidos (U1).
   - Epílogo (T8): único `RET` em `0x20d0118`; `w0` não é setado no epílogo.

3. **Cpp2IL** — `owner.cs` (re-verificado): struct `d__6` nas linhas 21–33 (4 campos: `<>1__state` +0x0, `<>t__builder` +0x8 (`AsyncVoidMethodBuilder`), `onReadyAction` +0x28, `<>u__1` +0x30; `MoveNext` linha 28, `SetStateMachine` linha 31); factory `CreateInstance` nas linhas 146–147 com `[AsyncStateMachine]`; `MPLobby.<Instance>` linha 129.

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades dos wrappers Start/StopCoroutine como conhecidos-porém-externos; **não se aplicam** a esta máquina async void. O chamador de `CreateInstance` **não** foi medido (U3).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 213 instr. (censo), 892 B, 21 taken, 40 calls, 1 RET; 223 instr. lineares | `census.json` + `census.bin` | `8e13b431…` / `75501834…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `2c1698f5…` (capstone 5.0.7) |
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

- **U1** (bloqueante): entrada no landing pad de exceção, tipo filtrado (`w1==1` + `0x1b88dac`) e semântica do sumidouro `0x1b88980`; tabela com 11 entradas (vs 22 nos irmãos) sem explicação.
- **U2**: alvos sem metadados — helper de componente `0x2573e50`, suspend helper `0x24e0fd0`, helpers de exceção e classes dos 11 guards.
- **U3**: semântica do scheduler async void (sem Task para observar; timing, contexto, chamador, destruição do host).
- **U4**: corpos dos callees gerenciados (`MPLobby.Init`, `op_Inequality`, `LogError`, `GameObject..ctor`, trio `TaskAwaiter`, `SetResult`/`SetException`, handler de `onReadyAction`).
- **U5**: regiões de exceção completas e corpos completos (só MoveNext medido, dentro da janela).
- **U6**: internos dos helpers (`0x1b886e8`, `0x1b886fc`, `0x1b88694`, `0x1b8885c`, `0x1b88980`, `0x1b88970`, `0x1b88dac`).
- **U7**: `Dispose`/`Current`/`Reset`/cancelamento — inaplicáveis ou não medidos nesta máquina async void.
- **U8**: factory/`.ctor`/`SetStateMachine` além dos stubs .cs; estado inicial -1 presumido, não medido.
- **U9**: dependências T022/T023/T024/T025 (a certificação final depende delas; este trabalho delimitado NÃO espera a conclusão delas). `MPLobby.Init` é o filho T026 02001044, pendente.
- **U10**: identidades estáticas (slots dos guards, nome do GameObject, mensagem de LogError, indireção do backing field de `Instance`).
- **U11**: cobertura global — este contrato cobre exatamente uma máquina.

## Divergências

- Censo é subconjunto do desassembly (213/223): 10 instruções extras são a tabela de branches `0x20d0160–0x20d0188`, só a primeira entrada alcançável no censo.
- Entrada no landing pad de exceção não provada (só a primeira entrada da tabela tem aresta no censo).
- Tabela de branches com 11 entradas (vs 22 em 02001033/0200103e) — tamanho varia por máquina, sem explicação nesta rodada.
