# Re-revisão independente — fix-ups EVENTS + REFLECTION (Onda B do T024)

**Re-revisor:** independente (não é o autor dos fix-ups nem o revisor original).
**Base:** índice rev 2372 (sem deriva; nada escrito no GitHub).
**Método:** re-derivação própria a partir dos arquivos em disco e dos bytes de
`libil2cpp.so` / `global-metadata.dat` (SHAs verificados antes do uso:
`b63661fa…` / `1ea14cf5…`, iguais aos registrados). Os fix-ups foram julgados
pelos arquivos aplicados em
`fixups/EVENTS-REFLECTION/`, confrontados com os originais intactos em
`work/` — não pelo relatório do trabalhador (`fixup.md`). Nada do repo foi
executado; nenhum clone, download ou escrita no GitHub.

**Vereditos finais adjudicados (esta re-revisão adjudica vereditos):**

| Filho | Veredito original (Onda B) | Veredito final | Motivo |
|---|---|---|---|
| T024/EVENTS/declarations | accept-partial (D1 material) | **accept** | D1 verificado correto a partir dos bytes; nenhuma contagem muda; evento 267 segue `partial` por desenho. Resíduos O1/O2/O3 são só prosa (ver § Resíduos). |
| T024/REFLECTION/call-sites | accept-partial (D1 doc) | **accept** | D1 verificado correto contra os artefatos; jsonl/result.json intocados. |
| T024/EVENTS/scene-subscribers | accept (R1 prosa) | **accept** | R1 verificado correto contra o header do metadata. |

## 1. EVENTS/declarations — D1 (material) — VERIFICADO

### 1.1 Diff aplicado: exatamente 1 linha por jsonl

- `subscriber_handlers.jsonl`: 2.587 linhas nos dois lados; **só a linha 1325
  (índice 1324) difere**. Linha completa nova:
  `{"event_index": 267, ..., "status": "likely", "via": "array_roundtrip",
  "handler": {"method_definition_index": 12811, "method":
  "<>c__DisplayClass12_0.<EnsureOnReadyPostLoad>b__0", "via": "got",
  "site": "0x1e5cb48"}, "ctor_site": "0x1e5cb58"}` — idêntica à prescrita,
  exceto a `via` (`array_roundtrip`, conforme recomendado).
- `events_resolved.jsonl`: 458 linhas nos dois lados; **só a linha 268
  (índice 267, evento 267) difere**; a entrada `likely` passa a
  `{"method_definition_index": 12811, "method": "...b__0", "vias":
  ["bl_subscriber"], "sites": ["0x1e5cbf4"], "status": "likely"}`.
- Varredura de valores: no `subscriber_handlers.jsonl` aplicado,
  `handler.site 0x1e5cb48` 1× (a 267), `0x1e5cb88` 1× (a 268),
  `ctor_site 0x1e5cb58` 1×, `0x1e5cb98` 1× (a 268), handler mdi 12811 1×,
  handler mdi 12812 1× (a 268), `array_roundtrip` 1× (só a 267).
  `last_ctor_only` segue 4× — as outras 4 arestas `likely`, intocadas.

### 1.2 Aresta 268 intacta e correta

Aresta (268, subscriber, `0x1e5cc30`): mdi 12812 (`b__1`),
`handler.site 0x1e5cb88`, `ctor_site 0x1e5cb98`, `via: last_ctor_only`,
`status: likely`; evento 268 segue `partial`, com a entrada `likely`
`{"method_definition_index": 12812, ..., "sites": ["0x1e5cc30"]}`. Nada nela
mudou (byte-idêntica ao original).

### 1.3 Contagens idênticas ao `result.json` original (recontagem do zero)

- `subscriber_handlers.jsonl` aplicado: 2.557 resolved / 6 resolved_virtual /
  2 virtual_no_override / 5 likely / 17 unresolved — iguais ao original.
