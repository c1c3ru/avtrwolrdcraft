# Adjudicação — padrão de veredito "done" (sub-lote 12, lote 3, T026)

- **Adjudicador:** independente (não autor dos contratos, não revisor do sub-lote 12)
- **Data:** 2026-12-12
- **Conflito:** o revisor do sub-lote 12 deu accept-partial aos 10 done-candidatos,
  sob a regra de rigor "Dispose/Current/Reset/fábrica não medidos + unknowns abertos
  → nunca accept", e alegou que o padrão citado pelos trabalhadores
  ("merged done-child standard, cf. 0200019d") é insuficiente porque
  "0200019d foi ele próprio rejeitado na revisão do lote 4 e nada nesta rodada o
  estabelece como done na main".
- **Método:** downloads frescos da main via `raw.githubusercontent.com`, um arquivo
  por vez, com pausa (zero 429s); nenhum clone; nenhum script do repo executado;
  nenhum contrato ou veredito editado; nenhuma escrita no GitHub.
  Scripts desta adjudicação: `adjudication_fetch_sb12.py`,
  `adjudication_extract_sb12.py`, `adjudication_summary_sb12.py`;
  saídas: `_adj_sb12/adjudication_fetch_log.json`,
  `_adj_sb12/adjudication_summary.json`, `_adj_sb12/adjudication_extract_out.txt`.
- **Base fresca (esta rodada):** `reports/recon/tasks.json` da main —
  **4.567.858 bytes, SHA-256
  `c1c36dfa866ce0aaa4a4bcc7ae97f07bc152894848877392c062419e9b61ebdd`,
  revisão 2210** — idêntica à base do revisor do sub-lote 12 (sem drift).

## 1. O contrato mergeado de 0200019d NA MAIN — medido nesta rodada

Arquivo: `out/recon/tasks/T026/STATE_MACHINE/0200019d/result.json`
(54.602 bytes, SHA-256 `acc645119c2f7e60b70c87bf8bfb897f64b2106588a2469fafd24f69a5e0ee1b`,
baixado fresco da main nesta rodada).

### 1.1 Estado na fila (tasks.json fresco, rev 2210)

| campo | valor medido |
|---|---|
| `T026/STATE_MACHINE/0200019d.state` | **`done`** |
| `review.verdict` | **`accept`** |
| `review.reviewer` | `independent-review-batch4 (T026 lote 4, sub-lote 14)` |
| `review.note` | "Lote 4 do T026 (2026-12-12): contrato temporal do recorte aceito na revisão independente após fix-up + re-revisão. 9 transições; 11 unknowns (U1–U11) incluindo dependências T024/T025 (U9); semantic_completion=false; aceite do pai T026 NÃO atendido. Vereditos em reports/recon/review_sub-batch-14.json e reports/recon/rereview_sub-batch-14.json." |
| `attempts[0]` | `batch4-t026-0200019d`, state `done`, note "contrato temporal do recorte verificado + revisão independente (accept após fix-up + re-revisão)" |

### 1.2 Perfil de lacunas do contrato mergeado (citações exatas)

| campo | valor medido |
|---|---|
| `semantic_completion` | `false` |
| `complete_body_proven` (todas as 7 janelas + crosscheck) | `false` em `flow_census_crosscheck`, `ctor`, `current`, `dispose`, `generic_current`, `move`, `reset` |
| `flow_census_crosscheck.status` | `bounded_flow_only` |
| `methods.ctor/.current/.dispose/.generic_current/.reset.measured` | `false` em todos |
| `methods.dispose.note` | "Identity (name/signature) only, from the owner .cs stub (line 67); vaddr/token/bytes NOT measured in this run — no .bin/.asm.txt exists for this method." (idem para ctor/current/generic_current/reset, com suas linhas) |
| `inspection_windows.dispose.note` (idem current/generic_current/reset/ctor) | "NOT measured in this run — no .bin/.asm.txt; see methods[] entry." |
| `methods.move` | vaddr `0x23d3c38`, file_offset `0x23cfc38` (= vaddr − 0x4000, valor corrigido no fix-up) |
| `unknowns` | **11 (U1–U11)** |
| `unknowns[6]` (U7) — evidence | **"Dispose body was NOT measured in this run (no .bin/.asm.txt); StopCoroutine overload identities are known (scheduler_boundary) but their engine behavior is unobserved."** |
| `unknowns[7]` (U8) — evidence | **"No local .bin/.asm.txt exists for the factory, .ctor, Dispose, get_Current (both) or Reset; only names/signatures from the owner .cs stubs (lines 43, 49, 53, 55, 58, 61, 64, 67) and the factory signature (lines 147-148)."** |
| `unknowns[4]` (U5) | "Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window)." |
| `unknowns[8]` (U9) | "Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, …" |
| `unknowns[6]` (U7) — texto | "Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here. …" |
| `scope` | "One iterator lifecycle plus factory/StartCoroutine boundary. LOCAL CONDITIONED GRAPH ONLY: every claim below holds under the normal-return precondition for callees and inside the measured MoveNext inspection window. … Factory, .ctor, Dispose, get_Current and Reset were NOT measured in this run …" |
| `transitions` | 9 |
| `review_gate.status` (texto dentro do contrato) | "NOT YET DONE in this run — this contract is the worker output awaiting independent review." (ver §6, nota sobre texto desatualizado) |

