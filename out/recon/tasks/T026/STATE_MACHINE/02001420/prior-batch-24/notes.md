# Notas — T026/STATE_MACHINE/02001420 (filho 4/5 do lote 24)

Máquina: `<WaitEndOfFrame>d__3`, typedef 5150, token `0x02001420`,
dono `PWC.QA.RTA.RTATaskCoroutineBridge`. Base: fila revisão 2210,
main HEAD `5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: PARTIAL — a revisão da exclusão não fecha.**
`hidden_dependency_proof: NOT PROVEN`. Os cheques (c) e (d) fecham —
a máquina só guarda builder/awaiter do mscorlib, e o motivo de
exclusão bate com o dono e com a exclusão documentada de QA/RTA.
Mas os cheques (a) e (b) não fecham: 3 alvos de `BL` distintos não
têm identidade (incluindo `0x1914dc0`, em região indecodificável do
`libil2cpp.so`), e nenhum caller do entry point público
`WaitEndOfFrame()` foi estabelecido. O filho segue pending. Nenhum
contrato de lifecycle foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `out/recon/t026-flow-census/02001420.json` (27.465 bytes,
   SHA `e99d9d14c1e1641a97f994586597ceaff1de63390f58e24b48ba1b7a05d8d77d`,
   igual à spec): status `bounded_flow_only`, `semantic_completion:
   false`, `can_accept_machine: false`, `scope_disposition:
   excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 29133, token `0x060071ce`, rid 29134,
   slot 4, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x2236714`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de
   inspeção `0x2236714..0x22368e0`, 460 bytes, `next_metadata_start
   0x22368e0`, `capped: false`, `complete_body_proven: false`.
   Fluxo: 110 instruções alcançáveis, 119 arestas (106 fallthrough +
   12 taken + 1 RET), 25 calls, `unknown_control: []`,
   `exception_edges_recovered: false`. O vaddr e os 460 bytes batem
   com a entrada de `coroutines.jsonl` (item 8).
2. **Bin do censo** — `out/recon/t026-flow-census/02001420.bin`
   (460 bytes, SHA
   `f89ec43b28cebf3df9c8b92288aecf7866800fa6dbc3c45cafc02e64504d9048`,
   igual a `inspection.sha256`): desmontado nesta rodada com
   **capstone 5.0.7** (ferramenta de sistema — não é código do repo).
   Desassembly salvo em `02001420.asm.txt` (SHA
   `d6488a4416054e6002565623e35f890bab530ab85223bc5adccba8e3fd9b7cb1`).
   Cruzamento com o censo: **110/110 endereços alcançáveis, 25/25
   calls, 12/12 taken edges idênticos**. O desassembly tem 115
   instruções; as 5 a mais são todas `b #0x223683c` sem aresta de
   entrada no censo (`0x2236828..0x2236838`) — inalcançáveis segundo
   o censo; o alvo compartilhado `0x223683c` É alcançável.
   **RET: exatamente 1**, em `0x223681c`, nomeado separadamente e
   nunca contado como taken (contagem strict: 106 fallthrough +
   12 taken + 1 RET = 119).
3. **file_offset (delta re-derivado do próprio filho)** — os 7
   `metadata_targets` deste censo dão todos delta `0x4000`
   (factory `0200141e`, `Run`, `Task.GetAwaiter`,
   `TaskAwaiter.get_IsCompleted`, `TaskAwaiter.GetResult`,
   `AsyncTaskMethodBuilder.SetResult`,
   `AsyncTaskMethodBuilder.SetException`). Nenhum delta global foi
   copiado. `MoveNext`: vaddr `0x2236714` → file_offset `0x2232714`.
   O mesmo delta foi aplicado a cada entrada de `calls[]` (verbatim
   para os alvos com metadados, derivado para os demais).
