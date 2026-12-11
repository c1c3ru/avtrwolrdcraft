# Notas — T026/STATE_MACHINE/02000278 (filho 2/6 do lote piloto)

Máquina: `<ExecuteOnConditionCoroutine>d__30`, typedef 630, token `0x02000278`,
dono `PazuCore.Utils`. Base: fila revisão 1918, main HEAD `c353c918`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (352 bytes,
   SHA `56b310ea63cfeec82fac5f0c952088240844e519306f27a0642f18c96f1c8b01`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo; o
   `objdump` do sistema não suporta aarch64). Resultado salvo em
   `move-next.asm.txt` (SHA
   `0f6b3c3535bd7e7d1c834b4de09c428c41d3ffbca1018708489612c8e2773998`).
   Cruzamento com o censo: **88/88 endereços alcançáveis, 10/10 calls,
   11/11 taken edges idênticos** ao `flow-census/02000278.json` (SHA
   `ffb6155aba1f28434fc8cb7803be5c55e6ea826558f4fce62dad0bf7f0103a5e`).
   Janela `0x1cbee34..0x1cbef94`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T11** construída sobre esse desassembly:
   - Despacho: `ldr state` em `0x1cbee70`, `cmp #1`, `b.eq 0x1cbef24`
     (estado 1), `cbnz -> 0x1cbef64` (qualquer outro estado → `false`).
   - Estado 0 (`0x1cbee80`): `state=-1` em `0x1cbee90` **antes** de qualquer
     alocação/callback; clamp de `checkInterval` contra 0.1f (literal em
     `0xb2fdfc`, bits `0x3dcccccd`); `SystemLogError` em `0x1cbeeb0` no caminho
     de clamp; `WaitForSeconds` alocado (`0x1b88970` em `0x1cbeed0`) e
     construído (`0x3cd11cc` em `0x1cbeee0`), guardado em `+0x40` com write
     barrier (`0x1cbeef4`); `safeTimer = 0.0f` em `+0x48` (`0x1cbeef8`).
   - Avaliação da condição **antes do primeiro yield** e em cada retomada:
     `condition` em `+0x30`, nula → helper `0x1b88980` (`0x1cbef20`);
     invoke por `BLR` em `0x1cbef10`; `tbz w0,#0 -> 0x1cbef6c` (falso → yield:
     `Current = wait`, `state = 1`, `return true`); verdadeiro + `action`
     não nula → invoke `BLR` em `0x1cbef60`, `return false`; `action` nula →
     helper `0x1b88980`.
   - Estado 1 (`0x1cbef24`): `state=-1` em `0x1cbef30`; `safeTimer +=
     checkInterval` (`fadd 0x1cbef34`, store `0x1cbef3c`); timeout dispara
     só se `maxWaitTime` ordenado `> 0` **e** `safeTimer` ordenado `>=
     maxWaitTime` (`b.le`/`b.lt` para `0x1cbeefc` pulam o timeout);
     `onMaxWaitTimeReached` nulo → `return false` sem callback; não nulo →
     invoke no mesmo `BLR 0x1cbef60`, `return false`. Sem timeout, cai na
     avaliação da condição.
   - `Dispose` e `get_Current`: SHAs **idênticos** aos do filho 1
     (`110f46b5…` = um único `RET`; `bd237e5d…` = `ldr x0,[x0,#0x18]; ret`) —
     Dispose não cancela; `Current` nunca é limpo no término.
   - `Reset`: `NotSupportedException` construída em `0x1cbefb8` (registro do
     produtor anterior); o site do helper `0x1b8884c` **não** está fixado na
     evidência local — throw inferido, não certificado.
3. **Cpp2IL** — `Utils.cs` (28.301 bytes, SHA
   `de7e1a8a2bca90b4dfcfa183b0eac8b7818c5c204989c07bfd246ef01e765431`,
   re-verificado): classe `d__30` nas linhas 374–410 (9 campos, offsets
   iguais aos de metadata), `ExecuteOnCondition` / `ExecuteOnConditionCoroutine`
   nas linhas 717–720 com `[IteratorStateMachine(typeof(<ExecuteOnConditionCoroutine>d__30))]`
   e defaults `checkInterval = 0,1`, `maxWaitTime = -1`,
   `onMaxWaitTimeReached = null`.
4. **Fila (rev 1918)** — registro do filho lido em `inputs/tasks.json`:
   estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
   `lease=null`, `review=null`. Lido apenas; não modificado.