**Conclusão da medição 1:** o perfil alegado pelo coordenador está confirmado
literalmente: o contrato mergeado e done de 0200019d tem `semantic_completion =
False`, 11 unknowns incluindo "Dispose body was NOT measured in this run" e
"No local .bin/.asm.txt exists for the factory, .ctor, Dispose, get_Current
(both) or Reset; only names/signatures", e `complete_body_proven=false` —
**e está `done` na main (rev 2210)**.

### 1.3 A história completa do 0200019d — a premissa do revisor do sub-lote 12 está errada

O revisor alegou que "0200019d foi ele próprio rejeitado na revisão do lote 4 e
nada nesta rodada o estabelece como done na main". Medido nesta rodada, a partir
de arquivos frescos da main:

- **Rodada 1** (`reports/recon/review_sub-batch-14.json`, baixado fresco:
  80.424 bytes, SHA `b9ac1ce8f1b89bb4aca5c6a507fbc237c2a0b31c25297a130615c8ae9419a29c`):
  veredito de 0200019d = **reject**, com motivo único e estreito:
  > "One systematic error, narrowly fixable: methods.move.file_offset is
  > 0x2393c38 (vaddr 0x23d3c38 - 0x40000), but the census metadata_targets pin
  > the delta 0x4000 (LoadIcon 0x23d35f4 -> 0x23cf5f4, and 9 other entries in
  > this child's own census). Correct value: 0x23cfc38. … Everything else
  > verified (284/284 addresses, 47/47 calls, 42/42 taken edges strict, all
  > citations resolve, unknowns complete)."
  A rejeição da rodada 1 foi **só o defeito numérico de file_offset** (delta
  0x40000 em vez de 0x4000). Não foi uma rejeição de rigor sobre
  Dispose/fábrica/unknowns — os checks PASS da mesma rodada 1 já registravam
  "unknowns explicit and complete (11 unknowns…); T024/T025 dependency unknowns
  present; semantic_completion=false; review_gate NOT YET DONE".
- **Re-revisão** (`reports/recon/rereview_sub-batch-14.json`, baixado fresco:
  19.020 bytes, SHA `4a6e21883837ef1c9f89652425622f044c66036929953a27ce2332fb85b308ee`):
  veredito de 0200019d = **accept**, motivo:
  > "Fix-up correct and complete: the only defect the original review found
  > (file_offset delta/value) is corrected, re-derived from the child's own
  > census, and no trace of the old value or delta remains. Child proceeds to
  > done."
  A recomendação da re-revisão: "Accept 15 children as done-ready (0200019d,
  0200019e, 020001e3, …). … all 16 contracts keep semantic_completion=false
  and the parent T026 acceptance remains NOT MET (blocked by T024/T025 and the
  remaining children)."
- **Fila (rev 2210):** 0200019d `done`, review `accept` (§1.1).