4. **Callees identificados (7 sites)** — `<WaitEndOfFrame>g__EndOfFrame|3_0`
   (factory do irmão `0200141e`, `0x2236498`), `Run` (`0x2236254`),
   `Task.GetAwaiter` (`0x33cbf2c`), `TaskAwaiter.get_IsCompleted`
   (`0x3283b04`), `TaskAwaiter.GetResult` (`0x3283bd0`),
   `AsyncTaskMethodBuilder.SetResult` (`0x32849c0`),
   `AsyncTaskMethodBuilder.SetException` (`0x3284a64`) — os dois
   últimos mscorlib, os dois primeiros QA RTA. Nenhum deles é código
   de jogo.
5. **Helpers de runtime `0x1b88xxx` (10 sites)** — `0x1b886e8` ×2
   (lazy class-init), `0x1b88694` ×1 (write barrier), `0x1b8885c` ×3
   (caminho de exceção), `0x1b88980` ×1 (caminho de falha/nulo),
   `0x1b886fc` ×2 e `0x1b88dac` ×1 (entradas de jump table). Papéis
   por forma, como no piloto; internos não medidos.
6. **Trampolins GOT resolvidos (5 sites)** — mesma resolução do
   irmão `0200141b` via `.rela.plt` do `libil2cpp.so`:
   `0x3f939e0` → `__cxa_begin_catch`, `0x3f939f0` (×2) →
   `__cxa_end_catch`, `0x3f93aa0` → `__cxa_allocate_exception`,
   `0x3f93ab0` → `__cxa_throw` — helpers de exceção do C++ ABI,
   não código de jogo.
7. **Alvos NÃO identificados (3 distintos, 3 sites)** —
   `0x24d14b4` ×1 (entrada de função real: prólogo `str x30` e
   `ldr x8,[x3,#0x38]`; sem acerto em `.dynsym`, verificado nesta
   rodada; chamado no ponto de suspensão com builder/awaiter/
   state machine — posição compatível com maquinaria de awaiter,
   **não provado**), `0x1c4d150` ×1 (entrada de função real,
   `paciasp` + prólogo; sem nome — mesmo alvo do irmão `0200141b`),
   `0x1914dc0` ×1 (bytes no file offset `0x1910dc0` não desmontam
   como AArch64; região de alta entropia `0x1914d6c..0x1922000`,
   medida na rodada do irmão `0200141b`).
8. **Fluxo observado (só forma, sem contrato semântico)** —
   entrada com prólogo e guarda lazy-init (2× `BL 0x1b886e8`);
   despacho por estado em `0x2236754` (`cbz w8` → estado 0 em
   `0x22367d0`, caminho de retomada; qualquer outro estado cai no
   caminho de entrada em `0x2236760`). Caminho de entrada
   (`0x2236760`): `BL` factory do enumerador irmão `0200141e`
   (`0x2236498`), `BL Run` (`0x2236254`), null → helper
   `0x1b88980`; `GetAwaiter`/`get_IsCompleted`; já completo →
   `0x22367e4`. Ponto de suspensão (`0x2236788`): estado 0, awaiter
   em `+0x20` com write barrier, checagem de tipo do builder,
   `BL 0x24d14b4`, epílogo. Retomada (`0x22367d0`): restaura o
   awaiter de `+0x20`, estado −1, `GetResult` (`0x3283bd0`),
   estado −2, `SetResult` (`0x32849c0`), epílogo. Epílogo
   `0x2236814..0x223681c`: restore + o único RET. Handler
   compartilhado `0x223683c`: mesma forma do irmão `0200141b`
   (`__cxa_*`, `SetException` identificado, e no fim
   `BL 0x1c4d150` + `BL 0x1914dc0`). **Esta máquina mede o funil de
   acionamento dos enumeradores irmãos**: ela cria o enumerador
   `0200141e` e o passa a `Run()` — evidência de acionamento
   downstream, não de quem chama `WaitEndOfFrame()`.
