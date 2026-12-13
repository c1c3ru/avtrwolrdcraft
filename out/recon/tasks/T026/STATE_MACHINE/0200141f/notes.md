# Notas — T026/STATE_MACHINE/0200141f (filho 3/5 do lote 24)

Máquina: `<<WaitNextFrame>g__EndOfFrame|4_0>d`, typedef 5149, token
`0x0200141f`, dono `PWC.QA.RTA.RTATaskCoroutineBridge`. Base: fila
revisão 2210, main HEAD `5b583264`, filho em estado `pending`,
disposição `excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: PARTIAL — a revisão da exclusão não fecha.**
`hidden_dependency_proof: NOT PROVEN`. Os cheques (a), (c) e (d)
fecham — o único call site é o write barrier de runtime, sem código
de jogo; a máquina não guarda tipos de jogo; o motivo de exclusão
bate com o dono e com a exclusão documentada de QA/RTA. Mas o cheque
(b) não fecha: nenhum caller dos entry points públicos de QA
(`WaitNextFrame()`, `Run()`) foi estabelecido nesta rodada, e não
existe índice de call graph local para provar que código de jogo
nunca aciona a máquina. O filho segue pending. Nenhum contrato de
lifecycle foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `out/recon/t026-flow-census/0200141f.json` (5.154 bytes,
   SHA `16cd1336e4b7fb61d3f741c47901721e35c5fc22ac8ccd8afe0d263c6a01fb43`,
   igual à spec): status `bounded_flow_only`, `semantic_completion:
   false`, `can_accept_machine: false`, `scope_disposition:
   excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 29129, token `0x060071ca`, rid 29130,
   slot 6, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x223667c`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de
   inspeção `0x223667c..0x22366cc`, 80 bytes, `next_metadata_start
   0x22366cc`, `capped: false`, `complete_body_proven: false`.
   Fluxo: 20 instruções alcançáveis, 22 arestas (18 fallthrough +
   3 taken + 1 RET), 1 call, `unknown_control: []`,
   `exception_edges_recovered: false`. **ZERO `metadata_targets`**
   neste censo (ver item 3).
2. **Bin do censo** — `out/recon/t026-flow-census/0200141f.bin`
   (80 bytes, SHA
   `fbc054a00800e2181ba2703596f4a213a5e42b5f8eed9fe379b131b3b97cec80`,
   igual a `inspection.sha256`): desmontado nesta rodada com
   **capstone 5.0.7** (ferramenta de sistema — não é código do repo).
   Desassembly salvo em `0200141f.asm.txt` (SHA
   `0035ca1b0082eecd11045468db93fe91034e24a37c6388493e3b49e4e3041c65`).
   Cruzamento com o censo: **20/20 endereços alcançáveis, 1/1 call,
   3/3 taken edges idênticos; 0 instruções fora do conjunto
   alcançável**. **RET: exatamente 1**, em `0x22366c8`, nomeado
   separadamente e nunca contado como taken (contagem strict:
   18 fallthrough + 3 taken + 1 RET = 22).
3. **file_offset (delta julgado pelo lote, sinalizado)** — este censo
   tem ZERO `metadata_targets`; o delta `0x4000` foi julgado a
   partir do lote (7 alvos no censo do irmão `0200141b` e 1 no do
   irmão `0200141e`, todos `0x4000`), conforme a regra da tarefa.
   `MoveNext`: vaddr `0x223667c` → file_offset `0x223267c`. O mesmo
   delta foi aplicado ao único `calls[]`.
4. **Callee — um só (1 site)** — `BL 0x1b88694` em `0x22366ac`
   (write barrier, helper compartilhado de runtime). Nenhuma
   alocação, nenhuma chamada a `.ctor` do engine, nenhum alvo sem
   identidade, nenhum código de jogo.
5. **Fluxo observado (só forma, sem contrato semântico)** —
   entrada com prólogo; **sem guarda lazy-init nesta janela**
   (diferente do irmão `0200141e`: não há load de flag nem
   `BL 0x1b886e8` antes do load de estado — registrado só como forma
   observada). Despacho por estado em `0x2236680`
   (`ldr w8,[x0,#0x10]`; `cmp #1, b.eq` → estado 1 em `0x22366bc`;
   `cbnz` → qualquer outro estado em `0x22366c4`; estado 0 por
   fall-through). Estado 0 (`0x2236698`): `Current` (`+0x18`) = null
   (`str xzr` com write-back), estado −1 (`stur w8,[x0,#-8]`,
   `x0` = objeto+`0x18`), write barrier (`BL 0x1b88694`), estado 1,
   `w0=1`, epílogo compartilhado. Estado 1 (`0x22366bc`): estado −1,
   epílogo com `w0=0`. Outros estados: epílogo com `w0=0`, sem
   escrita de estado. Epílogo `0x22366c4..0x22366c8`: restore de
   registradores + o único RET.
