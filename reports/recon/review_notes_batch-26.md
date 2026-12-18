# Revisão independente — LOTE 26 do T026 (t026-batch-26)

Revisor independente (não participou da preparação do lote). Julgamento pelos
arquivos em disco, não pelos relatórios dos trabalhadores. Nenhuma escrita no
GitHub; repo não clonado; nenhum código do repo executado; nenhum DiffableCs
re-baixado (o `evidence/` local bastou para todas as conferências).

- Base: main HEAD `c8abc18bfe9e67584288cdda458587be4c8fde1a`, fila rev 2289.
- Método: `review/_mech_check.py` (checagens mecânicas 1–8 do pacote) +
  adjudicação manual do `blocking_unknown` com re-leitura do `result.json`
  prévio, do motivo da revisão e da seção "Blocking unknown" de cada
  `notes.md`.

## Totais

| Veredito | Filhos |
|---|---|
| accept | 15 |
| accept-partial | 5 (0200056f, 02000579, 02000581, 02000585, 02001033) |
| reject | 0 |

Checagens mecânicas: **972 PASS, 0 FAIL, 8 N/A** (49 checks por filho, menos
1 N/A nos 8 filhos cujo `prior_table.cs_path` é nulo — ver abaixo).
Nenhum filho propõe `done`; nenhum reivindica contrato lifecycle/temporal a
partir do DiffableCs; nenhuma re-medição de desassembly alegada.

## FAILs

Nenhum. A lista de FAILs está vazia — todas as 972 checagens passaram,
incluindo:

- SHA-256 e git blob SHA dos 16 arquivos em `evidence/` conferem com o
  registrado em `result.json`/`_evidence.json`; cada arquivo é byte-idêntico
  ao `owner.cs` da cópia prévia (onde existe).
- DiffableCs re-medido linha a linha: linhas da classe, interfaces, campos
  com offsets (verbatim), linha do MoveNext e corpo stub vazio, linha do
  atributo e linha/texto do método declarante — tudo bate com o registrado.
- Cópias prévias byte-idênticas aos originais
  (`batch-02/sub-batch-10`, `batch-03/sub-batch-13`,
  `batch-04/sub-batch-17|18`) e `bytes`+SHA-256 em
  `result.json prior_work.files` conferem com as cópias carregadas.
- Vereditos prévios conferem no arquivo de revisão citado
  (veredito final `accept-partial`, revisor citado é o autor).
- Seleção: os 20 são exatamente `pending[20:40]` de `batch-26/T026.json` em
  ordem de arquivo; os 20 do lote 25 são exatamente `pending[0:20]`
  (conferido pela listagem dos filhos do lote 25). Seleção correta.

### Os 8 N/A (não são FAILs)

Check `4g prior_table cs_path == diffablecs.path`: N/A nos 8 filhos de
batch-04 sb17/18 com `cs_path: null` no `prior_table.json`
(0200043e, 02000483, 02000698, 02001022, 02001024, 02001025, 02001031,
02001032). O pacote prévio não registrou caminho DiffableCs, mas o arquivo
foi verificado por SHA-256 + blob SHA contra `evidence/` e por
byte-identidade com o `owner.cs` carregado — nada fica sem verificação.

### Casos sensíveis (reject na 1ª revisão, accept-partial só na re-revisão)

Todos os 4 citam corretamente a **re-revisão** como fonte do veredito final:

- 0200051d, 0200053f — `batch-03/review/rereview_sub-batch-13.json`
  (revisor `independent-rereview-sub-batch-13`); a revisão original era
  `reject` em ambos.
- 02000698 — `batch-02/review/rereview_sub-batch-10.json`
  (revisor `independent-rereview-sub-batch-10`); a revisão original era
  `reject`.
- 02001031 — `batch-04/review/rereview_sub-batch-18.json`
  (revisor `independent-rereview-sub-batch-18`); a revisão original era
  `reject` (negação falsa sobre `metadata_targets`). O pacote acerta aqui.

