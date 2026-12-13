# Notas — T026/STATE_MACHINE/0200141e (filho 2/5 do lote 24)

Máquina: `<<WaitEndOfFrame>g__EndOfFrame|3_0>d`, typedef 5148, token
`0x0200141e`, dono `PWC.QA.RTA.RTATaskCoroutineBridge`. Base: fila
revisão 2210, main HEAD `5b583264`, filho em estado `pending`,
disposição `excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: PARTIAL — a revisão da exclusão não fecha.**
`hidden_dependency_proof: NOT PROVEN`. Os cheques (a), (c) e (d)
fecham — todos os 4 call sites estão identificados ou classificados,
sem código de jogo; a máquina não guarda tipos de jogo; o motivo de
exclusão bate com o dono e com a exclusão documentada de QA/RTA. Mas
o cheque (b) não fecha: nenhum caller dos entry points públicos de
QA (`WaitEndOfFrame()`, `Run()`) foi estabelecido nesta rodada, e não
existe índice de call graph local para provar que código de jogo
nunca aciona a máquina. O filho segue pending. Nenhum contrato de
lifecycle foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `out/recon/t026-flow-census/0200141e.json` (8.868 bytes,
   SHA `3ff07d49a9283efb51b5dbd39f2622e96873a5cdaf536ada26bd7154103e4439`,
   igual à spec): status `bounded_flow_only`, `semantic_completion:
   false`, `can_accept_machine: false`, `scope_disposition:
   excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 29123, token `0x060071c4`, rid 29124,
   slot 6, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x223659c`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de
   inspeção `0x223659c..0x2236630`, 148 bytes, `next_metadata_start
   0x2236630`, `capped: false`, `complete_body_proven: false`.
   Fluxo: 37 instruções alcançáveis, 40 arestas (35 fallthrough +
   4 taken + 1 RET), 4 calls, `unknown_control: []`,
   `exception_edges_recovered: false`.
2. **Bin do censo** — `out/recon/t026-flow-census/0200141e.bin`
   (148 bytes, SHA
   `77e24341fd7b8752589e4090962f4403bea60432304939fd67ea4e0e9bb06160`,
   igual a `inspection.sha256`): desmontado nesta rodada com
   **capstone 5.0.7** (ferramenta de sistema — não é código do repo).
   Desassembly salvo em `0200141e.asm.txt` (SHA
   `39ac90fed7eb6a4c06827651881e6c0d9a5e5abf7dda205572607de7b9f90651`).
   Cruzamento com o censo: **37/37 endereços alcançáveis, 4/4 calls,
   4/4 taken edges idênticos; 0 instruções fora do conjunto
   alcançável**. **RET: exatamente 1**, em `0x223662c`, nomeado
   separadamente e nunca contado como taken (contagem strict:
   35 fallthrough + 4 taken + 1 RET = 40).
3. **file_offset (delta re-derivado do próprio filho)** — este censo
   tem UM único `metadata_target`
   (`UnityEngine.WaitForEndOfFrame..ctor`, vaddr `0x3cd11b4` →
   file_offset `0x3ccd1b4`, delta `0x4000`). Sinalizado
   explicitamente: delta de um alvo só, consistente com o delta do
   lote `0x4000` (7 alvos no censo do irmão `0200141b` nesta mesma
   leva). `MoveNext`: vaddr `0x223659c` → file_offset `0x223259c`.
   O mesmo delta foi aplicado a cada entrada de `calls[]` (verbatim
   para o alvo com metadados, derivado para os demais).
4. **Callees — todos contabilizados (4 sites)** —
   `UnityEngine.WaitForEndOfFrame..ctor` (`UnityEngine.CoreModule.dll`,
   `0x3cd11b4`, def idx 87099, token `0x060007e3`) e os helpers de
   runtime `0x1b886e8` ×1 (lazy class-init), `0x1b88970` ×1
   (alocação), `0x1b88694` ×1 (write barrier). Nenhum alvo sem
   identidade; nenhum código de jogo.
5. **Fluxo observado (só forma, sem contrato semântico)** —
   entrada com prólogo e guarda lazy-init (1× `BL 0x1b886e8`);
   despacho por estado em `0x22365c8` (`ldr w8,[x19,#0x10]`;
   `cmp #1, b.eq` → estado 1 em `0x223661c`; `cbnz` → qualquer
   outro estado em `0x2236624`; estado 0 por fall-through). Estado 0
   (`0x22365dc`): estado −1, aloca um `WaitForEndOfFrame`
   (`BL 0x1b88970`, `.ctor 0x3cd11b4`), guarda em `+0x18` (Current)
   com write barrier, estado 1, `w0=1`, epílogo compartilhado.
   Estado 1 (`0x223661c`): estado −1, epílogo com `w0=0`. Outros
   estados: epílogo com `w0=0`, sem escrita de estado. Epílogo
   `0x2236624..0x223662c`: restore de registradores + o único RET.
