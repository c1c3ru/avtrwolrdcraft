# Revisão independente — T024/EVENTS/declarations (Onda B)

**Veredito adjudicado: accept-partial** (igual ao proposto), com **1 defeito real (D1) de fix-up obrigatório antes do merge** e 3 observações. O defeito é estreito — 1 aresta `likely` em 2.587, sem mudança de status de evento nem de contagem — e o fix-up é mecânico, com evidência em nível de byte prescrita abaixo.

Revisor independente (não é o autor). Nada escrito no GitHub. Método próprio: rastreador linear escrito do zero nesta revisão (`verify_review.py`, `verify2.py`, `verify3.py` neste diretório), usando só a infra comum (`t024_common`, `t024b_common` para tabelas) + capstone + os bytes de `libil2cpp.so` / `global-metadata.dat`. Nenhuma função dos scripts do trabalhador foi importada.

## Amostra re-derivada

37 eventos estratificados (semente 20261219): 15 `resolved` sorteados (119, 130, 147, 208, 222, 237, 294, 314, 344, 356, 365, 376, 403, 406, 424), os 6 `partial`, os 2 `resolved_virtual`, o `virtual_no_override`, 8 `unknown` sem assinante sorteados (34, 48, 112, 152, 284, 323, 337, 346) e os 5 `unknown` com só arestas não resolvidas (31, 330, 331, 334, 335). Além da amostra: **todas** as 139 arestas `via: vtable`, **todas** as 17 arestas `unresolved`, **todos** os 449 corpos `add_`, as 2 atribuições diretas e as 2 correções manuais foram re-derivadas.

## Checks

| # | Check | Resultado |
|---|-------|-----------|
| C1 | Recontagem: 458 eventos; effects 345 resolved / 6 partial / 2 resolved_virtual / 1 virtual_no_override / 104 unknown | PASS |
| C2 | Arestas BL 2.587 = 2.557 resolved + 6 resolved_virtual + 2 virtual_no_override + 5 likely + 17 unresolved; subscribers 1.281 / removers 1.306 | PASS |
| C3 | Campo backing em 449/458 (202 `static_field` + 247 `field`; 9 de interface sem vaddr); `add_bodies`: 448 `standard` + 1 `custom_or_unclassified` (284, forward) + 9 `no_add_vaddr` | PASS |
| C4 | Motivos de unresolved por evento somam 116 = 99 `no_subscriber_no_direct` + 10 `forwarded_delegate` + 2 `runtime_lookup` + 2 `unresolved_load` + 2 `cached_delegate_field` + 1 `closure_capture`; 104 unknown = 99 + 5 (31, 330, 331, 334, 335) | PASS |
| C5 | SHAs dos insumos conferidos: libil2cpp.so `b63661fa…`, global-metadata.dat `1ea14cf5…`, metadata_methods.jsonl `7d6a73ce…` | PASS |
| C6 | Delta `vaddr − file_offset` = `0x4000` re-derivado dos LOADs do ELF (segmento de código `0x1914d6c–0x3f99d80`) | PASS |
| C7 | Metadados do censo copiados verbatim da Onda A: 0 divergências em `event_index/name/declaring_type/token/metadata_offset/census_status/accessors` nos 458 | PASS |
| C8 | Todas as 2.587 arestas: o site existe em `bl_map.jsonl` para o vaddr do `add_`/`remove_` correspondente; 0 sites de `bl_map` para `add_`/`remove_` sem cobertura; os 99 eventos `no_subscriber_no_direct` têm 0 sites BL | PASS |
| C9 | Amostra S1: 56/56 sites são `bl`/`b` reais para o `add_`/`remove_` alvo | PASS |
| C10 | Amostra S1: 36/36 handlers `via: got` re-derivados (token tag 3/6 no GOT slot → mdi idêntico ao alegado) | PASS |
| C11 | **Todas** as 139 arestas `via: vtable` re-derivadas com a fórmula correta — slot = (off − `0x138` − 8) / 16 (entradas `VirtualInvokeData` de 16 B, `methodPtr` em +8) — e conferidas contra **duas** fontes independentes: `vtable_slots.jsonl` (censo Onda A) e a tabela `vtableMethods` lida direto do metadata | PASS (139/139) |
| C12 | **Todas** as 17 arestas `unresolved` corroboradas pela proveniência do delegate no site: arg (330/331/334/335, 282-forward), campo `this+0x40` (388), retorno de `Dictionary.get_Item` `0x28b1b90` (265/268 removers), elemento de array `ldr x1, [x9, x20, lsl #3]` (267/268 removers), closure (31) | PASS |
| C13 | **Todos** os 449 corpos `add_`: lista `calls` re-derivada (`bl` + `b`, alvo `None` nos `b`) idêntica; `cex_site` e `combine_calls` conferem (alvo `Combine`) | PASS (449/449) |
| C14 | Atribuições diretas: `MPManager.Disconnect` `str xzr, [x0, #8]!` em `0x20d7b90` ✓; `GamePopup.ClearInstanceButtonPressSubscribers` `str xzr, [x0, #0x20]!` em `0x2142a48` ✓; base de MPManager é `static_fields` (`[klass+0xb8]`) do tipo 26929 = `PWC.Multiplayer.MPManager`; offset 32 de GamePopup confere com o `add_` do evento 227 | PASS |
| C15 | Evento 284: `add_` em `0x2289dd8` é `b #0x2289b18` = `PWC.Level.LevelHangArea.add_OnItemHangAction` (mdi 30922, match exato); aresta forward no evento 282 (delegate = arg `x1`) confere | PASS |
| C16 | RateUs (correção manual): `b.eq #0x1cbd8e4` em `0x1cbd898` ✓; no caminho tomado `x20` é `this` (o overwrite de `x20` por carga GOT está só no bloco não-tomado, `0x1cbd8a4–0x1cbd8b0`); delegate de `[x20, #0x10]` em `0x1cbd8e4` ✓; o typedef da closure (618, que contém o método 4660) tem exatamente 1 campo, `onFinish` ✓; site `b #0x1cbd9cc` = `PazuCore.RateUs.add_OnButtonClick` (mdi 4825) ✓ | PASS |
| C17 | Virtuais: bases e candidatos existem com nomes conferidos — 73: 2 candidatos, 333: 2, 286: 11; evento 387: existe exatamente 1 método `OverrideDragPosition` no índice inteiro e o tipo base `LevelItemDragPositionHandlerBase` (typedef 5754) tem **0 subclasses** (varredura de `parent_index` em todos os typedefs) | PASS |
| C18 | Correções manuais: exatamente 2 literais por item nos scripts (`MANUAL_EDGE_REASONS["0x1cbd8f4"]`, `FORWARD_FIELD[284]` em `build_events_b.py`); demais hexadecimais são constantes estruturais (`VTABLE_OFF 0x138`, `static_fields 0xb8`, cctor `0xe0`, máscaras de token, stub GOT `~0x3f93700`, ground-truth 24/24 de `validate_tracker.py`) | PASS |
| C19 | Hex na prosa de `notes.md` (`0x1cbd8f4`, `0x1cbd898`, `0x10`, `0xb8`, `0xe0`, `0x3`, `0x40`, `0x20`): todos têm fonte mecânica verificada nesta revisão | PASS |
| C20 | `T024/invocation_order_unknown` agora consta em `result.json.unknown_ids` e nos 458 eventos (observação cosmética da Onda A, corrigida); `invocation_order: unknown_runtime_only` nos 458 | PASS |
| C21 | Consistência status × handlers × unresolved em todos os eventos (o único "partial sem unresolved" é o 286, cuja parcialidade vem do virtual com 11 candidatos, não de aresta não resolvida) | PASS |
| C22 | Arestas `likely`: 4 de 5 com handler e mecanismo confirmados (ver D1/O1) | **FAIL — ver D1** |

