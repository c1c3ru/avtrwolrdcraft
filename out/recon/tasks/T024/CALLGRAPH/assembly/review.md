# Revisão independente — T024/CALLGRAPH/assembly — Onda B

**Veredito adjudicado: `accept-partial`** (igual ao proposto pelo autor).
**Nada escrito no GitHub. Nada alterado fora deste diretório de revisão.**

O trabalho em si verifica integralmente (grafo, classificações e resíduos
re-derivados por conta própria, abaixo). O que está defasado é o **registro**:
`result.json` e `notes.md` foram remontados às 01:44–01:45 UTC, mas os irmãos
INTERFACES (re-executado 01:48), CLOSURES (01:57) e EVENTS (02:45) entregaram
depois — e dois contadores de distintos não foram atualizados para o grafo
aumentado. É o mesmo padrão do D1 da Onda A: **re-montagem prescrita (D1)**,
executável pela re-execução do `remount_callgraph.py` contra os artefatos
vigentes, sem re-trabalho do grafo nem re-classificação. O veredito
`accept-partial` sustenta-se pelo residual unknown material que permanece
(BLR sem conjunto, reflexão invocadora, specs genéricos, closures/eventos).

## Método da revisão

Julgamento pelos arquivos em disco, não pelo relatório do trabalhador.
Scripts próprios neste diretório (`verify_part1.py` … `verify_part5.py`),
re-derivando cada número:

- SHAs, contagens de linhas e todas as somas do `result.json`, recomputadas
  a partir dos `.jsonl` (não re-executando scripts do autor).
- **Re-varredura BL/B própria** (numpy, código meu) das seções executáveis
  do `libil2cpp.so` (SHAs de entrada verificados): recuperação do `bl_map`,
  contagem dos pares novos a ponteiros genéricos, igualdade de conjuntos
  com o arquivo de arestas, atribuição de chamador (method_starts + eh_frame).
- Amostra de 60 arestas novas: decodificação da palavra no site (BL/B →
  alvo) + campos do spec copiados verbatim de `method_specs_identity.jsonl`.
- **Re-classificação própria de 164 sites BLR** (amostra estratificada, 12
  por categoria + todas as raras) com tracer meu (capstone, backward 48
  instruções, `regs_write` via operandos, normalização w→x, clobber de
  caller-saved).
- Comparação total (83.719 linhas) dos campos do irmão INTERFACES copiados
  no arquivo de resolução contra o artefato vigente do irmão.
- Recomputo dos irmãos vigentes CLOSURES / EVENTS / REFLECTION /
  INTERFACES / scene-subscribers a partir dos artefatos deles.
- Gates mecânicos: decodificação dos endereços citados nas notas; delta
  vaddr–file_offset re-derivado dos segmentos ELF; campo
  `vtable_base_intersection`; campo `implementations` do irmão.
- Base Onda A e 9 filhos verbatim; exemplos de sanidade da Onda A (C5–C7).

## Checks