9. **.cs do dono — EXISTE e foi lido** —
   `RTATaskCoroutineBridge.cs` (4.792 bytes, SHA
   `c33931152498c2407e302ef67ace852b425341e9b6e5ba51ba861ac241ee1ad3`,
   mesmo arquivo dos irmãos): namespace `PWC.QA.RTA` (linha 1),
   `public static class RTATaskCoroutineBridge` (linha 3). Struct
   `<WaitEndOfFrame>d__3` (linhas 80–91): campos `<>1__state`
   (`int`, linha 82, offset `0x0`), `<>t__builder`
   (`AsyncTaskMethodBuilder`, linha 83, offset `0x8`), `<>u__1`
   (`TaskAwaiter`, linha 84, offset `0x20`) — offsets exibidos pelo
   Cpp2IL, não verificados contra metadados. `MoveNext()` vazio
   (linha 86), `SetStateMachine` `[DebuggerHidden]` (linhas 88–89).
   Função de início `WaitEndOfFrame()` (linhas 160–161) com
   `[AsyncStateMachine(typeof(<WaitEndOfFrame>d__3))]`, `public
   static`, retorna `Task`. A mesma classe contém `Run` (linha 158)
   e os irmãos deste lote. **Nenhuma menção a `StartCoroutine` em
   todo o arquivo** (grep: 0). Nenhum caller visível.
10. **Inventário de corrotinas** — `out/recon/tasks/T032/coroutines.jsonl`
    (87.603 bytes, SHA `cd2f04fb…`, igual ao `input_ref` da fila):
    entrada **bate** com este filho (dono, método `WaitEndOfFrame`,
    state machine `<WaitEndOfFrame>d__3`, vaddr `0x2236714`, 460
    bytes, `wait_calls: []`, `callee_count: 2` — os 2 são a factory
    e o `Run`; o censo completo lista 25 call sites).
11. **Fila (rev 2210)** — registro lido em `tasks_main.json` (SHA
    `c1c36dfa…`): estado `pending`, dependências
    `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`,
    `scope.reason`: "Existing explicit QA/automation/lobby exclusion;
    retain inventory and review dependencies." Lido apenas; não
    modificado.
12. **Exclusão documentada (cheque d fecha)** —
    `docs/RECON_COROUTINES.md` linha 28: "As 80 corrotinas de
    QA/automacao (`PWC.QA.*`, `RTA*`) e as demos de lobby
    (`LobbyHelloWorld`) ficam **excluidas da reimplementacao**."
    (8.909 bytes, SHA `763bf4e8…`, igual ao `input_ref` da fila).
    O dono `PWC.QA.RTA` cai exatamente nessa exclusão.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo: status, 110 instr., 460 B, método, janela | `out/recon/t026-flow-census/02001420.json` | `e99d9d14…` |