- `events_resolved.jsonl` aplicado: effects 345 resolved / 6 partial /
  2 resolved_virtual / 1 virtual_no_override / 104 unknown; 1.231 entradas
  de handlers; 116 entradas unresolved — iguais ao original.
- Evento 267 segue `partial` (handlers `resolved` + 1 `likely` + 1 remover
  não resolvido, `load_from:x9+0x3` em `0x1e5c908`).

### 1.4 `via: array_roundtrip` é factualmente correta — re-derivado dos bytes

Desassembly próprio (capstone, só infra comum `t024_common` para ELF/
metadata/GOT) de `EnsureOnReadyPostLoad` (mdi 12799, `0x1e5c9d0–0x1e5cc7c`):

- `x27`/`x28` carregados no prólogo do loop: `adrp x27, #0x41bc000` +
  `ldr x27, [x27, #0x6d0]` (0x1e5ca5c) e `adrp x28` + `ldr x28, [x28,
  #0x6d8]` (0x1e5ca60). Decodificação do token GOT, independente:
  slot `0x41bc6d0` → tag 3, índice **12811** (`b__0`); slot `0x41bc6d8` →
  tag 3, índice **12812** (`b__1`). Nomes conferidos no índice:
  12811 = `<>c__DisplayClass12_0.<EnsureOnReadyPostLoad>b__0`,
  12812 = `...b__1`.
- `x29 = 0x20` (`mov w29, #0x20`, 0x1e5ca6c), incrementado **só** em
  `add x29, x29, #8` (0x1e5cc3c), **depois** dos dois sites. Dentro de uma
  iteração, `x29` vale `0x20` no store e no load.
- **D1:** `ldr x2, [x27]` (0x1e5cb48, método 12811) → `.ctor` `bl #0x28802a0`
  (0x1e5cb58) → `add x0, x24, x29` com `x24 = [x19, #0x50]` (array A,
  0x1e5cb40/0x1e5cb6c) → `str x22, [x0]` (0x1e5cb74): o delegate D1 é
  guardado em array A, byte offset `0x20`.
- **Site 267 (0x1e5cbf4):** `ldr x9, [x19, #0x50]` (array A, 0x1e5cbd0) →
  `ldr x1, [x9, x29]` (0x1e5cbec, `x29 = 0x20`) → `bl #0x227dc1c`
  (0x1e5cbf4). O alvo `0x227dc1c` é `LevelDropArea.add_OnItemEndDropAction`
  (mdi 30624) — o `add_` do evento 267. O delegate consumido é **D1 =
  `b__0` (mdi 12811)**, via store/load por array no mesmo offset e na mesma
  iteração. `last_ctor_only` era de fato falso para esta aresta;
  `array_roundtrip` é a descrição correta.
- **D2 / site 268 (0x1e5cc30):** mesma estrutura com array B
  (`[x19, #0x58]`): `ldr x2, [x28]` (0x1e5cb88, 12812) → `.ctor`
  (0x1e5cb98) → `str x22, [x0]` com `x0 = [x19, #0x58] + x29`
  (0x1e5cbb4); site: `ldr x9, [x19, #0x58]` (0x1e5cc0c) → `ldr x1, [x9,
  x29]` (0x1e5cc28) → `bl #0x227dd7c` = `add_OnItemPickUpAction`
  (mdi 30626), o `add_` do evento 268. D2 = `b__1` — correto e intocado.
- Ramificações entre store e site (`cbz`/`b.hs` em 0x1e5cb5c–0x1e5cb68,
  0x1e5cb9c–0x1e5cba8, 0x1e5cbc0–0x1e5cbe0, 0x1e5cbfc–0x1e5cc1c) desviam para
  `0x1e5cc44`/`0x1e5cc78` (saída do loop) — nunca alcançam o site sem os
  dois stores. A correspondência vale por iteração.
- `status` mantido `likely`: correto — o round-trip por array continua sem
  prova de identidade (não promovido a `resolved`), conforme prescrito.