5. **Scheduler** — `inputs/t026_scheduler.json`: mesmas identidades do
   wrapper StartCoroutine do filho 1 (token `0x0600075c`, vaddr `0x3ccbf8c`,
   guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/
   StopAllCoroutines) como conhecidos-porém-externos.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 88 instr., 352 B, arestas, 10 calls | `batch-01-pilot/flow-census/02000278.json` + `.bin` | `ffb6155a…` / `56b310ea…` |
| Desassembly MoveNext (esta rodada) | `pilot-results/02000278/move-next.asm.txt` | `0f6b3c35…` (capstone 5.0.7) |
| 8 métodos, 9 campos, janelas, threshold, literal | `inputs/t026_condition.json` (produtor anterior) | `433e1e0d…` |
| Classe/campos/métodos Cpp2IL | `batch-01-pilot/diffablecs/PazuCore/Utils.cs` | `de7e1a8a…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `inputs/tasks.json` (rev 1918) | lido, não modificado |
| Aceite do filho / escopo do piloto | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |
| Helpers fora da faixa gerenciada | `batch-01-pilot/execute-next-frame/helpers-byte-exploration.json` | `ac14ebef…` |
| Formato do contrato (modelo) | `pilot-results/execute-next-frame/result.json` (filho 1) | `f90b96c3…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não
foram usados.

## O que foi reaproveitado do piloto pré-existente

O contrato estático de `t026_condition.json` (8 métodos + 9 campos, tabela de
estados, predicate paths, threshold, literal, comandos do produtor) foi
reaproveitado como base e **reconciliado instrução por instrução** contra o
desassembly do `.bin` — não refeito do zero. Confirmados sem alteração:
tabela de estados (0 / 1 / outros), predicate paths, ordem do timeout
(antes da reavaliação da condição), regra de `maxWaitTime <= 0`, callback de
timeout anulável, `Current`/`Dispose`/`Reset`, ordem de exceção
(`state=-1` antes de alocações/callbacks). As 8 identidades de método, 9
offsets de campo, 8 janelas e seus SHAs foram carregados verbatim.

## O que mudou em relação ao t026_condition.json pré-existente