6. **.cs do dono — EXISTE e foi lido** —
   `RTATaskCoroutineBridge.cs` (4.792 bytes, SHA
   `c33931152498c2407e302ef67ace852b425341e9b6e5ba51ba861ac241ee1ad3`,
   mesmo arquivo do irmão `0200141e`): namespace `PWC.QA.RTA`
   (linha 1), `public static class RTATaskCoroutineBridge` (linha 3).
   Classe `<<WaitNextFrame>g__EndOfFrame|4_0>d` (linhas 43–77): só
   dois campos, `<>1__state` (`int`, linha 45, offset `0x10`) e
   `<>2__current` (`object`, linha 46, offset `0x18`) — offsets
   exibidos pelo Cpp2IL, não verificados contra metadados.
   `MoveNext()` vazio (linha 63), `.ctor` `[DebuggerHidden]`
   (linha 61), ambos os `get_Current` `[DebuggerHidden]` (linhas
   66/69), `Reset` (72) e `Dispose` (75) `[DebuggerHidden]`, e as
   propriedades `Current` com `Length: 8` (linhas 48/55). Função de
   início (linhas 152–154): `[CompilerGenerated]` +
   `[IteratorStateMachine(typeof(<<WaitNextFrame>g__EndOfFrame|4_0>d))]`,
   `internal static IEnumerator <WaitNextFrame>g__EndOfFrame|4_0()`.
   A mesma classe contém `_runner` (`RTACoroutineRunner`, linha
   146), `EnsureRunner_Internal` (156), `Run(IEnumerator)` (158),
   `WaitEndOfFrame()` (160–161), `WaitNextFrame()` (163–164) e
   `Wrapper_Internal` (166–167). **Nenhuma menção a `StartCoroutine`
   em todo o arquivo** (grep: 0). Nenhum caller visível: o arquivo
   contém só `RTATaskCoroutineBridge` e suas máquinas aninhadas.
7. **Inventário de corrotinas** — `out/recon/tasks/T032/coroutines.jsonl`
   (87.603 bytes, SHA `cd2f04fb…`, igual ao `input_ref` da fila):
   **nenhuma entrada para este enumerador interno**; as 3 linhas de
   `RTATaskCoroutineBridge` cobrem só os wrappers async. Não
   acrescenta nada a este filho.
8. **Fila (rev 2210)** — registro lido em `tasks_main.json` (SHA
   `c1c36dfa…`): estado `pending`, dependências
   `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`,
   `scope.reason`: "Existing explicit QA/automation/lobby exclusion;
   retain inventory and review dependencies." Lido apenas; não
   modificado.
9. **Exclusão documentada (cheque d fecha)** —
   `docs/RECON_COROUTINES.md` linha 28: "As 80 corrotinas de
   QA/automacao (`PWC.QA.*`, `RTA*`) e as demos de lobby
   (`LobbyHelloWorld`) ficam **excluidas da reimplementacao**."
   (8.909 bytes, SHA `763bf4e8…`, igual ao `input_ref` da fila).
   O dono `PWC.QA.RTA` cai exatamente nessa exclusão.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo: status, 20 instr., 80 B, método, janela, 0 metadados | `out/recon/t026-flow-census/0200141f.json` | `16cd1336…` |