**D1: RESOLVIDO.** Nenhum resíduo deste defeito.

## 2. REFLECTION/call-sites — D1 (só `notes.md`) — VERIFICADO

### 2.1 Diff aplicado: só prosa, exatamente o prescrito

`notes.md` do fix-up difere do original em 9 trechos, todos de números:
tabela 6.023→**6.031** (56,8→56,9%), 3.140→**3.142** (29,6%),
1.328→**1.318** (12,5→12,4%); ocorrências no corpo 6.023→6.031 (4×),
3.140→3.142, 1.328→1.318; total `load_from_unk` 1.345→**1.335 (motivo
exato)**; e o registro adicionado de que 6.023 é a contagem do crosscheck.
No arquivo aplicado, `6.023` ocorre 1× (só na frase de registro);
`3.140`, `1.328`, `1.345` ocorrem 0×.

### 2.2 Números recontados dos artefatos originais (stdlib, soma direta)

- `reflection_call_sites.jsonl` (original, 11.078 linhas): GetTypeFromHandle
  10.602, todos `unknown`. Famílias por soma independente do
  `unknown_reason`: `non_token_block_6390` **6.031**, `field_load:…`
  **3.142**, `load_from_unk` (exato) **1.318**, `call_result:…` **106**,
  outros 5 (`addr_load` 4 + `load_from_const` 1). Soma: 10.602 ✓.
  Percentuais: 6.031/10.602 = 56,9%; 3.142/10.602 = 29,6%;
  1.318/10.602 = 12,4% ✓.
- `result.json` original (`counts.unknown_reasons`): `non_token_block_6390`
  = 6.031, `load_from_unk` = **1.335** ✓ (recontagem direta em todas as
  APIs: motivo exato 1.335; com substring, 1.341 — nenhum critério dá
  1.345, confirmando que o valor antigo era de run anterior).
- `got_scan_summary.json` do filho CLOSURES (`reflection_crosscheck`):
  `gtfh_sites_with_direct_slot_handle` = **6.023** ✓ — a frase de registro
  no `notes.md` corrigido está correta: 6.023 é a contagem do crosscheck
  (só handles diretos de slot), não a contagem final de motivos (6.031).

### 2.3 jsonl/result.json não tocados

O diretório do fix-up contém **só** `notes.md` — `reflection_call_sites.jsonl`
e `result.json` nem foram copiados para cá, e os originais em `work/` não
foram alterados (o fix-up declara isso e a árvore confirma: nenhum outro
arquivo existe no diretório do fix-up).

**D1: RESOLVIDO.** Nenhum resíduo deste defeito.

## 3. EVENTS/scene-subscribers — R1 (só `notes.md`) — VERIFICADO

### 3.1 Diff aplicado: exatamente a frase prescrita

`notes.md` do fix-up difere do original num único trecho (seção D1):
"`attributesInfo` fica em 16009380 com 347.544 B" →
"`attributesInfo` fica em **15661836**, 347.544 B = 43.443 entradas de 8 B,
terminando em **16009380**". Nenhum outro número da seção mudou.

### 3.2 Números re-derivados do `global-metadata.dat` (leitura crua do header)

- Par de header pos 200: offset 14.884.804, tamanho 777.032 (blobs).
- Par de header pos 208: offset **15.661.836**, tamanho **347.544** ✓ —
  é `attributesInfo`.
- Par de header pos 216: offset 16.009.380, tamanho 33.396 — a região
  seguinte, não `attributesInfo` ✓ (a frase seguinte das notes, já
  correta, diz que 16009380/16042776 não são attributesInfo/attributeTypes).
- Aritmética: 15.661.836 + 347.544 = **16.009.380** ✓; 347.544 / 8 =
  **43.443** entradas ✓.
- Última entrada (índice 43.442, offset 16.009.372): token `0x20000000`,
  startIndex **777.029** ✓. O startIndex aponta para os últimos 3 bytes da
  região de blobs (14.884.804 + 777.029 = 15.661.833; região termina em
  15.661.836 = início de attributesInfo): esses 3 bytes são `CC CC CC` ✓ —
  a frase de padding das notes está correta.