Ou seja: a rejeição citada pelo revisor do sub-lote 12 existiu, mas foi a
rodada 1 de um processo que **terminou em fix-up, re-revisão com aceite e
merge (PR #201)**. A evidência que estabelece 0200019d como done na main
estava na própria main o tempo todo (registro da fila + arquivo de re-revisão
+ contrato mergeado); o revisor do sub-lote 12 não a buscou nesta rodada.
A alegação de insuficiência do padrão citado ("cf. 0200019d") é, portanto,
**refutada por medição**.

## 2. Amostra de controle — lote 4 e piloto (mesmo perfil, todos done na main)

| filho | origem | state na fila (rev 2210) | review na fila | sem_comp | unknowns | cbp (todas as janelas) | crosscheck | Dispose/.ctor/Current/Reset medidos? |
|---|---|---|---|---|---|---|---|---|
| 0200019d | lote 4, sub-lote 14 (fresh main, SHA `acc64511…`) | done | accept (independent-review-batch4, após fix-up + re-revisão) | false | 11 (U1–U11) | false | `bounded_flow_only` | não (todos `measured=false`, "no .bin/.asm.txt") |
| 0200019e | lote 4, sub-lote 14 (fresh main, SHA `57e1b4e9…`) | done | accept (mesmo revisor/nota) | false | 11 (U1–U11; U5/U7/U8/U9 idênticos em estrutura a 0200019d) | false | `bounded_flow_only` | não (todos `measured=false`) |
| 020001e0 | lote 4, sub-lote 14 (fresh main, SHA `7fb98d93…`) | done | accept (mesmo revisor/nota; 14 transições) | false | 11 (U1–U11; U5/U7/U8/U9 idênticos em estrutura) | false | `bounded_flow_only` | não (todos `measured=false`) |
| 02000278 | piloto, lote 0 (fresh main, SHA `3eb4c173…`) | done | accept (independent-review-pilot, após fix-up + re-revisão; 12 transições) | false | 11 (U1–U11; U5 "Full exception regions and complete method bodies for all 8 windows", U8 "Internal structure of the ExecuteOnCondition wrapper, factory, ctor and Reset beyond the recorded window SHAs…", U9 T022–T025) | false (8 janelas) | `bounded_flow_only` | não (`complete_body_proven=false` em factory/start/dispose/current/reset/ctor; U8 registra factory/.ctor/Reset não medidos além dos SHAs) |

Os três controles do lote 4 e o piloto têm o **mesmo perfil de lacunas** que o
0200019d, com a mesma estrutura de unknowns (U5 = só MoveNext medido dentro da
janela; U7/U8 = Dispose/fábrica/.ctor/Current/Reset não medidos; U9 = T022–T025;
U11 = cobertura global). Todos estão `done` na main com veredito `accept` de
revisão independente registrado na fila. O padrão é, portanto, sistemático e
não um acidente de um único filho.

## 3. Os 10 done-candidatos do sub-lote 12 — medidos (contratos locais)

Arquivos: `batch-03/sub-batch-12/<token>/result.json` (+ `claim.json`,
`crosscheck.json`). Todos os 10 `claim.json` trazem o mesmo status:
> "temporal contract complete for the measured MoveNext window (dispatch fully
> resolved, no jump table, no unassigned case bodies); done-candidate on the
> merged done-child standard (cf. 0200019d: Dispose/Reset/get_Current/factory
> unmeasured, explicit unknowns); awaiting independent review before done"

### 3.1 Perfil de lacunas — tabela comparativa

| filho | sem_comp | cbp (7 janelas + crosscheck) | unknowns | U5 (só MoveNext na janela) | U6 = Dispose/Reset/get_Current/.ctor NÃO medidos | U4 = fábrica não medida | U7 = T022–T025 | U11 global | crosscheck | iw.move disassembled |
|---|---|---|---|---|---|---|---|---|---|---|
| **0200019d (mergeado, done)** | false | false | **11** | sim | sim (U8) | sim (U8) | sim (U9) | sim | bounded_flow_only | sim |
| 02000141 | false | false | 11 | sim, verbatim | sim, verbatim: "Dispose / Reset / get_Current (both) / .ctor bodies — NOT measured in this run (signatures only, from the owner .cs)." | sim ("Bodies of the managed callees (factory DoUntilTask and StartCoroutine); in particular what the factory stores into the fresh instance…") | sim | sim | bounded_flow_only | sim (46 insns, 184 B) |
| 02000142 | false | false | 11 | sim, verbatim | sim, verbatim | sim (factory DoWhileTask) | sim | sim | bounded_flow_only | sim (53 insns, 212 B) |
| 02000145 | false | false | **12** (U12 extra) | sim, verbatim | sim, verbatim | sim (factory Task) | sim | sim | bounded_flow_only | sim (45 insns, 180 B) |
| 02000146 | false | false | **12** (U12 extra) | sim, verbatim | sim, verbatim | sim (factory Task) | sim | sim | bounded_flow_only | sim (42 insns, 168 B) |
| 02000147 | false | false | **12** (U12 extra) | sim, verbatim | sim, verbatim | sim (factory WatchTask) | sim | sim | bounded_flow_only | sim (48 insns, 192 B) |
| 0200014a | false | false | 11 | sim, verbatim | sim, verbatim | sim (U4 "Factory body: what the factory stores into the fresh instance…") | sim | sim | bounded_flow_only | sim (46 insns, 184 B) |
| 02000174 | false | false | 11 | sim, verbatim | sim, verbatim | sim (U4, corpos de callees; U9 proveniência) | sim | sim | bounded_flow_only | sim (226 insns, 904 B) |
| 02000175 | false | false | 11 | sim, verbatim | sim, verbatim | sim (U4, factory Chain) | sim | sim | bounded_flow_only | sim (45 insns, 180 B) |
| 0200050f | false | false | 11 | sim, verbatim | sim, verbatim | sim (U4; U9 proveniência) | sim | sim | bounded_flow_only | sim (74 insns, 296 B) |
| 0200051c | false | false | 11 | sim, verbatim | sim, verbatim | sim (U4; U9 proveniência) | sim | sim | bounded_flow_only | sim (227 insns, 908 B) |