| Bin + desassembly (esta rodada) | `out/recon/t026-flow-census/0200141f.bin` + `0200141f.asm.txt` | `fbc054a0…` / `0035ca1b…` |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine | `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTATaskCoroutineBridge.cs` | `c3393115…` |
| Exclusão QA/RTA documentada, linha 28 | `docs/RECON_COROUTINES.md` | `763bf4e8…` |
| Sem entrada para o enumerador interno | `out/recon/tasks/T032/coroutines.jsonl` | `cd2f04fb…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-20-24/tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Aceite do filho / escopo do lote 24 | `batch-20-24/specs_batch-24.json` | lido |
| Base (HEAD, revisão, PR #204 aberta) | `batch-20-24/BASE_NOTE.md` | lido |

SHAs dos inputs externos fixados: `global-metadata.dat`
`1ea14cf5…` (404), `metadata_methods.jsonl` `7d6a73ce…` (404).
`loading_fade_contract.json` não foi consultado nesta rodada.

## A checagem central, por item

- **(a) callees alcançam código de jogo? — FECHA.** 1/1 site
  contabilizado: write barrier (`0x1b88694`, helper compartilhado
  de runtime, mesmo endereço e papel do piloto e dos irmãos
  `0200141b`/`0200141e`). Nenhum alvo sem identidade, nenhum
  código de jogo, nenhuma alocação, nenhuma chamada ao engine.
- **(b) acionada por código de jogo ou só pelo harness de QA? —
  NÃO FECHA.** O funil de acionamento é declarado no `.cs`
  (função local dentro de `WaitNextFrame()`, classe do bridge com
  `_runner`/`Run`), mas a aresta de chamada e os callers dos entry
  points públicos (`WaitEndOfFrame()`, `WaitNextFrame()`, `Run()`)
  não foram medidos, e não existe índice de call graph local.
  Acionamento por código de jogo não pode ser mostrado nem excluído.
- **(c) tipos/campos compartilhados com sistemas de jogo? —
  FECHA.** Só `<>1__state` (`int`) e `<>2__current` (`object`,
  com null no caminho do estado 0); nenhum tipo de jogo.
- **(d) motivo registrado bate com bytes + .cs? — FECHA.** Dono
  `PWC.QA.RTA`, exclusão documentada em `RECON_COROUTINES.md:28`,
  motivo da fila idêntico.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U7)

- **U1** — entrada/acionamento: quem chama os entry points
  públicos de QA, em que timing, e se algo no jogo aciona a
  máquina. Resolve com: índice de call graph
  (`metadata_methods.jsonl` + call sites, ausentes) + observação
  em runtime.
- **U2** — internos do write barrier `0x1b88694`.
- **U3** — semântica do engine para o yield null e para o runner
  que aciona o enumerador.
- **U4** — `.ctor`/Dispose/Current/Reset sem janelas medidas.
- **U5** — regiões completas de exceção e corpos completos
  (`complete_body_proven=false`).
- **U6 — dependências T022/T023/T024/T025**: T024 sem reconciliação
  e T025 parcial (blockers do aceite do pai); T022/T023 não
  examinados. A certificação final depende deles; o trabalho
  delimitado **não** esperou a conclusão deles.
- **U7** — cobertura global: este registro cobre exatamente 1 das
  449 máquinas.

## Divergências encontradas

- **D1** — a spec diz `libil2cpp.so` "404 on main" em
  `out/recon/il2cpp/libil2cpp.so`. O caminho está mesmo 404, mas o
  arquivo ESTÁ no repo em `il2cpp_in/libil2cpp.so` (commit d59ef7f3,
  200, 74.680.624 bytes, SHA `b63661fa…`, verificado por download na
  rodada do irmão `0200141b` deste lote). Caminho da spec
  desatualizado; a ausência no caminho antigo está correta.
- **D2** — não é divergência, mas sinalizado explicitamente
  conforme a regra da tarefa: este censo tem ZERO
  `metadata_targets`; o delta `0x4000` do `file_offset` foi julgado
  pelo lote (7 alvos em `0200141b`, 1 em `0200141e`), não fixado
  pelo próprio censo do filho.
- Nenhuma outra divergência: censo == desassembly em todos os
  cruzamentos (20/20 endereços, 1/1 call, 3/3 taken, 0 extra).

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este
  registro **ainda não passou por revisão independente** — o done
  deste filho depende dela, e o aceite do pai (T026) continua
  bloqueado por T024/T025 e pelos demais blockers.
- O aceite do pai **não** está atendido: este registro é um veredito
  parcial de exclusão, não um contrato de lifecycle. Três dos quatro
  cheques fecham e o único callee está identificado, mas a prova de
  que a exclusão não esconde dependência exigida **não** foi feita
  por inteiro: falta o cheque (b), que depende de um índice de call
  graph hoje ausente (U1/U6).
- O `libil2cpp.so` baixado para as checagens somente-leitura na
  rodada do irmão `0200141b` foi mantido na área de evidência do
  lote 24 para os demais filhos e será removido ao fim do lote.