| Bin + desassembly (esta rodada) | `out/recon/t026-flow-census/02001420.bin` + `02001420.asm.txt` | `f89ec43b…` / `d6488a44…` |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine | `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTATaskCoroutineBridge.cs` | `c3393115…` |
| Exclusão QA/RTA documentada, linha 28 | `docs/RECON_COROUTINES.md` | `763bf4e8…` |
| Entrada do inventário (bate com o filho) | `out/recon/tasks/T032/coroutines.jsonl` | `cd2f04fb…` |
| Prólogo de `0x24d14b4`, `.dynsym` sem acerto | `il2cpp_in/libil2cpp.so` | `b63661fa…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-20-24/tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Aceite do filho / escopo do lote 24 | `batch-20-24/specs_batch-24.json` | lido |
| Base (HEAD, revisão, PR #204 aberta) | `batch-20-24/BASE_NOTE.md` | lido |

SHAs dos inputs externos fixados: `global-metadata.dat`
`1ea14cf5…` (404), `metadata_methods.jsonl` `7d6a73ce…` (404).
`loading_fade_contract.json` não foi consultado nesta rodada.

## A checagem central, por item

- **(a) callees alcançam código de jogo? — NÃO FECHA.** 7 sites
  identificados (factory + `Run` QA; 5 mscorlib incl. `SetResult`/
  `SetException`) e 5 sites resolvidos para helpers `__cxa_*` não
  são código de jogo; mas 3 alvos distintos (`0x24d14b4`,
  `0x1c4d150`, `0x1914dc0`) seguem sem identidade, incluindo
  `0x1914dc0` (alvo indecodificável). A forma (posições de
  awaiter/builder) é compatível com maquinaria async, mas forma não
  é prova.
- **(b) acionada por código de jogo ou só pelo harness de QA? —
  NÃO FECHA.** Esta máquina mede o funil downstream (cria o
  enumerador `0200141e` e o passa a `Run()`), mas quem chama
  `WaitEndOfFrame()` não foi medido, e não existe índice de call
  graph local.
- **(c) tipos/campos compartilhados com sistemas de jogo? —
  FECHA.** Só `<>1__state` (`int`), `<>t__builder`
  (`AsyncTaskMethodBuilder`) e `<>u__1` (`TaskAwaiter`); nenhum
  tipo de jogo.
- **(d) motivo registrado bate com bytes + .cs? — FECHA.** Dono
  `PWC.QA.RTA`, exclusão documentada em `RECON_COROUTINES.md:28`,
  motivo da fila idêntico.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — identidade dos 3 alvos `BL` sem metadados (`0x24d14b4`,
  `0x1c4d150`, `0x1914dc0`). Resolve com:
  `metadata_methods.jsonl` + `global-metadata.dat` (404, só no
  PC/Drive).
- **U2** — o que faz a chamada a `0x1914dc0` (alvo estaticamente
  indecodificável).
- **U3** — entrada/acionamento: quem chama `WaitEndOfFrame()`, em
  que timing, e se algo no jogo aciona a máquina.
- **U4** — regiões completas de exceção e corpos completos
  (`complete_body_proven=false`).
- **U5** — internos dos 6 helpers de runtime `0x1b88xxx`.
- **U6** — `.ctor`/Dispose/`SetStateMachine` sem janelas medidas.
- **U7 — dependências T022/T023/T024/T025**: T024 sem reconciliação
  e T025 parcial (blockers do aceite do pai); T022/T023 não
  examinados. A certificação final depende deles; o trabalho
  delimitado **não** esperou a conclusão deles.
- **U8** — cobertura global: este registro cobre exatamente 1 das
  449 máquinas.

## Divergências encontradas

- **D1** — a spec diz `libil2cpp.so` "404 on main" em
  `out/recon/il2cpp/libil2cpp.so`. O caminho está mesmo 404, mas o
  arquivo ESTÁ no repo em `il2cpp_in/libil2cpp.so` (commit d59ef7f3,
  200, 74.680.624 bytes, SHA `b63661fa…`, verificado por download na
  rodada do irmão `0200141b` deste lote). Caminho da spec
  desatualizado; a ausência no caminho antigo está correta.
- **D2** — não é divergência: 115 instruções desmontadas vs 110
  alcançáveis no censo = os 5 stubs `b #0x223683c` inalcançáveis;
  os conjuntos alcançáveis batem 110/110.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este
  registro **ainda não passou por revisão independente** — o done
  deste filho depende dela, e o aceite do pai (T026) continua
  bloqueado por T024/T025 e pelos demais blockers.
- O aceite do pai **não** está atendido: este registro é um veredito
  parcial de exclusão, não um contrato de lifecycle. A exclusão
  está documentada e os cheques (c)/(d) fecham, mas a prova de que
  ela não esconde dependência exigida **não** foi feita: faltam os
  cheques (a) e (b), que dependem dos metadados ausentes (U1/U7) e
  de um índice de call graph hoje ausente (U3).
- Nota de ligação entre irmãos: o veredito do `0200141e` registra
  que nenhum caller de `WaitEndOfFrame()` foi medido; esta máquina
  (`02001420`) mede o funil downstream (factory + `Run`), mas não
  os callers de `WaitEndOfFrame()` — as duas lacunas são
  complementares, não a mesma prova.
- O `libil2cpp.so` baixado para as checagens somente-leitura na
  rodada do irmão `0200141b` foi mantido na área de evidência do
  lote 24 para os demais filhos e será removido ao fim do lote.
