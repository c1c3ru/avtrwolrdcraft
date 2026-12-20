# Re-revisão independente — T024/CALLGRAPH/assembly (Onda B, fix-ups D1–D4)

**Re-revisor:** agente independente (não é o autor dos fix-ups).
**Método:** re-derivação própria com script escrito do zero
(`rereview_check.py`, neste diretório) — não executa nem importa o script do
trabalhador (`remount_callgraph_fixup.py`). Cada número foi re-lido dos
arquivos em disco: aplicados (`fixups/CALLGRAPH/`), originais
(`work/T024__CALLGRAPH__assembly/`) e irmãos vigentes
(`fixups/INTERFACES/`, `fixups/EVENTS-REFLECTION/`,
`work/T024__CLOSURES__candidates/`, `work/shared/`, `t024-onda-a/work/`).
**Resultado do script: 116 PASS, 0 FAIL.**

## Veredito adjudicado: **accept-partial**

Os 4 fix-ups estão corretos e completos, verificados por re-derivação
independente. O veredito do filho permanece **accept-partial** (não sobe
para accept): o resíduo estrutural continua grande — 70.296 sites BLR sem
conjunto candidato, 140 invocadores de reflexão unknown, 40 closures sem
feeder de nenhum tipo, 99 eventos sem subscriber, 2 specs genéricos sem
invoker, e GENERICS ×2 + DELEGATES seguem não entregues. Nada encontrado
que justificasse rebaixar para pending.

## D1 (material) — re-montagem contra os artefatos vigentes: VERIFICADO

- **Insumo vigente de fato usado:** `fixups/INTERFACES/blr_classification.jsonl`
  (corrida 6) — arquivo distinto da corrida 5 (`work/.../blr_classification.jsonl`),
  com joined **13.423** (não 13.361), sites interface **19.700**, resíduos
  4.390 `no_interface_got` / 1.789 `no_join` / 98 `joined_empty`, 1.160 join
  sets, 51.060 implementações listadas. Campo `implementations` ausente das
  83.719 linhas (0 ocorrências).
- **Comparação total** dos 5 campos do irmão na resolução aplicada
  (83.719 linhas, sites únicos, ordenada por site): **0 divergências**.
  Campos próprios intactos vs. o original: **0 divergências**.
- **Junção linha × conjunto:** cada linha joined bate com o seu conjunto em
  `interface_join_sets.jsonl` (`join_key`, `implementation_count`, interface):
  **0 divergências**; chaves `(interface_types_index, method_index)` únicas;
  0 joined sem `join_key`.
- **A defasagem existia de fato:** o arquivo original divergia da corrida 6
  em 1.067 (classe), 1.108 (join), 539 (join_key), 540
  (implementation_count) e 542 (interface) linhas — o D1 era necessário.
- **Balanço re-derivado:** direto 311.706 → **418.467** arestas
  (311.706 + 106.761); singleton **1.195**, conjunto candidato **12.228**,
  sem conjunto **70.296**; 1.195+12.228+70.296 = 83.719 ✓;
  13.423+6.277 = 19.700 ✓.
- **Arestas genéricas byte-idênticas ao original:** SHA-256
  `9f378c2ce48d9e11…` nos dois; 106.761 linhas; 29.407 alvos distintos;
  chamadores 97.592 nomeados / 9.169 eh_frame / 0 unknown; 0 alvos
  compartilhados por >1 spec.
- **Cross-tab** categoria própria × classe do irmão: helper→interface
  13.477/13.477 (100%); vtable→virtual 10.150/10.242 (99,1%);
  delegate exact+generalized→delegate 505/505; incoming→other
  13.867/13.867; field_load→interface 253 (os novos D-B1).
- **Irmãos vigentes confirmados nos arquivos:** CLOSURES 47 sem feeder
  (1.147 linhas); EVENTS effects 345/6/2/1/104, 99 sem subscriber, só a
  linha do evento 267 difere work × fixup, handler **mdi 12811**
  (`b__0`, `likely`, via `array_roundtrip`, handler.site 0x1e5cb48,
  ctor_site 0x1e5cb58), evento segue `partial`; scene-subscribers remove
  **6/0**; REFLECTION 1 resolved / 139 partial / 10.938 unknown; cross-tab
  reflexão própria × irmão exata (10.798/132/1 + 140/7).

## D2 — distintos do grafo aumentado: VERIFICADO (re-derivados)

- `bl_map.jsonl`: 38.917 alvos distintos, 311.706 sites. Interseção com os
  29.407 alvos genéricos = **0**. União: **68.324** ✓.
- Chamadores Onda A re-derivados por bisect em `method_starts.jsonl`:
  **65.907** — reproduz exatamente o valor registrado, o que valida o
  método. Chamadores genéricos distintos: 16.330, dos quais **3.561**
  novos. União: **69.468** ✓.

## D3 — média/mediana dos candidatos: VERIFICADO

População = **sites joined** (um `implementation_count` por site joined),
não conjuntos distintos — ver ressalva abaixo.

| população | n | mín. | mediana | média | máx. | >100 |
|---|---:|---:|---:|---:|---:|---:|
| joined (incl. singletons) | 13.423 | 1 | 604 | 485,4 | 1.505 | 7.685 |
| candidatos (tamanho ≥ 2) | 12.228 | 2 | 604 | 532,8 | 1.505 | 7.685 |