| # | Check | Resultado |
|---|-------|-----------|
| C1 | SHAs: arestas `9f378c2c…`, resolução `eaa71d64…` | PASS |
| C2 | Linhas: arestas 106.761, resolução 83.719, closures 1.068 (= 1.147 − 79 Onda A), eventos 99, specs 8.454, reflexão 11.078, vtable 1.415, bl_to_generic 106.761 | PASS |
| C3 | Somas do `result.json`: direto 311.706+106.761=418.467; callers 227.097+84.609 e 97.592+9.169; BLR 1.103+11.781+70.835; reflexão 10.931+147; genéricos 7.021+241+2+1.190=8.454 | PASS |
| C4 | Categorias BLR recomputadas do arquivo (13 categorias, soma 83.719) | PASS |
| C5 | Buckets de junção recomputados do arquivo (singleton 1.103, candidato 11.781, no_interface_got 3.952, no_join 1.707, empty 97, sem campo 65.079) | PASS |
| C6 | Cross-tab própria × irmão: helper→interface 13.406/13.477 (99,5%); vtable→virtual 10.150/10.242 (99,1%); delegates 505/505; incoming→other 13.867/13.867; field_load 5.289/10.235/17.481 | PASS |
| C7 | Re-varredura BL/B própria: recupera **311.706/311.706** pares de `bl_map` (0 perdidos, 0 novos em método); **106.761** pares novos a ponteiros genéricos; 1.099.456 outros alvos; alvos distintos 29.407; conjunto (site,alvo) **idêntico** ao arquivo de arestas (0 só-num-lado) | PASS |
| C8 | Atribuição de chamador (método/eh_frame) coincide em 106.761/106.761 | PASS |
| C9 | Amostra 60 arestas: palavra decodifica BL/B para o alvo (46 BL, 14 B); alvo em ponteiros genéricos; `target_method_definition_index`, nome e args de instanciação verbatim do spec | PASS |
| C10 | Amostra BLR n=164 re-classificada: 145/164 por família à primeira; as 19 divergências aparentes resolvem-se a favor do autor (ver nota abaixo) — **164/164** após correção do meu mapeamento; offsets vtable 12/12 em 0x168..0x1c8; helper presente em 200/200 `helper_pair_load` amostrados | PASS |
| C11 | Reflexão: xtab própria × irmão vigente exata (10.798/132/1 + 140/7); irmão vigente 1 resolved + 139 partial + 10.938 unknown | PASS |
| C12 | Slots vtable: 1.415/1.415 `empty_in_abstract_type`, 408 tipos, todos com flags 0x80 sem 0x20 | PASS |
| C13 | Specs genéricos: 7.021 abertos + 241 via invoker + 1.190 nunca chamados = 8.452 explicados; **2 restantes nomeados** (`IJwtDecoder.Decode` mdi 111895 e 118103, `null_pointer_no_invoker_row`) | PASS |
| C14 | Eventos: 90 sem BL + 9 add null = 99; irmão vigente confirma os **99 como unknown** e resolve effects de 345/458 (contexto novo, ver D1) | PASS |
| C15 | Closures: os **7 feeders verificados** — 1 BL cada para o `.ctor` genérico compartilhado (sites 0x2562dc4, 0x24e89a0, 0x2f8dd3c, 0x3057d60, 0x25cb178, 0x25cb3dc, 0x25cc048); os 39 `empty_methods` são exatamente os 39 field-only do irmão | PASS |
| C16 | Gates: `adrp @0x1b363b4` word `0xf0014e08` ✓; `0x1921558 = blr x9` (`0xd63f0120`) ✓; definidores computed em `0x1bd0100` (`cmp x8,#2`) e `0x2e0d430` (`ldrb w8,[x0,#0x135]`) ✓; helper `0x1b7ba44`, ctor `0x305a558`, remove `0x3cdc120` são inícios de função (prólogos) ✓; delta 0x4000 presente nos LOADs (re-derivado; deltas 0x0/0x4000/0x8000/0xc000/0x10000/0x14000/0x18000/0x1c000) ✓ | PASS |
| C17 | `vtable_base_intersection: [0,8]` só no passo 1 (população errada) e registrado como superseded; passo 2a `[]`; `remount_report.json` traz ambos os campos | PASS (ressalva tratada) |
| C18 | Campo `implementations` do artefato do irmão INTERFACES = `"unknown"` nas 83.719 linhas; junção usada é `join`/`join_key`/`implementation_count` | PASS (ressalva tratada) |
| C19 | 9 filhos Onda A copiados verbatim (counts + veredito) | PASS |
| C20 | Base Onda A: direto 311.706, indireto 83.719, veredito `accept-partial` | PASS |
| C21 | Sanidades Onda A mantidas: 0 arestas para `add_OnInitAction` (0x1fbd120); aresta Spine `0x205a8b0` presente; BLR HomePlayButton `0x2058174` presente (agora interface/no_join) | PASS |
| C22 | Campos do irmão INTERFACES copiados vs artefato **vigente**: 807 divergências de classe, 855 de join, 478 de implementation_count | **FAIL — ver D1** |
| C23 | Residual closures 1.061 vs irmão vigente (47 sem feeder) | **FAIL — ver D1** |
| C24 | `sibling_onda_b_children_not_delivered` lista CLOSURES e EVENTS×2 como não entregues; os três entregaram depois da remontagem | **FAIL — ver D1** |
| C25 | `distinct_direct_targets_named` 38.917 e `distinct_direct_callers_named` 65.907 são valores da Onda A, não do grafo aumentado | **FAIL — ver D2** |
| C26 | Média 493,5 / mediana 604 descritas como do conjunto candidato; são dos 12.884 joined (média dos candidatos = 539,6) | **FAIL — ver D3** |

### Nota sobre C10 (as 19 divergências aparentes)

- 12× `call_result`: meu tracer parava no `mov x8, x0` imediatamente
  antes do site; em todos os 12 há um `bl` imediatamente antes do `mov`
  (ex.: `bl #0x1b886ac @0x3cf1964; mov x8,x0 @0x3cf1968; blr x8`) — o
  registrador é de fato o retorno da chamada. Autor correto; meu mapeamento
  era ingênuo.
- 5× `pair_load_other_data`: `ldp x8/x9, x2/x3, [x0]` — exatamente o padrão
  que o autor define para a categoria. Autor consistente com a própria regra.
- 1× `stack_spill` (`0x1c29e80`): `ldp x20,x19,[sp,#0x30]` — restore de
  pilha; meu tracer não checava a base do `ldp`.