Detalhes verificados em todos os 10 (idênticos ao 0200019d mergeado, campo a
campo):

- `methods.dispose/.current/.generic_current/.reset/.ctor.measured = false`
  em todos; `inspection_windows.<cada um>.note` = **"NOT measured in this run
  — no .bin/.asm.txt; see methods[] entry."** — texto verbatim igual ao do
  0200019d mergeado.
- `methods.move.file_offset = vaddr − 0x4000` em todos (valores na §3.2).
- `scope` com o mesmo texto "LOCAL CONDITIONED GRAPH ONLY: every claim below
  holds under the normal-return precondition for callees and inside the
  measured MoveNext inspection window. …" em todos.
- U5 com texto verbatim igual ao do 0200019d em todos os 10: "Full exception
  regions and complete method bodies for all methods of this machine (only
  MoveNext was measured, and only inside its inspection window)."
- U7 (nos 10) = T022/T023/T024/T025 com o mesmo texto de 0200019d U9,
  incluindo "T024 is pending with 0 children (unreconciled); …".
- U11 (nos 10) = cobertura global, mesmo texto de 0200019d U11.

**Divergências aparentes (nenhuma é divergência de classe):**

- **02000145/02000146/02000147 têm 12 unknowns (U12 extra), não 11.** O U12
  é uma lacuna semântica específica do filho (02000145: "No self-completion
  and the count-boundary behavior: this machine re-arms forever…";
  02000146: "Count-boundary behavior for nrExecutions <= 0 on entry…";
  02000147: "endWhenTrue is NOT consulted on the condition-true path…").
  É da **mesma classe** que os unknowns específicos do 0200019d mergeado
  (U2 "Static identities and iTween hash meanings…", U10 "Static identities
  and float meanings…") e dos controles (0200019e U2/U10, 020001e0 U2/U10).
  O padrão mergeado tolera unknowns semânticos específicos do filho; o
  número exato (11 vs 12) não é o critério — o critério é a classe da lacuna.
- **02000174 tem `crosscheck.addresses_match = false`** (censo 167 vs linear
  226). Não é erro: o próprio `crosscheck.json` registra
  `census_incomplete_jump_table = true` e
  `jump_table_resolution` completo (tabela `0xb569cf`, bytes `00171e252c33`,
  6 corpos) com `resolved_equals_linear = true` e a nota "The 59-address gap
  is EXACTLY the 6 jump-table case bodies, resolved from the .so above;
  resolved reachable set (census + case bodies) == linear set." O revisor
  do sub-lote 12 re-mediu isso independentemente (§3.2).

### 3.2 Janela MoveNext — totalmente resolvida? (dispatch, jump table, file_offset)

O revisor do sub-lote 12 mediu a janela MoveNext de cada um dos 10
independentemente (desassembly capstone 5.0.7 dos `.bin` com SHA verificado
contra a main; contagem strict de taken edges). Os números dele, lidos
nesta adjudicação em `review_sub-batch-12.json` (checks PASS por filho):

| filho | insns (linear = asm) | calls | taken strict | RET | file_offset (= vaddr − 0x4000) | dispatch | jump table |
|---|---|---|---|---|---|---|---|
| 02000141 | 46/46 | 6/6 | 7 | 0x23bc7e8 | 0x23b8738 ✓ | cmp #1/b.eq 0x23bc778 ✓ | nenhuma |
| 02000142 | 53/53 | 7/7 | 9 | 0x23bc908 | 0x23b883c ✓ | cmp #1/b.eq 0x23bc87c ✓ | nenhuma |
| 02000145 | 45/45 | 5/5 | 6 | 0x23bca08 | 0x23b895c ✓ | cmp #1/b.eq 0x23bc99c ✓ | nenhuma |
| 02000146 | 42/42 | 5/5 | 6 | 0x23bcafc | 0x23b8a5c ✓ | cmp #1/b.eq 0x23bca9c ✓ | nenhuma |
| 02000147 | 48/48 | 6/6 | 8 | 0x23bcc08 | 0x23b8b50 ✓ | cmp #1/b.eq 0x23bcb90 ✓ | nenhuma |
| 0200014a | 46/46 | 7/7 | 6 | 0x23bd058 | 0x23b8fa8 ✓ | cmp #1/b.eq 0x23bd024 ✓ | nenhuma |
| 02000174 | 226/226 | 36/36 | 32 | 0x23c5ba0 | 0x23c1854 ✓ | cmp #2/#1 ✓ | **totalmente resolvida** (cmp w9,#5; b.hi; tabela 0xb569cf bytes `00171e252c33`; corpos 0x23c5984/59e0/59fc/5a18/5a34/5a50; 59 insns extras; `resolved_equals_linear=true`) |
| 02000175 | 45/45 | 4/4 | 9 | 0x23c5cd0 | 0x23c1c28 ✓ | cmp #1/b.eq 0x23c5c68 ✓ | nenhuma |
| 0200050f | 74/74 | 8/8 | 13 | 0x1d40f74 | 0x1d3ce54 ✓ | cmp #1/b.eq 0x1d40eec ✓ | nenhuma |
| 0200051c | 227/227 | 39/39 | 24 | 0x1d44dc4 | 0x1d40a40 ✓ | cmp #2/#1 ✓ | nenhuma |

Verificação própria desta adjudicação (campos dos `result.json`/`crosscheck.json`
locais): todos os 10 trazem a nota de dispatch em `transitions[]` com os
sites exatos (ex.: 02000141 "Dispatch: ldr state at 0x23bc740, cmp #1 at
0x23bc748, b.eq at 0x23bc74c -> 0x23bc778 (state 1); cbnz w8 at 0x23bc750 ->
0x23bc7dc…"); `crosscheck.json` traz `addresses_match = true` em 9/10
(02000174 explicado acima); `methods.move.file_offset` confere com
`vaddr − 0x4000` em todos os 10. Nenhum dos 10 tem case body sem atribuição
nem jump table não resolvida — o próprio relatório do revisor afirma:
"os registros da janela MoveNext estão corretos (não é reject; nenhum fix
numérico necessário)".

**Resposta ao item 2:** sim — a janela MoveNext está totalmente resolvida nos
10, no mesmo sentido em que está resolvida nos dones mergeados (dispatch
resolvido, jump table resolvida quando existe, file_offset com delta 0x4000
do próprio censo).

### 3.3 O que o revisor do sub-lote 12 alegou e o que ele mediu

- **Alegou (FAIL "done claim", idêntico nos 10):** "Done claim NOT sustained
  under this review's rigor rule (task item 4): Dispose/Current/Reset/factory
  bodies are unmeasured in this contract itself (recorded as unmeasured
  unknowns), open unknowns remain (helpers, delegate targets, scheduler
  semantics, T022-T025 dependencies, window completeness),
  complete_body_proven=false and semantic_completion=false. The workers'
  cited 'merged done-child standard (cf. 0200019d)' is adjudicated
  insufficient: 0200019d was itself rejected in the batch-14 independent
  review (file_offset), and nothing in the evidence verified in this run
  establishes it as a done child on main."
- **Mediu (checks PASS, por filho):** SHAs 60/60 conferindo com a main;
  desassembly independente idêntico a `move-next.asm.txt`; calls == BL/BLR
  linear == `calls[]`; taken strict re-contado; RET nomeado separadamente;
  `file_offset` re-derivado dos `metadata_targets` do próprio censo;
  citações `.cs` resolvendo; unknowns únicos; "every Current-field store and
  every state-field store in the window is cited in the contract"; dispatch
  verificado instrução por instrução. Veredito: **accept-partial** nos 10
  ("The MoveNext-window record itself is verified correct and complete for
  its scope, so the verdict is accept-partial (stays pending), not reject.
  No fix is needed for this verdict.").

Ou seja: o revisor **mediu a janela MoveNext como correta e completa** nos 10
e **demoveu os 10 exclusivamente pela regra de rigor** — e a premissa factual
dessa regra (que 0200019d não estaria estabelecido como done) é falsa, como
mostra a §1.3.

## 4. Correspondência filho por filho (perfil de lacunas vs 0200019d mergeado + controles)

| filho | corresponde? | campo divergente |
|---|---|---|
| 02000141 | **corresponde** | nenhum. 11 unknowns; U5/U6/U4/U7/U11 mesma classe e, em U5/U6/U7/U11, mesmo texto que 0200019d; sem_comp=false; cbp=false; bounded_flow_only; MoveNext resolvida. |
| 02000142 | **corresponde** | nenhum. Idem 02000141. |
| 02000145 | **corresponde** | nenhum de classe. 12 unknowns (U12 extra: count-boundary/re-arm forever) — lacuna semântica específica do filho, mesma classe que U2/U10 do 0200019d mergeado. |
| 02000146 | **corresponde** | nenhum de classe. 12 unknowns (U12 extra: count-boundary nrExecutions ≤ 0) — mesma classe que U2/U10 do 0200019d. |
| 02000147 | **corresponde** | nenhum de classe. 12 unknowns (U12 extra: endWhenTrue não consultado no caminho true) — mesma classe que U2/U10 do 0200019d. |
| 0200014a | **corresponde** | nenhum. 11 unknowns; fábrica em U4 explícito; demais campos idênticos. |
| 02000174 | **corresponde** | nenhum de classe. Censo incompleto (167 vs 226) explicado pela jump table resolvida (`resolved_equals_linear=true`); o gap é exatamente os 6 case bodies. |
| 02000175 | **corresponde** | nenhum. 11 unknowns; demais campos idênticos. |
| 0200050f | **corresponde** | nenhum. 11 unknowns; demais campos idênticos. |
| 0200051c | **corresponde** | nenhum. 11 unknowns; floats 0.35f/0.05f medidos; binding b__0 marcado como inferência (U2); demais campos idênticos. |

**10/10 correspondem.** Não há nenhum campo divergente de classe em nenhum
dos 10: todos têm exatamente o perfil que os dones mergeados têm
(`semantic_completion=false`, `complete_body_proven=false` em todas as janelas,
Dispose/Current/Reset/.ctor/fábrica não medidos com unknowns explícitos,
dependências T022–T025 abertas, `bounded_flow_only`, janela MoveNext
totalmente resolvida e verificada).

## 5. A regra de rigor do revisor do sub-lote 12 é consistente com o padrão mergeado?

**Não. É inconsistente, e a inconsistência é demonstrável por medição.**

A regra do revisor — "Dispose/Current/Reset/fábrica não medidos + unknowns
abertos → nunca accept" — aplicada retroativamente, **reprovaria como done
todos os dones mergeados do projeto**: 0200019d, 0200019e, 020001e0 (lote 4) e
02000278 (piloto) têm, todos, Dispose/Current/Reset/fábrica não medidos,
unknowns abertos (11 cada), `semantic_completion=false` e
`complete_body_proven=false`. No entanto, os quatro estão `done` na main
(rev 2210) com veredito `accept` de revisão independente registrado na fila —
o piloto após fix-up + re-revisão, o lote 4 após fix-up + re-revisão, e a
re-revisão do lote 4 aceitou **15 filhos como done-ready com esse mesmo
perfil**, mantendo explicitamente `semantic_completion=false` e a aceitação
do pai T026 NÃO atendida.

A regra do revisor confunde dois níveis distintos que o projeto separa
explicitamente em todos os contratos mergeados:

1. **"Done" do filho = contrato temporal do recorte verificado** (o que o
   projeto chama de "temporal contract of the measured MoveNext window" /
   "contrato temporal do recorte"): janela MoveNext totalmente medida e
   verificada por revisão independente, com todo o resto registrado como
   unknown explícito. É esse o estado `done` que a fila registra — e a fila
   registra ao mesmo tempo que o aceite do pai T026 **NÃO** está atendido.
2. **Certificação completa do ciclo de vida** (Dispose/fábrica/scheduler/
   T024/T025): explicitamente fora do recorte, bloqueadora do pai T026, não
   do filho. O próprio 0200019d mergeado diz: "the final lifecycle
   certification of this machine depends on them [T022–T025], and this
   delimited work does NOT wait for their completion" (U9).

### O padrão consistente medido (o que um contrato precisa ter para accept)

Extraído dos 4 dones mergeados medidos nesta rodada (0200019d, 0200019e,
020001e0, 02000278) e da recomendação da re-revisão do lote 4 (15 aceitos
como done-ready):

1. **Janela MoveNext totalmente medida e verificada:** endereços lineares ==
   desassembly independente; `calls[]` == BL/BLR lineares; taken edges
   contados strict (RET separado); dispatch totalmente resolvido com sites
   citados; jump table resolvida a partir do `.so` quando existe (sem case
   bodies sem atribuição); `file_offset = vaddr − 0x4000` re-derivado dos
   `metadata_targets` do próprio censo; todos os stores de Current/state na
   janela citados; zero endereços em janela que não sejam início de instrução.
2. **Não-medição registrada, não escondida:** Dispose, get_Current (ambos),
   Reset, .ctor e fábrica com `measured=false` / `complete_body_proven=false`
   e nota explícita de não-medição; `semantic_completion=false`;
   `flow_census_crosscheck.status = bounded_flow_only`.
3. **Unknowns explícitos e completos:** U5 (só MoveNext medido dentro da
   janela), Dispose/fábrica/.ctor/Current/Reset não medidos, dependências
   T022–T025, cobertura global; ids únicos, sem referências penduradas.
   Unknowns semânticos específicos do filho são tolerados (0200019d U2/U10).
4. **Revisão independente com accept** (após fix-up + re-revisão quando há
   defeito numérico estreito); defeitos numéricos (file_offset etc.) são
   causa de reject/fix-up, não a lacuna de escopo.
5. **O aceite do pai T026 permanece NÃO atendido** — o `done` do filho não
   certifica o ciclo de vida nem fecha o pai (bloqueado por T024/T025 e
   pelos filhos restantes).

Sob esse padrão, a lacuna que o revisor do sub-lote 12 invocou
(Dispose/Current/Reset/fábrica não medidos + unknowns abertos) **não é
critério de reprovação**: é o perfil normal e esperado de um done mergeado.

## 6. Recomendação de veredito para os 10 (sob o padrão consistente)

| filho | recomendação | motivo medido |
|---|---|---|
| 02000141 | **accept** | Perfil idêntico ao 0200019d mergeado; janela MoveNext verificada correta e completa pelo revisor (46/46, 6/6, 7/7 strict, file_offset ✓). |
| 02000142 | **accept** | Idem (53/53, 7/7, 9/9 strict, file_offset ✓). |
| 02000145 | **accept** | Idem (45/45, 5/5, 6/6 strict, file_offset ✓); U12 extra é lacuna semântica específica, mesma classe que U2/U10 do 0200019d. |
| 02000146 | **accept** | Idem (42/42, 5/5, 6/6 strict, file_offset ✓); U12 extra, mesma classe que U2/U10 do 0200019d. |
| 02000147 | **accept** | Idem (48/48, 6/6, 8/8 strict, file_offset ✓); U12 extra, mesma classe que U2/U10 do 0200019d. |
| 0200014a | **accept** | Idem (46/46, 7/7, 6/6 strict, file_offset ✓). |
| 02000174 | **accept** | Idem (226/226, 36/36, 32/32 strict, file_offset ✓); jump table totalmente resolvida (`resolved_equals_linear=true`). |
| 02000175 | **accept** | Idem (45/45, 4/4, 9/9 strict, file_offset ✓). |
| 0200050f | **accept** | Idem (74/74, 8/8, 13/13 strict, file_offset ✓). |
| 0200051c | **accept** | Idem (227/227, 39/39, 24/24 strict, file_offset ✓); floats medidos (0.35f/0.05f). |

**Recomendação: accept para os 10, sob o padrão consistente medido.**
Esta recomendação **não altera os vereditos** — a re-revisão aplicará a
decisão. O veredito accept-partial do revisor do sub-lote 12 não é "errado"
como avaliação da qualidade do registro MoveNext (ele o verificou correto);
o erro está apenas na premissa do padrão: a regra de rigor que ele aplicou
contradiz o padrão mergeado do projeto. A re-revisão deve, portanto,
re-adjudicar os 10 sob o padrão da §5, sem exigir medição de
Dispose/Current/Reset/fábrica (que nenhum done mergeado tem) e sem re-medir
a janela MoveNext (já verificada correta pelo revisor).

## 7. Notas para a re-revisão (defeitos/observações registrados, sem correção)

1. **Esta adjudicação não toca no reject de 0200000d.** A rejeição dele
   (atribuição "Application.get_IsEditor" vs pin do censo PazuCore.Utils,
   token 0x060011c0) é um defeito material distinto, medido pelo revisor, e
   permanece como ele decidiu (fix estreito + re-revisão das três linhas).
2. **Texto desatualizado dentro dos contratos mergeados:** o `result.json`
   mergeado de 0200019d ainda traz `review_gate.status = "NOT YET DONE in
   this run — this contract is the worker output awaiting independent
   review."` — texto pré-revisão que sobreviveu ao merge. O registro
   autoritativo do aceite é o `review` da fila (rev 2210) e o arquivo de
   re-revisão na main. Isso explica (sem justificar) a confusão do revisor
   do sub-lote 12: quem lê só o contrato mergeado não vê o aceite. Sugestão
   (não correção desta adjudicação): a re-revisão / o coordenador pode
   anotar esse ponto no relatório do lote 3 para que futuros revisores
   consultem sempre a fila + a re-revisão, não só o `result.json`.
3. **Divergências de formato já registradas pelo revisor** (não são defeitos
   de medição): `calls[].metadata_targets` vazios nos 10 (pin no objeto
   `target`, verificado verbatim, 0 divergências). Nada a acrescentar.
4. **Nenhum outro defeito material encontrado nos 10** nesta adjudicação.
   Em particular: nenhum dos 10 repete o erro sistemático do lote 4
   (delta 0x40000) — todos usam 0x4000, pinado pelo próprio censo.
5. **Escopo do `done` recomendado:** como nos dones mergeados, o accept dos
   10 **não** atende o aceite do pai T026 (bloqueado por T024/T025 e pelos
   filhos restantes) e **não** certifica Dispose/fábrica/scheduler — os
   contratos mantêm `semantic_completion=false`.

## Apêndice — fontes e SHAs desta adjudicação

Downloads frescos da main nesta rodada (um por vez, com pausa, zero 429s):

| arquivo | bytes | SHA-256 |
|---|---|---|
| `reports/recon/tasks.json` | 4.567.858 | `c1c36dfa866ce0aaa4a4bcc7ae97f07bc152894848877392c062419e9b61ebdd` (rev 2210) |
| `out/recon/tasks/T026/STATE_MACHINE/0200019d/result.json` | 54.602 | `acc645119c2f7e60b70c87bf8bfb897f64b2106588a2469fafd24f69a5e0ee1b` |
| `out/recon/tasks/T026/STATE_MACHINE/0200019e/result.json` | 54.747 | `57e1b4e9f7563a1ce1df205b1381949bf88e9cb6854c4a6b79f823bdacbae8bd` |
| `out/recon/tasks/T026/STATE_MACHINE/020001e0/result.json` | 96.175 | `7fb98d938ac25be475b61d0ae558f65efd4c6f3c19b861fcf5dcab4041177d84` |
| `out/recon/tasks/T026/STATE_MACHINE/02000278/result.json` | 50.363 | `3eb4c1739f28e955401e09b18b4b3167f97a7d677d57bf84b0a4edbdd177fb60` |
| `reports/recon/review_sub-batch-14.json` | 80.424 | `b9ac1ce8f1b89bb4aca5c6a507fbc237c2a0b31c25297a130615c8ae9419a29c` |
| `reports/recon/rereview_sub-batch-14.json` | 19.020 | `4a6e21883837ef1c9f89652425622f044c66036929953a27ce2332fb85b308ee` |

Contratos locais lidos (não modificados): `batch-03/sub-batch-12/<token>/{result,claim,crosscheck}.json`
para os 10 tokens. Vereditos do revisor lidos:
`batch-03/review/review_sub-batch-12.json` e
`batch-03/review/review_notes_sub-batch-12.md` (base main@d59ef7f3, rev 2210,
mesmo SHA de tasks.json — sem drift entre a base do revisor e esta rodada).

Nenhuma escrita no GitHub; nenhum clone; nenhum script do repo executado;
nenhum contrato ou veredito editado; nada essencial em /tmp.