## Defeitos

### D1 — Handler `likely` do evento 267 atribuído ao delegate errado (material, estreito)

- **Onde:** `subscriber_handlers.jsonl`, aresta evento 267 (`PWC.Level.LevelDropArea.OnItemEndDropAction`), subscriber, site `0x1e5cbf4`, caller `Game.Level.LevelHanoiTowerItemHandler.EnsureOnReadyPostLoad` (mdi 12799); espelhado em `events_resolved.jsonl`, evento 267, `effects.handlers[]` com `status: likely`, `sites: ["0x1e5cbf4"]`.
- **Alegado:** handler mdi 12812, `<>c__DisplayClass12_0.<EnsureOnReadyPostLoad>b__1`, `handler.site 0x1e5cb88`, `ctor_site 0x1e5cb98`, `via: last_ctor_only`.
- **Re-derivado dos bytes:** no corpo do loop de `EnsureOnReadyPostLoad` há **dois** delegates construídos:
  - D1: `ldr x2, [x27]` em `0x1e5cb48` (slot GOT `0x41bc6d0` → token tag 3, mdi **12811**, `b__0`), `.ctor` em `0x1e5cb58`; guardado em `str x22, [x0]` em `0x1e5cb74`, com `x0 = [x19, #0x50] + 0x20` (array A, byte offset `0x20`).
  - D2: `ldr x2, [x28]` em `0x1e5cb88` (slot GOT `0x41bc6d8` → token tag 3, mdi 12812, `b__1`), `.ctor` em `0x1e5cb98`; guardado em `str x22, [x0]` em `0x1e5cbb4`, com `x0 = [x19, #0x58] + 0x20` (array B).
  - No site `0x1e5cbf4`: `ldr x9, [x19, #0x50]` (array A) + `ldr x1, [x9, x29]` (`x29 = 0x20`) → o delegate passado é **D1 = `b__0` (mdi 12811)**, não D2. A heurística `last_ctor_only` pega o último `.ctor` antes do site, mas o site consome o **primeiro** delegate. (O `x29` só é incrementado depois do site seguinte, em `0x1e5cc3c`; nas ramificações `cbz`/`b.hs` o fluxo desvia para `0x1e5cc44`/`0x1e5cc78`, nunca para o site sem os dois stores — a correspondência vale por iteração.)
  - Prova de contraste: o site seguinte do mesmo método (evento 268, `0x1e5cc30`) carrega de `[x19, #0x58]` (array B) — esse sim passa D2 = `b__1`, e o alegado para o 268 está **correto**.
