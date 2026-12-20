# Re-revisão independente do fix-up CALLGRAPH-D1 — T024/CALLGRAPH/assembly

**Re-revisor:** independente (não é o autor do fix-up nem da tentativa original).
**Veredito adjudicado: `accept-partial`** (igual ao proposto pelo trabalhador e ao da
revisão original). D1 e D2 estão resolvidos em substância; o residual unknown
material que já sustentava o `accept-partial` permanece; restam 3 defeitos menores
(R1–R3), nenhum material, corrigíveis com uma re-execução trivial antes do envio.
**Nada foi escrito no GitHub; nada foi alterado fora dos dois arquivos desta
re-revisão.**

## Método

Julgamento pelos arquivos em disco, não pelo relatório do trabalhador. Scripts
próprios (em `/tmp`, descartáveis), re-derivando cada número:

- `result.json` aplicado vs. `result.json` vivo de cada um dos 9 filhos
  (comparação de dicionário, campo a campo) e vs. snapshot `fixups/CALLGRAPH-D1/before/`.
- Recontagem independente de `callgraph_edges.jsonl` (311.706 linhas) e de
  `callgraph_indirect_unknown.jsonl` (83.719 linhas); conjunto (site, alvo)
  vs. `shared/bl_map.jsonl` achatado; sites indiretos vs. `shared/blr_sites.jsonl`.
- Diff linha a linha do arquivo indireto aplicado vs. snapshot pré-fix-up;
  junção das 467 anotações vs. `indirect_call_census.jsonl` do filho DELEGATES.
- SHAs: direto aplicado = snapshot (`e09c13d5…`, byte-idêntico); indireto aplicado
  `891d5d5d…` vs. snapshot `376419d3…`; `run_callgraph.py` aplicado = `v2-remount`
  (`da100691…`).
- Mtimes (UTC) usados para estabelecer a ordem dos fix-ups paralelos:
  CALLGRAPH `result.json` 22:35:17; GENERICS `result.json` 22:35:05;
  CLOSURES `result.json` 22:35:20; VTABLE `result.json` 22:37:09.

## Checks

| # | Check | Resultado |
|---|-------|-----------|
| RR1 | D1 — os 9 filhos `on_disk: true` em `result.json` (os 4 do grupo B antes `false` no snapshot) | **PASS** — 9/9 `true`, `children_absent_from_disk: []` |
| RR2 | D1 — `counts` dos filhos copiados verbatim dos `result.json` vivos | **FAIL (parcial)** — 8/9 verbatim; CLOSURES divergente, ver R1 |
| RR3 | D2 — `distinct_direct_callers_named` = 65.907 por recontagem independente | **PASS** — 65.907 por vaddr e 65.907 por mdi |
| RR4 | C1 — conjunto (site, alvo) das arestas diretas idêntico ao `bl_map.jsonl` achatado | **PASS** — 311.706 = 311.706, 0 só-num-lado |
| RR5 | C2/C3 — chamador nomeado 227.097 / `.eh_frame` 84.609 / unknown 0; alvos distintos 38.917 | **PASS** — recontado das arestas |
| RR6 | C4/C7 — indireto 83.719, todos `target: "unknown"`, sites = `blr_sites.jsonl`; BLR `0x2058174` com chamador `Game.Home.HomePlayButton.LoadPlayScene` | **PASS** |
| RR7 | Enriquecimento D1 — 467 anotações `delegate_idiom` | **PASS** — exatamente 467 linhas diferem do snapshot, só pela adição de `delegate_idiom: true` + `delegate_provenance` (demais campos idênticos); conjunto anotado = conjunto `blr` do censo exato (467/467, 0 falta, 0 extra); scan generalizado 505/505 presente no indireto |
| RR8 | Arquivo direto byte-idêntico ao pré-fix-up | **PASS** — SHA `e09c13d5…` igual, `cmp` limpo |
| RR9 | Nota GENERICS 8.211 → 8.454 | **PASS nos números, FAIL no texto** — cópia verbatim correta (ver R2) |
| RR10 | C5/C6 — 0 arestas para mdi 1338; aresta Spine `0x205a8b0 -> 0x1c51210` presente | **PASS** — `target_mdi == 1338`: 0 (a única linha com mdi 1338 é chamador, não alvo); Spine presente |
| RR11 | Residual unknown consistente com os `counts` dos filhos incorporados | **PASS**, exceto o reflexo de R1 (valores de residual afetados por CLOSURES — `no_static_feeder` 1.068, `feeder_edges` 123 — inalterados pelo fix-up CLOSURES-D1) |
| RR12 | D3 — caveat GENERICS preservado | **PASS** — em `notes.md` e em `result.json.notes` |

## D1 — RESOLVIDO (em substância)

Os 4 filhos do grupo B estão `on_disk: true` com vereditos e `counts` verbatim
(confirmado contra os `result.json` vivos): GENERICS/instantiation-identity
`accept-partial`, GENERICS/invokers-rgctx `accept`, DELEGATES/indirect-call-census
`accept`, EVENTS/scene-subscribers `accept`. Os outros 5 filhos também conferem
verbatim. `children_absent_from_disk: []`. O grafo direto não precisava mudar e
não mudou (RR8).

## D2 — RESOLVIDO