- `startIndex` não-decrescente nas 43.443 entradas (varredura completa,
  0 violações) ✓.

**R1: RESOLVIDO.** Nenhum resíduo deste defeito.

## 4. Observações O1/O2/O3 da revisão original de declarations — adjudicação

O fix-up prescrito não incluía O1/O2/O3, e elas não foram aplicadas
(`notes.md` e `result.json` de declarations não foram alterados — correto,
fora do escopo). Adjudicação:

- **O1 — MERECE virar resíduo documentado (prosa, severidade baixa,
  não-bloqueante).** O parágrafo de `notes.md` (linhas 98–101) ainda afirma
  que nos 5 `likely` "o delegate é guardado num `Dictionary` e recuperado
  por `get_Item`". Isso vale só para 2 das 5 arestas (as de
  `LevelCatTunnel.Awake`, ev265/ev268); as outras 3 usam outro mecanismo:
  ev267/ev268 (`EnsureOnReadyPostLoad`) usam **store/load por array** —
  agora explicitado no próprio dado corrigido (`via: array_roundtrip`) — e
  ev388 usa **store/load por slot**. O dado corrigido e a prosa agora se
  contradizem. O `result.json` original carrega a mesma generalização no
  resíduo ("5 arestas `likely` (delegate via Dictionary)"). Recomendação:
  corrigir o parágrafo por aresta (2× Dictionary/get_Item, 2× array
  round-trip, 1× slot) e o resíduo do `result.json` no momento da montagem
  da proposta — edição de prosa de 2 linhas, sem re-derivação. Não bloqueia
  o aceite: nenhum dado, contagem ou status depende dessa frase.
- **O2 — observação cosmética; registrar, não bloquear.** `notes.md` linha
  20–21: "Handlers únicos (deduplicados por método...): 1.231". O 1.231 é a
  soma das entradas `handlers` deduplicadas **por evento** (recontado aqui:
  1.231 ✓); métodos globalmente distintos são 1.224 (1.205 mdis simples,
  segundo a revisão original). Sugerir a frase "1.231 entradas de handler
  deduplicadas por evento; 1.224 métodos distintos no total". Não é erro
  de dado; é precisão de rótulo.
- **O3 — observação cosmética; registrar, não bloquear.** O rótulo
  `load_from:x9+0x3` (removers de 267/268, `ldr x1, [x9, x20, lsl #3]`)
  usa o `0x3` do `lsl #3` (escala), não `+3` bytes. Classe
  (`unresolved_load`) correta. Sugerir `load_from:x9[idx,lsl#3]`. Não
  bloqueia.

## 5. Vereditos finais

- **EVENTS/declarations: accept.** D1 material resolvido e verificado a
  partir dos bytes; contagens intactas; evento 267 segue `partial` por
  desenho (remover não resolvido). Resíduos documentados: O1 (prosa do
  mecanismo dos 5 `likely` + resíduo do `result.json`), O2, O3 — todos
  documentação, nenhum bloqueante.
- **REFLECTION/call-sites: accept.** D1 resolvido e verificado contra os
  artefatos; nenhuma outra pendência deste filho.
- **EVENTS/scene-subscribers: accept (confirmado).** R1 resolvido e
  verificado contra o header do metadata; nenhuma outra pendência.

**Resíduos restantes no escopo desta re-revisão:** só O1/O2/O3 de
declarations (prosa). Nenhum resíduo dos fix-ups D1/R1. Nada foi montado
na fila; nada foi tocado na fila; nada foi enviado ao GitHub.

## Arquivos desta re-revisão

- `review.md` (este) + `review.json`
- `rereview_check.py` — verificações executadas (diffs, recontagens,
  decodificação GOT, desassembly do loop, leitura crua do header,
  varredura de startIndex)