## Adjudicação do blocking_unknown (por filho)

- **0200043e — U12, accept.** Jump table: 4 bytes em `0xb558ee` (.rodata,
  ausente); a 4ª entrada nem identificada. Prévio U12 e `pending_candidate`
  dizem o mesmo; a re-revisão confirma ("pending on the justified U12
  jump-table gap").
- **02000483 — U1, accept.** Jump table: 4 bytes em `0xb55903`, contador
  0–3. O U1 prévio declara-se "the blocking unknown for this child"; a
  revisão confirma pending justificado por U1.
- **0200051d — U12, accept.** Scheduler (timing dos yields WaitForSeconds
  0,02s/0,4s, StopCoroutine/host-destruction, re-entrada após throw). Não há
  jump table neste contrato (13 unknowns, nenhuma tabela de dispatch); U13
  (extensão do corpo) é caveat, não bloqueador. O aceite exige "temporal
  boundaries explained" — exatamente U12. Julgamento dos trabalhadores
  (prévio `pending_candidate: null`; re-revisão não nomeia bloqueador), mas
  fundamentado e argumentado.
- **02000536 — U8, accept.** Scheduler (timing do yield nulo,
  StopCoroutine/host-destruction, re-entrada). Mesmo padrão de 0200051d;
  U9 (extensão do corpo) é caveat.
- **02000537 — U7, accept.** Scheduler / enumerador aninhado: como o
  `WaitUntilStoreReady` aninhado é conduzido até o fim. U5 (lifecycle do
  aninhado, filho 02000539) é dependência da questão, não bloqueador
  separado; U8 (extensão) é caveat.
- **02000539 — U6, accept.** Análogo de case-assignment (flag de byte):
  `[StoreManager instance,#0x40]` decide se `InvalidateCurrentData` e
  `GetStoreData` executam — está no caminho de decisão do loop de
  readiness. As notas ranqueiam U1/U5/U10 como secundários. É julgamento
  dos trabalhadores (a revisão não nomeou bloqueador; U10 scheduler é um
  gap genérico co-igual), mas fundamentado na evidência prévia.
- **0200053d — U5, accept.** Dependência de enumerador aninhado: o corpo do
  estado 1 rende `WaitUntilStoreReady(forceRefresh=true)` — único yield após
  o estado 0 — logo o lifecycle deste filho É o do aninhado (02000539,
  pendente, bloqueado no próprio U6). Dependência entre filhos declarada
  corretamente.
- **0200053f — U8, accept.** Corpos de callees não medidos
  (WaitUntilStoreReady, EnsureInitialized, Init, ShouldShowNewBadge,
  SetNewBadgeActive — só nomes de metadados). Os efeitos dos dois case
  bodies são conhecidos só por nome; U4 é mais estreito (dentro do escopo
  de U8) e U9 é gap de dependência.
- **0200056f — U5, accept-partial.** Predicate gate, jump table resolvida.
  "Jump table resolvida" VERIFICADO no `jumptable.json` carregado: vaddr
  `0xb55912`, bytes `[17,0,0,57]`, entradas 0→`0x1d5e090`,
  1→`0x1d5e04c`, 2→`0x1d5e04c`, 3→`0x1d5e130`. U5 prévio: predicado
  `0x1cdcc60` decide yield-estado-2 vs continuação compartilhada; o corpo A
  serve os estados 1 E 2 (metade da tabela). Parcial (menor, documentado):
  o formato de slot único não expressa o segundo gate co-igual U7
  (predicado `0x1c9a210`, corpo C); U5 foi escolhido por ser o primeiro no
  fluxo e U7 está anotado nas notas.
- **02000574 — U8, accept.** Callees não identificados, jump table
  resolvida. VERIFICADO no `jumptable.json` carregado: vaddr `0xb55916`,
  7 halfwords `[0,80,114,149,182,261,316]`, entradas 0→`0x1d5eef0` …
  6→`0x1d5f3e0`. U8 prévio: 14 alvos não identificados; todo case body
  (estados 0–6) chama esse conjunto, logo nenhum efeito está estabelecido
  mesmo com a entrada conhecida. U9 (layout do delegate OnComplete, só no
  estado final) e U6/U7 são mais estreitos.
- **02000579 — null, accept-partial.** Null aceito (documentado). Nenhum
  unknown domina: 12 unknowns (U1 null sink, U5 corpos de callees, U6 tipo
  de retorno, U7 Dispose/Current/Reset, U9 T024/T025, U12 valores
  SkillType). As notas declaram "None — no single jump-table /
  case-assignment blocking unknown", citam o prévio ("Sem jump table, sem
  branch indireto") e enumeram o conjunto. Nenhum unknown foi forçado no
  slot. Parcial (menor, documentado): o formato de slot único não expressa
  um conjunto bloqueador.
- **02000581 — null, accept-partial.** Null aceito (documentado). Mesmo
  padrão: 14 unknowns, sem jump table ("sem jump table" no prévio), revisão
  não nomeia bloqueador, conjunto enumerado nas notas. Mesma limitação de
  formato.
- **02000585 — null, accept-partial.** Null aceito (documentado), com
  observação de consistência. 13 unknowns; dispatch `cmp w8,#1 / b.eq /
  cbnz`, sem jump table nem branch indireto (check direcionado da revisão);
  conjunto enumerado. OBSERVAÇÃO: este filho TEM um unknown de scheduler
  (U3, mesmo formato do U8 de 02000536) que os trabalhadores NÃO elevaram,
  enquanto elevaram unknowns de scheduler em 0200051d/02000536/02000537 —
  a regra "scheduler como bloqueador" é aplicada de forma inconsistente no
  lote. Null + conjunto documentado continua honesto; nenhum fix exigido,
  mas a regra deve ser assentada para o próximo lote.
- **02000698 — U1, accept.** Jump table: tabelas estado-0 `0xb5596e` e
  estado-1 `0xb55965` (9 bytes cada); qual valor WeatherType dispara qual
  UnityEvent é irresolvido. Re-revisão corrigiu os endereços e confirmou
  accept-partial com U1 bloqueando.
- **02001022 — U1, accept.** Jump table: 5 bytes em `0xb55ad2`; qual estado
  0–4 entra em qual dos 5 blocos. U1 prévio marcado "(blocking)"; revisão
  confirma.
- **02001024 — U5, accept.** Tabela de exceções / landing-pad: quais
  regiões protegidas mapeiam para quais dos 9 stubs em
  `0x20c4c6c–0x20c4c8c`; `exception_edges_recovered=false`. Revisão:
  "pending justified" por U5. Formato async verificado
  (`AsyncStateMachine`, `machine_declaration` struct).
- **02001025 — U5, accept.** Tabela de exceções: 22 stubs (14→handler 1,
  7→handler 2, +1 mid-entry). Re-revisão re-mediu a decomposição stub a
  stub e confirmou "segue pending por U5". Formato async verificado.
- **02001031 — U5, accept.** Tabela de exceções: 16 stubs em
  `0x20c9694–0x20c96d0`, discriminador w1 em `0x20c96d8`. Citação correta da
  re-revisão (ver acima). Formato async verificado.
- **02001032 — U5, accept.** Tabela de exceções: 19 stubs fora do alcance
  do census + 2 alcançáveis, par discriminador w1/w22. Revisão confirma
  com todas as contagens re-medidas. Formato async verificado.
- **02001033 — U1, accept-partial.** Entrada do landing-pad: como o runtime
  alcança `0x20ca100` (só a 1ª das 23 entradas da tabela é alcançável),
  filtro w1==1 / check `0x1b88dac`, semântica do null sink. U1 prévio
  marcado "(blocking for full certification)"; re-revisão corrigiu o
  off-by-one (23 entradas, 22 extras) e confirmou "segue pending por U1".
  Formato async verificado (nenhum `IteratorStateMachine` alegado).
  Parcial (menor, documentado, 1 defeito de prosa): `notes.md:38`, no
  boilerplate copiado dos irmãos U5, lista U1 entre "The other unknowns
  (U1/U2 unidentified helpers, ...)" embora U1 seja o próprio bloqueador
  nomeado no mesmo parágrafo. A citação verbatim de U1 logo acima está
  correta; `result.json`/`claim.json` não são afetados.

### Máquinas async (02001024/02001025/02001031/02001032/02001033)

As 5 são `struct IAsyncStateMachine`, não iterators. O formato adaptado
registra isso honestamente em todos os 5: `attribute.kind =
"AsyncStateMachine"`, `machine_declaration` com a linha exata da
declaração (`private struct <...> : IAsyncStateMachine`), e as notas
declaram que não há contrato `IEnumerator`/`MoveNext() -> bool` nem
atributo `IteratorStateMachine`. Nenhum dos 5 alega `IteratorStateMachine`.
Checagens 3h/3i passaram nos 5.

## Formato de status em claim.json — decisão

- Modelo do lote 25 (02000199): `"pending_candidate"` sem sufixo.
- Este lote: 17 filhos trazem `"pending_candidate (UX)"` e 3 trazem
  `"pending_candidate"` (exatamente os 3 com `blocking_unknown: null`).
- **Decisão: vale o formato com sufixo, `"pending_candidate (UX)"`.**
  Ele é inequívoco, parseável mecanicamente (verificado pelo check 6a) e
  carrega o bloqueador. A forma sem sufixo continua válida exatamente
  quando `blocking_unknown` é null — corresponde ao modelo e não perde
  informação. A divergência 17-vs-3 é, portanto, sistemática (correlaciona
  perfeitamente com null vs não-null), não aleatória; não é defeito e não
  exige fix. Não rejeitar por formato sozinho.
- Divergência menor de redação (não é defeito): os `claim.json` de
  0200056f/02000574 dizem "its jump table is resolved (vaddr …), but the
  lifecycle is not certified" em vez do "no lifecycle is certified" do
  modelo — a substância foi verificada contra o `jumptable.json` carregado.

## O que precisa de fix-up (etapa separada — nada corrigido aqui)

1. **02001033 `notes.md:38`** — trocar "The other unknowns (U1/U2
   unidentified helpers, …)" por "The other unknowns (U2 unidentified
   helpers, …)". Uma frase; resto do arquivo, `result.json` e `claim.json`
   intactos.