- O 539,6 citado na revisão vinha de arquivo defasado: a média dos
  candidatos na **corrida 5** (re-derivada por site) é **534,2** — o valor
  "antes" do fix-up — e na corrida 6 é 532,8. Nenhuma das duas é 539,6.
- **Ressalva de definição (não é defeito):** se a população fosse os
  1.160 conjuntos distintos de `interface_join_sets.jsonl`, os números
  seriam outros (mediana 7, média 71,8; 705 conjuntos com tamanho ≥ 2).
  Um conjunto grande é referenciado por muitos sites, por isso a mediana
  por site (604) difere da mediana por conjunto (7). Os números
  reportados são os por site, coerentes com a prescrição e com o §3.2 de
  `notes.md`; quem re-derivar a partir do arquivo de sets sem pesar por
  site chegará a outro valor — a definição precisa ficar explícita.

## D4 — site/alvo nas 7 linhas de feeder genérico: VERIFICADO

- `closures_classification.jsonl` aplicado (1.068 linhas): **exatamente 7
  linhas diferem** do original, cada uma por **exatamente os 4 campos
  novos** (`feeder_site`, `feeder_target`, `feeder_target_method`,
  `feeder_target_spec_index`); as outras 1.061 estão intactas.
- tdis: 1258, 1386, 3871, 3887, 5011, 5015, 5060 — todas entre as 47 sem
  feeder estático do irmão.
- **7/7 pares (site, alvo) são arestas do grafo re-montado**; cada alvo é
  o `direct_method_pointer` do spec indicado e o método é o `.ctor` da
  closure (verificado contra `method_specs_identity.jsonl`):

| tdi | feeder_site | feeder_target | método | spec |
|---|---|---|---|---|
| 1258 | 0x2562dc4 | 0x2714b08 | `<>c__DisplayClass5_0`1..ctor` | 833 |
| 1386 | 0x24e89a0 | 0x27175b4 | `<>c__DisplayClass80_0`1..ctor` | 1071 |
| 3871 | 0x2f8dd3c | 0x2715380 | `<>c__DisplayClass6_0..ctor` | 871 |
| 3887 | 0x3057d60 | 0x2710b74 | `<>c__DisplayClass1_0..ctor` | 632 |
| 5011 | 0x25cb178 | 0x2712668 | `<>c__DisplayClass31_0`1..ctor` | 703 |
| 5015 | 0x25cb3dc | 0x271475c | `<>c__DisplayClass51_0`1..ctor` | 815 |
| 5060 | 0x25cc048 | 0x2710674 | `<>c__DisplayClass17_0`1..ctor` | 603 |

- **Resíduo combinado: 40** = 47 sem feeder estático − 7 com feeder BL.
  Decomposição verificada: **39 field-only** (`empty_methods_real_closure_unknown`)
  **+ tdi 3886** (`<>c`, `ctor_null_vaddr`).

## `result.json` aplicado: VERIFICADO

- Todas as somas conferem: direto 418.467; BLR 1.195+12.228+70.296;
  interface 13.423+6.277; resíduo 4.390+1.789+98; reflexão 10.931+140+7;
  D2 68.324/69.468; D3 mediana 604, médias 532,8/485,4; closures 47/40/7.
- **Filhos da Onda A verbatim: 9/9** (counts + veredito + on_disk
  conferidos contra os `result.json` vivos da Onda A).
- `siblings_onda_b` confere com os vivos (INTERFACES 13.423, CLOSURES 47,
  EVENTS 345, scene-subscribers 6/0, REFLECTION 1/139/10.938);
  `sibling_onda_b_children_not_delivered` = GENERICS ×2 + DELEGATES.
- Hashes conferidos: resolução SHA-256 `db7f23de756f9f07…` (MD5
  `3ccade1a7af935a0a58a69f23133d3ed`); closures MD5
  `683a727ed3aa315b60129767f8a73cbc`; `result.json` MD5
  `2b0ec746e22692335e27326b711fb91b`.

## Resíduos restantes (para o coordenador)

1. BLR sem conjunto candidato: **70.296** (incl. 33.005 field_load e
   13.867 incoming_argument, ambos interprocedurais por natureza).
2. Junção por slot de vtable/virtual: não derivável nesta onda; fica com o
   irmão INTERFACES/dispatch.
3. Reflexão invocadora: **140** sites unknown (7 partial do irmão).
4. Closures sem feeder de nenhum tipo: **40** (39 field-only + tdi 3886);
   sem feeder estático (definição do irmão): 47.
5. Eventos sem subscriber: **99** (irmão resolveu effects de 345/458).
6. Specs genéricos: **2** sem invoker.
7. Irmãos da Onda B não entregues: GENERICS/instantiation-identity,
   GENERICS/invokers-rgctx, DELEGATES/indirect-call-census.
8. Ressalva D3: os números de média/mediana são por site joined, não por
   conjunto distinto (mediana por conjunto seria 7, média 71,8) — manter a
   definição explícita em qualquer re-derivação futura.

Proposta de fila **não** montada; nada tocado na fila.