- **Impacto:** 1 entrada de handler errada em 2.587 arestas; o evento 267 continua `partial` (tem handlers `resolved` + 1 `likely` + 1 remover não resolvido); nenhuma contagem muda. O erro está numa atribuição `likely` (por definição não provada), mas o método atribuído está factualmente errado — o byte-level determina `b__0`.
- **Fix-up prescrito:** na aresta (267, subscriber, `0x1e5cbf4`) trocar o handler para mdi **12811**, método `<>c__DisplayClass12_0.<EnsureOnReadyPostLoad>b__0`, `handler.site 0x1e5cb48`, `ctor_site 0x1e5cb58`, mantendo `status: likely` (o round-trip por array continua sem prova de identidade — o status não é promovido a `resolved`); espelhar a troca na entrada `likely` de `effects.handlers` do evento 267. Recomendado: registrar a `via` como algo que distinga o round-trip por array (ex.: `array_roundtrip`) em vez de `last_ctor_only`, e corrigir o parágrafo dos `likely` em `notes.md` (ver O1). Após o fix-up, recontar: 5 `likely` mantidos, 1.231 entradas de handlers mantidas.

## Observações (não-defeitos)

### O1 — Descrição do mecanismo dos 5 `likely` em `notes.md` supergeneralizada
O parágrafo afirma que nos 5 o delegate "é guardado num `Dictionary` e recuperado por `get_Item`". Verificado aresta por aresta: isso vale só para as 2 de `LevelCatTunnel.Awake` (ev265/ev268) — `set_Item` em `0x28b1c1c` + `get_Item` em `0x28b1b90`, mesmo dicionário (`[x19, #0x28]`) e mesma chave (`[x21, #0x10]`), handlers `b__0`/`b__1` confirmados. Nas outras 3 o mecanismo é outro: ev267/ev268 (`EnsureOnReadyPostLoad`) usam **store/load por array** (arrays `[x19, #0x50]` / `[x19, #0x58]`, offset `0x20` por iteração); ev388 (`OnAnimationBeginHandler`) usa **store/load por slot** (`str x22, [x19]` em `0x1dd4960` → `ldr x1, [x19]` em `0x1dd49c8`). As atribuições de handler dessas 3 (com a correção D1) continuam corretas como `likely`; só o texto do mecanismo precisa ser corrigido por aresta.

### O2 — "Handlers únicos: 1.231" é soma por evento, não contagem global
O número 1.231 reproduz exatamente a soma das entradas `handlers` deduplicadas **por evento** (`sum(len(effects.handlers))`). Métodos globalmente distintos: **1.224** (incluindo bases e candidatos virtuais) ou **1.205** mdis simples. Sugerir esclarecer a frase em `notes.md` ("1.231 entradas de handler deduplicadas por evento; 1.224 métodos distintos no total").

### O3 — Rótulo `load_from:x9+0x3` é o shift, não um offset de byte
Nos removers de 267/268 o delegate vem de `ldr x1, [x9, x20, lsl #3]` (elemento de array). O `0x3` do motivo é o `lsl #3` (escala), não `+3` bytes. Classe (`unresolved_load`) correta; sugerir o rótulo `load_from:x9[idx,lsl#3]` para evitar leitura errada.

## Notas de método da revisão

- Duas divergências aparentes iniciais eram limitações do meu próprio verificador, não do trabalho, e foram resolvidas antes do veredito: (a) `calls` de `add_bodies` inclui os `b` (branch de loop / tail call) com alvo `None` — com a regra `bl+b`, 449/449 conferem; (b) a fórmula de slot de vtable usa entradas `VirtualInvokeData` de 16 B (`slot = (off − 0x138 − 8) / 16`), não stride 8 — com a fórmula correta, 139/139 conferem em duas fontes independentes.
- O `0x28b1b90` usado como `get_Item` foi identificado independentemente via `method_specs_identity.jsonl` (spec 14083, `Dictionary`2.get_Item`, `direct_method_pointer 0x28b1b90`); `0x28b1c1c` é o `set_Item` correspondente.
- Os stubs de `.ctor` de delegate (`0x28802a0`, `0x2889574`) não têm método de vaddr exato no índice (caem dentro do range de outro método por `owner_of`); isso não afeta nenhuma verificação — a identificação do handler usa o token GOT do `ldr x2, [slot]`, não o alvo do `.ctor`.
- `game_executed: false`; evidência `STATIC` em todo o trabalho; resíduos herdados (`T024/t022_inventory_incomplete`, `T024/t023_unreconciled`) fora do escopo, mantidos.

## Arquivos desta revisão (evidência)

- `verify_review.py` + `verify_out.txt` (amostra, S1/S2/S3/S4/S5)
- `verify2.py` + `verify2_out.txt` (S2b, vtable preliminar, unresolved, diretas, RateUs)
- `verify3.py` + `verify3_out.txt` (vtable 139/139, x9, MPManager, ev227, likely, closure)
- `review.md` (este) + `review.json`