1. **D1 — correção real (NaN no clamp):** o contrato anterior dizia
   "FCMP/B.PL skips clamp for unordered NaN". Está errado: para NaN, o FCMP
   põe `N=0, V=1` e o `B.PL` (só desvia se `N==V`) **não** é tomado — a
   execução cai no caminho de clamp (log + `0.1f`). NaN em `checkInterval`
   **é** clampado para 0.1f. A outra metade da frase ("B.LE/B.LT pulam o
   timeout para NaN") foi verificada **correta** no desassembly.
2. **D2 — refinamento:** o clamp roda quando `checkInterval` NÃO é
   ordenado-maior que 0.1f, i.e. `<= 0.1f` **ou NaN** (o "ordered
   interval<0.1f" anterior omitia o NaN).
3. **Tabela de transições T0–T11** com um site por passo (o anterior tinha
   só tabela estática e predicate paths). T0/T1/T2/T9/T10/T11 são linhas
   explícitas novas; T0/T1/T2/T11 marcadas como reuso do produtor anterior
   (janelas sem `.bin`/`.asm.txt` local — ver U8).
4. **Cross-check do censo** com desassembly independente (88/88, 10/10, 11/11).
5. **Seções novas**: `memory_callback_dependency_effects`,
   `temporal_boundaries` (regra do clamp com endereço do literal `0xb2fdfc`,
   timer por retomada, ordem do timeout, regras NaN/Infinity, reuso do único
   `WaitForSeconds`), `scheduler_boundary`, `flow_census_crosscheck`,
   `reconciliation`, `divergences`, `evidence_provenance`,
   `external_inputs_absent`, `review_gate`.
6. **Unknowns explícitos U1–U11** (o anterior tinha 4 itens genéricos).

Nenhum estado, transição ou efeito foi inventado; a única afirmação anterior
retratada foi a frase do NaN no clamp (D1).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (condição/ação nula). Mesmo helper do filho 1,
  fora da faixa gerenciada.
- **U2** — helper `0x1b8884c` (throw do Reset) + site da chamada não fixado
  localmente; throw **inferido**.
- **U3** — semântica do scheduler Unity (`WaitForSeconds`, `StartCoroutine`,
  parada, destruição do host); `+Infinity` passa pelo clamp e chega ao
  `.ctor` — comportamento do engine desconhecido.
- **U4** — alvos/efeitos/exceções/reentrância dos delegates `condition`,
  `action`, `onMaxWaitTimeReached` (só a forma do dispatch foi medida).
- **U5** — regiões completas de exceção e corpos completos (`complete_body_proven=false`).
- **U6** — internos dos helpers de runtime (`0x1b88694`, `0x1b886e8`, `0x1b88970`).
- **U7** — StopCoroutine / destruição do host / cancelamento (Dispose sozinho
  não cancela — provado pelo `RET` único).
- **U8** — estrutura interna de wrapper/factory/ctor/Reset além dos SHAs e
  call sites do produtor anterior; em particular, se o wrapper
  `ExecuteOnCondition` tem guarda de host nulo (diferente do filho 1, cuja
  guarda foi medida).
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (ambos blockers do aceite do pai, "Parent prerequisite not
  accepted"); T022/T023 não examinados nesta rodada. A certificação final
  depende deles; o trabalho delimitado **não** esperou a conclusão deles.
  Para resolvê-los: reconciliação/aceite de T024 e T025 e exame de
  T022/T023 no plano do pai T026, com re-checagem deste contrato contra o
  que eles estabelecerem (sobretudo helpers U1/U2/U6 e scheduler U3/U7).
- **U10** — semântica do `SystemLogError` e texto exato do literal (só
  registro do produtor anterior).
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas; nada afirma sobre os outros 448 filhos, os 458 eventos ou os
  1147 candidatos a closure.

## Divergências encontradas

**D1** (correção) e **D2** (refinamento) — ver acima. Todo o resto bateu:
censo == desassembly, offsets Cpp2IL == offsets de metadata, SHAs de
Dispose/`Current` == filho 1, threshold `0xb2fdfc` == registro anterior.

## Ressalvas para a revisão

- O contrato anterior (`t026_condition.json`) **não traz revisão
  independente registrada**; a fila tem `attempts=[]`, `review=null` para
  este filho. As adições desta rodada (desassembly, tabela T0–T11, D1/D2,
  scheduler_boundary, unknowns expandidos) **ainda não passaram por revisão
  independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  retomada, parada e destruição do host vivem fora deste recorte
  (ver `scheduler_boundary` no contrato). Além disso, a certificação final
  depende de T024/T025 (U9).
- Um detalhe de honestidade processual: um fragmento de SHA para
  `docs/AVATAR_WORLD_MASTER_PLAN.md` chegou a ser escrito por engano no
  `result.json` e foi **corrigido antes da entrega** (SHA registrado como
  `null`, "não registrado no trecho da fila lido"). Nenhum outro identificador
  foi escrito sem fonte.

## fix-up 2026-12-11

Correção estreita aplicada ao `result.json` após a revisão independente
(`review/review_pilot_t026.json`, veredito REJECT — 1 divergência). O valor
foi re-medido por conta própria na fonte citada; nada além do apontado foi
alterado (nenhuma transição retrabalhada, nenhuma ordem mudada, nenhuma
afirmação nova; D1/D2 e os campos 376–384, já verificados, intactos).

1. **U2, contagem de branches** — `unknowns[U2].evidence`:
   - "four unconditional B branches" → **"six unconditional B branches"**
   - Medido em: `batch-01-pilot/execute-next-frame/helpers-byte-exploration.json`,
     seção `0x1b8884c_reset_exception_helper`, lista `words` recontada:
     seis B decodificados — `0x1b88858`, `0x1b8885c`, `0x1b88860`,
     `0x1b88864`, `0x1b88868`, `0x1b8886c` (alvos `0x1ba609c`, `0x1bbd2d8`,
     `0x1bd88ec`, `0x1bd8618`, `0x1bd8b3c`, `0x1bd8b44`).

**Divergência conhecida do insumo (não alterada):** a prosa do próprio arquivo
de evidência `helpers-byte-exploration.json` continua dizendo "four
consecutive unconditional B branches (+0xc..+0x20)" em `structure_observed` e
"the four at 0x1b8884c" em `not_resolved`, embora sua lista de `words` tenha
seis B. O arquivo de evidência pré-existente **não** foi reescrito, conforme a
regra do fix-up; só o contrato (`result.json`) foi corrigido para "six".