2. **Opcional / próximo lote** — assentar a regra do bloqueador quando há
   unknown de scheduler mas nenhum candidato de caso específico: em
   02000585 o scheduler (U3) ficou fora do slot (null), enquanto em
   0200051d/02000536/02000537 o scheduler foi elevado a bloqueador. Ou a
   regra passa a ser "scheduler conta como bloqueador" (então 02000585
   deveria ser U3), ou "só bloqueador de caso/exceção conta" (então os
   picks de scheduler merecem revisão). Não é defeito neste lote — é
   decisão de critério para o lote 27.
3. **Opcional** — considerar registrar o conjunto bloqueador nos 3 filhos
   null (02000579/02000581/02000585) num campo próprio (ex.
   `blocking_unknowns: ["U1","U5",…]`) no próximo lote, já que o slot único
   não o expressa. As notas já enumeram os conjuntos; nada se perde hoje.

## Arquivos desta revisão

- `review/review_batch-26.json` — por filho: veredito, checks (lista
  PASS/FAIL/N/A com detalhe), contagens, blocking_unknown adjudicado,
  veredito prévio carregado, divergências.
- `review/review_notes_batch-26.md` — este arquivo.
- `review/_mech_check.py` + `review/_mech_results.json` — script e saída
  bruta das checagens mecânicas (972 PASS / 0 FAIL / 8 N/A).