- 1× `computed_or_other` (`0x2e0d470`): o definidor é `ldrb w8,[x0,#0x135]`
  (carga de byte, não de ponteiro) — a classificação "computed" é
  defensável; fronteira de julgamento, sem efeito no resíduo.

## Defeitos

### D1 — MATERIAL (registro): montagem defasada em relação aos irmãos vigentes

**Evidência (mtimes UTC):** CALLGRAPH `result.json` 01:44:51, `notes.md`
01:45:38. Depois: INTERFACES `blr_classification.jsonl` + `result.json`
01:48:22–23 (re-executado); CLOSURES `result.json` 01:57:10; EVENTS
`result.json` 02:45:41. A comparação total (C22) mostra 807/855/478
divergências nos campos copiados do irmão INTERFACES.

Valores do CALLGRAPH (versão antiga do irmão) → **vigentes** (recomputados
por mim do artefato vigente):

| campo | CALLGRAPH | vigente |
|---|---:|---:|
| sites interface | 18.640 | **19.447** |
| joined | 12.884 | **13.361** |
| singleton | 1.103 | **1.167** |
| em conjunto candidato | 11.781 | **12.194** |
| sem conjunto (BLR) | 70.835 | **70.358** |
| interface não-joined | 5.756 | **6.086** |
| join sets distintos | 1.080 | **1.119** |
| implementações listadas | 49.782 | **50.390** |
| mediana conjunto candidato | 604 | 604 (inalterada) |
| média conjunto candidato | — | 534,2 (ver D3) |

- **Closures:** `closures_without_static_feeder_remaining: 1061` →
  **47** sem feeder estático (irmão vigente: `with_feeder` 1.100). Os
  1.021 "sem BL" do CALLGRAPH têm feeder no irmão vigente (1.021/1.021
  verificados por `type_definition_index`). Combinando as duas definições
  de feeder (BL + referência estática), restam **40 sem feeder de nenhum
  tipo**: os 39 field-only + tdi 3886 (`<>c`, o caso `ctor_null_vaddr`).
- **Eventos:** o número 99 está confirmado pelo irmão vigente (os 99
  eventos do CALLGRAPH são `unknown` lá), mas o irmão resolveu effects de
  **345/458** eventos — contexto que a re-montagem deve registrar; e
  scene-subscribers vigente tem remove 6/0 (a cópia Onda A diz 5/1).
- `sibling_onda_b_children_not_delivered` deve listar só
  GENERICS/instantiation-identity, GENERICS/invokers-rgctx e
  DELEGATES/indirect-call-census (estes três seguem sem entrega na Onda B;
  não há diretórios deles em `t024-onda-b/work/`).
- `sibling_onda_b_delivered` (INTERFACES) e `residual_unknown`
  (`indirect_blr_interface_joined_singleton`, `…_candidate_set`,
  `…_not_joined`, `interfaces_sites_not_joined`,
  `closures_without_static_feeder_remaining`) devem ser atualizados com os
  valores vigentes acima; `notes.md` §§2.4, 3.2, 6, 9 e 11 igualmente.

**Prescrição (fix-up):** re-executar `scripts/remount_callgraph.py` contra
os artefatos vigentes dos irmãos (sem re-varrer BL/B, sem re-classificar
BLR — o grafo e as classificações não mudam; só a junção e os contadores).
Re-verificar com os checks C22–C24 desta revisão. Não é `pending`: nenhum
defeito no trabalho em si exige nova análise.

### D2 — contadores de distintos não atualizados para o grafo aumentado

**Evidência:** `result.json` traz `distinct_direct_targets_named: 38917`
e `distinct_direct_callers_named: 65907` — os valores exatos da Onda A.
Recontagem própria do grafo aumentado (418.467 arestas): alvos distintos
38.917 (bl_map) ∪ 29.407 (genéricos), interseção 0 → **68.324**; chamadores
nomeados distintos por mdi 65.907 ∪ 16.330 novos → **69.468**.

**Prescrição:** recalcular os dois campos na re-montagem (D1) a partir da
união bl_map + arestas genéricas.

### D3 — menor: população errada nas estatísticas do conjunto candidato

**Evidência:** `notes.md` §3.2: "11.781 em conjunto candidato de tamanho
2–1.505 (mediana 604, média 493,5, máx. 1.505…)". Recomputado do próprio
arquivo do autor: sobre os 11.781 candidatos, mediana 604 ✓, máx. 1.505 ✓,
mas média **539,6**; 493,5 é a média sobre os **12.884 joined** (incluindo
os 1.103 singletons; a mediana 604 coincide nas duas populações).

**Prescrição:** corrigir a frase em §3.2 (estatísticas dos joined vs. dos
candidatos) e recalcular para a população vigente na re-montagem.