`distinct_direct_callers_named: 65907`, recontado por mim a partir de
`callgraph_edges.jsonl`: 65.907 por vaddr e 65.907 por mdi — igual ao valor da
revisão original e ao do trabalhador. Nenhum `null` restante no campo.

## Nota GENERICS 8.211 → 8.454 — CONFIRMADA nos números

O `result.json` vivo de GENERICS/instantiation-identity traz
`method_specs_pointer_unknown: 8454` e o campo novo
`method_specs_pointer_unknown_null_pointer: 243`; 8.211 + 243 = 8.454. A cópia
em `result.json` do CALLGRAPH é verbatim do vivo (o filho foi re-rodado
22:35:05 UTC, 12 s antes da re-montagem 22:35:17). A alegação do trabalhador
está correta. **Mas** o texto de `notes` dentro do próprio `result.json`
ainda diz "8.211 specs genericos seguem com ponteiro unknown" — ver R2.
`notes.md` está correto (8.454).

## Defeitos encontrados (re-revisão)

### R1 — MENOR (novo): cópia de CLOSURES obsoleta por corrida com o fix-up paralelo CLOSURES-D1

- **Evidência:** `result.json` do CALLGRAPH copia de CLOSURES
  `real_closure_verdict: 1139`, `all_methods_have_vaddr: 1139`, sem as chaves
  novas. O `result.json` vivo de CLOSURES (pós-fix-up CLOSURES-D1, confirmado
  pelo relatório dele: 39 candidatos de lista vazia reclassificados de
  `real_closure: true` para `"unknown"`) traz `real_closure_verdict: 1100`,
  `all_methods_have_vaddr: 1100`, `no_methods_listed: 39`,
  `real_closure_unknown_empty_methods: 39`. Veredito do filho inalterado
  (`accept-partial`); `feeder_edges` 123 e `no_static_feeder` 1.068 inalterados.
- **Causa:** corrida de 3 segundos entre fix-ups paralelos — CLOSURES
  `result.json` escrito 22:35:20 UTC, 3 s **depois** do `result.json` do
  CALLGRAPH (22:35:17 UTC). No instante da leitura a cópia era verbatim; no
  disco atual, não é mais. É o mesmo padrão de corrida que a nota GENERICS
  tratou — mas em sentido inverso e sem menção no relatório CALLGRAPH-D1.
- **Efeito:** nenhum no grafo; só o registro do filho incorporado está
  desatualizado em 2 contagens + 2 chaves ausentes. Não é material.
- **Fix:** re-rodar `run_callgraph.py` uma vez (lê o vivo atual).

### R2 — MENOR (novo): `result.json.notes` ainda diz 8.211 (literal fixo no script)

- **Evidência:** `run_callgraph.py` (v2) grava os `counts` dinamicamente a
  partir dos filhos (8454, correto), mas a string de `notes` tem o literal
  fixo "8.211 specs genericos seguem com ponteiro unknown". O `result.json`
  aplicado é, portanto, internamente inconsistente: `counts`/`residual_unknown`
  dizem 8454, o texto diz 8.211. `notes.md` diz 8.454 (correto).
- **Fix:** trocar o literal para 8.454 no script e re-rodar (mesma
  re-execução que resolve R1).

### R3 — MENOR (consequência de R1): `notes.md` diz "1.139 real closures"

- **Evidência:** `notes.md` do CALLGRAPH registra "1.139 real closures, 123
  arestas de feeder" para CLOSURES/candidates; o valor vivo pós-fix-up é
  **1.100** real + 39 unknown. O restante de `notes.md` confere (GENERICS
  8.454, demais filhos).
- **Fix:** mesma re-execução/atualização de texto (o `notes.md` é manual,
  precisa do ajuste de texto junto).

### Checado e sem defeito

- VTABLE `result.json` foi reescrito 22:37:09 UTC, **depois** da re-montagem —
  mas os `counts` vivos são idênticos aos copiados, logo sem obsolescência
  de valores.
- Nenhum `"on_disk": false` restante; o único `false` é o legítimo
  `"game_executed": false`.
- O trabalhador propôs manter `accept-partial`; concordo — ver veredito.

## Resíduos (materiais, pré-existentes, não resolvidos por este fix-up)

Os mesmos que já sustentavam o `accept-partial` na revisão original e que o
fix-up não pretendia resolver: alvos dos 83.719 BLR unknown (467 com idiom de
delegate anotado, alvos runtime-only); 11.078 sites de reflexão; 90 eventos
sem subscriber estático; 1.068 closures sem feeder estático; 1.415 slots de
vtable unknown; 8.454 specs genéricos com ponteiro unknown; INTERFACES segue
`pending` (anotação de sites de interface classificados não feita, como
prescrito condicionalmente); ordem de invocação; efeitos runtime;
dependências T022/T023.

## Veredito adjudicado

**`accept-partial`.** D1 resolvido em substância (9/9 filhos incorporados,
8/9 verbatim no instante da leitura) e D2 resolvido (65.907 recontado). O
`accept` pleno é bloqueado pelo residual unknown material acima — não pelos
defeitos R1–R3, que são menores. **Condição antes do envio:** uma re-execução
de `run_callgraph.py` após corrigir o literal 8.211 → 8.454 no script, para
absorver o CLOSURES vivo (R1) e corrigir os textos (R2, R3); re-verificar
então que os 9 filhos seguem verbatim. Nenhuma outra re-montagem é necessária:
o grafo de arestas está correto e não muda.