6. **.cs do dono — EXISTE e foi lido** —
   `RTATaskCoroutineBridge.cs` (4.792 bytes, SHA
   `c33931152498c2407e302ef67ace852b425341e9b6e5ba51ba861ac241ee1ad3`):
   namespace `PWC.QA.RTA` (linha 1), `public static class
   RTATaskCoroutineBridge` (linha 3). Classe
   `<<WaitEndOfFrame>g__EndOfFrame|3_0>d` (linhas 6–40): só dois
   campos, `<>1__state` (`int`, linha 8, offset `0x10`) e
   `<>2__current` (`object`, linha 9, offset `0x18`) — offsets
   exibidos pelo Cpp2IL, não verificados contra metadados.
   `MoveNext()` vazio (linha 26), `.ctor` `[DebuggerHidden]`
   (linha 24), ambos os `get_Current` `[DebuggerHidden]` (linhas
   29/32), `Reset` (35) e `Dispose` (38) `[DebuggerHidden]`, e as
   propriedades `Current` com `Length: 8` (linhas 11/18). Função de
   início (linhas 148–150): `[CompilerGenerated]` +
   `[IteratorStateMachine(typeof(<<WaitEndOfFrame>g__EndOfFrame|3_0>d))]`,
   `internal static IEnumerator <WaitEndOfFrame>g__EndOfFrame|3_0()`.
   A mesma classe contém `_runner` (`RTACoroutineRunner`, linha
   146), `EnsureRunner_Internal` (156), `Run(IEnumerator)` (158),
   `WaitEndOfFrame()` (160–161), `WaitNextFrame()` (163–164) e
   `Wrapper_Internal` (166–167), além das máquinas irmãs deste lote
   (`0200141f` linhas 43–77, `02001420` linhas 80–91, `02001421`
   linhas 94–105). **Nenhuma menção a `StartCoroutine` em todo o
   arquivo** (grep: 0) — o campo `_runner` sugere acionamento pelo
   runner do engine, mas nada no arquivo mostra como, ou se, a
   máquina é acionada. Nenhum caller visível: o arquivo contém só
   `RTATaskCoroutineBridge` e suas máquinas aninhadas.
7. **Inventário de corrotinas** — `out/recon/tasks/T032/coroutines.jsonl`
   (87.603 bytes, SHA `cd2f04fb…`, igual ao `input_ref` da fila):
   **nenhuma entrada para este enumerador interno**; as 3 linhas de
   `RTATaskCoroutineBridge` cobrem só os wrappers async
   (`<WaitEndOfFrame>d__3` vaddr `0x2236714`, `<WaitNextFrame>d__4`
   vaddr `0x2236948`, `<Wrapper_Internal>d__5` vaddr `0x2236b80`).
   Não acrescenta nada a este filho.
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
| Censo: status, 37 instr., 148 B, método, janela | `out/recon/t026-flow-census/0200141e.json` | `3ff07d49…` |
| Bin + desassembly (esta rodada) | `out/recon/t026-flow-census/0200141e.bin` + `0200141e.asm.txt` | `77e24341…` / `39ac90fe…` |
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

- **(a) callees alcançam código de jogo? — FECHA.** 4/4 sites
  contabilizados: `WaitForEndOfFrame..ctor` (UnityEngine) + 3
  helpers compartilhados de runtime (`0x1b886e8`, `0x1b88970`,
  `0x1b88694`, mesmos endereços e papéis do piloto e do irmão
  `0200141b`). Nenhum alvo sem identidade, nenhum código de jogo.
- **(b) acionada por código de jogo ou só pelo harness de QA? —
  NÃO FECHA.** O funil de acionamento é declarado no `.cs`
  (função local dentro de `WaitEndOfFrame()`, classe do bridge com
  `_runner`/`Run`), mas a aresta de chamada e os callers dos entry
  points públicos (`WaitEndOfFrame()`, `WaitNextFrame()`, `Run()`)
  não foram medidos, e não existe índice de call graph local.
  Acionamento por código de jogo não pode ser mostrado nem excluído.
- **(c) tipos/campos compartilhados com sistemas de jogo? —
  FECHA.** Só `<>1__state` (`int`) e `<>2__current` (`object`, o
  yield do engine); nenhum tipo de jogo.
- **(d) motivo registrado bate com bytes + .cs? — FECHA.** Dono
  `PWC.QA.RTA`, exclusão documentada em `RECON_COROUTINES.md:28`,
  motivo da fila idêntico.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U7)

- **U1** — entrada/acionamento: quem chama os entry points
  públicos de QA, em que timing, e se algo no jogo aciona a
  máquina. Resolve com: índice de call graph
  (`metadata_methods.jsonl` + call sites, ausentes) + observação
  em runtime.
- **U2** — internos dos 3 helpers de runtime `0x1b88xxx`.
- **U3** — semântica do engine para o `WaitForEndOfFrame` e para o
  runner que aciona o enumerador.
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
- Nenhuma outra divergência: censo == desassembly em todos os
  cruzamentos (37/37 endereços, 4/4 calls, 4/4 taken, 0 extra).

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este
  registro **ainda não passou por revisão independente** — o done
  deste filho depende dela, e o aceite do pai (T026) continua
  bloqueado por T024/T025 e pelos demais blockers.
- O aceite do pai **não** está atendido: este registro é um veredito
  parcial de exclusão, não um contrato de lifecycle. Três dos quatro
  cheques fecham e todos os callees estão identificados, mas a prova
  de que a exclusão não esconde dependência exigida **não** foi feita
  por inteiro: falta o cheque (b), que depende de um índice de call
  graph hoje ausente (U1/U6).
- O `libil2cpp.so` baixado para as checagens somente-leitura na
  rodada do irmão `0200141b` foi mantido na área de evidência do
  lote 24 para os demais filhos e será removido ao fim do lote.