### D4 — menor (rastreabilidade): os 7 feeders sem site/alvo no artefato

**Evidência:** as linhas `feeder_found_via_generic_instantiation_vaddr`
em `closures_classification.jsonl` não registram o site nem o alvo do BL.
Re-derivação própria (ver C15): cada um tem exatamente 1 BL para o `.ctor`
genérico compartilhado:

| closure (tdi) | site | alvo |
|---|---|---:|
| `<>c__DisplayClass5_0`1` (1258) | 0x2562dc4 | 0x2714b08 |
| `<>c__DisplayClass80_0`1` (1386) | 0x24e89a0 | 0x27175b4 |
| `<>c__DisplayClass6_0` (3871) | 0x2f8dd3c | 0x2715380 |
| `<>c__DisplayClass1_0` (3887) | 0x3057d60 | 0x2710b74 |
| `<>c__DisplayClass31_0`1` (5011) | 0x25cb178 | 0x2712668 |
| `<>c__DisplayClass51_0`1` (5015) | 0x25cb3dc | 0x271475c |
| `<>c__DisplayClass17_0`1` (5060) | 0x25cc048 | 0x2710674 |

**Prescrição:** incluir `feeder_site`/`feeder_target` nas 7 linhas (ou
referenciar o grafo) na re-montagem.

## Ressalvas (não-defeitos)

### R1 — fronteira `pair_load_other_data` × `helper_pair_load`

Nos 5 `pair_load_other_data` amostrados, há um `bl` ao helper 0x1b7ba44
textualmente na janela de 12 instruções antes do site — mas a checagem de
janela é textual, não por caminho: em `0x35579e8` o `bl` está noutro bloco
básico (seguido de `b #0x3557a34`; o `ldp` está no bloco 0x35579d0). A
classificação do autor repousa na forma do par (`ldp x8,x2/x3`) e é
aplicada consistentemente; o resíduo não muda (alvo unknown em qualquer
caso; a informação de interface vive no campo de junção do irmão).
Prescrição: nota de método apenas; sem re-trabalho.

### R2 — definições de "feeder" diferentes entre CALLGRAPH e CLOSURES

O CALLGRAPH conta feeder por BL direto (79 Onda A + 7 genéricos); o irmão
CLOSURES conta feeder por referência estática (GOT/uso classificado:
1.100). Os 7 tipos com feeder genérico são classificados pelo irmão como
não-reais (`real_closure: false`, generic sharing, sem corpo nativo) e sem
feeder estático — sem contradição, porque são definições diferentes: o BL
atinge a instanciação compartilhada do `.ctor`, que é função nativa real.
O resíduo combinado vigente é 40 sem feeder de nenhum tipo (D1).
Prescrição: registrar a diferença de definição na re-montagem.

### R3 — `implementations` obsoleto e `vtable_base_intersection [0,8]`

Ambos já tratados corretamente pelo autor (`notes.md` §§2.4, 3.1, 11 item 7;
`remount_report.json` guarda `[0,8]` como superseded e `[]` como vigente).
Nenhuma ação; registro aqui apenas porque o enunciado da revisão pediu
verificação explícita.

## Veredito adjudicado

**`accept-partial`** — igual ao proposto. O grafo direto aumentado
(418.467 arestas), as 83.719 classificações BLR, os resíduos de reflexão,
vtable, closures, eventos e specs genéricos verificam por re-derivação
independente; o residual unknown material permanece (BLR sem conjunto
70.358; reflexão invocadora 140; specs genéricos 2; closures 40 sem feeder
de nenhum tipo; eventos 99). Os defeitos D1–D4 são de registro/rastreabilidade
e se resolvem com a re-montagem prescrita; nenhum deles exige nova análise
nem muda o veredito. Não é `accept` (o registro entregue está defasado em
relação aos irmãos vigentes) nem `pending` (nada no trabalho em si está
bloqueado ou incorreto em substância).

## Arquivos desta revisão

- `review.md` (este arquivo), `review.json`
- `verify_part1.py` — SHAs, linhas, somas, recomputo dos jsonl (66 checks)
- `verify_part2.py` — re-varredura BL/B própria + amostra de 60 arestas (9 checks)
- `verify_part3.py` — comparação total vs INTERFACES vigente, gates, `vtable_base_intersection`, `implementations` (10 PASS; 3 FAIL = D1; 2 FAILs iniciais nos sites `computed_or_other` eram erro do meu check — decodificava o site e não o definidor — resolvidos a favor do autor em C16)
- `verify_part4.py` — re-classificação própria de 164 sites BLR
- `verify_part5.py` — irmãos vigentes CLOSURES/EVENTS/REFLECTION, base Onda A, filhos verbatim (22 checks)
