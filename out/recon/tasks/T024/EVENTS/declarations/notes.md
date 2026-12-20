# T024/EVENTS/declarations — notas (Onda B)

Resíduo da Onda A resolvido por item: `effects` unknown nos 458 eventos.
Veredito proposto: **`accept-partial`** — effects determinados para 345 eventos;
6 parciais, 2 com handlers virtuais, 1 sem implementação no metadata e 104
unknown com o motivo exato por item (não veredictos forçados).

## Resultados (458 eventos)

| effects.status | eventos |
|---|---|
| resolved | 345 |
| partial | 6 |
| resolved_virtual | 2 |
| virtual_no_override | 1 |
| unknown | 104 |

- Arestas BL (fase A, 2.587): resolved 2.557, resolved_virtual 6,
  virtual_no_override 2, likely 5, unresolved 17.
- Handlers únicos (deduplicados por método; o mesmo método como subscriber
  e remover conta uma vez, com as vias fundidas): 1.231.
- Campo backing identificado em 449/458 (202 estáticos + 246 de instância
  + 1 por forward; os 9 restantes são os eventos de interface, sem vaddr).
- Atribuições diretas ao campo backing (fase C): 2, ambas **clear**
  (o campo é zerado — todos os assinantes removidos).
- Ordem de invocação: `unknown_runtime_only` nos 458 (a evidência estática
  não a determina; ver filho scene-subscribers, D1).

## Método (fases A–D)

**Fase A — handler por aresta BL.** Generalização do rastreador de delegate
do scene-subscribers Onda A (`scripts/t024b_events.py`, `MethodTrace`):
rastreio de proveniência por registrador (GOT → usage → method_ref;
vtable; `.ctor` de delegate; `Delegate.Combine`; identidade de objeto por
`obj_id`, com o `.ctor` inicializando o objeto in place). Validado contra as
24 arestas ground-truth do scene-subscribers Onda A: **24/24 resolved**
(`scripts/validate_tracker.py`). Saída: `subscriber_handlers.jsonl`
(2.587 arestas; cada método chamador rastreado uma vez).

**Fase B — corpo do `add_` e campo backing.** Os 449 `add_` seguem o padrão
IL2CPP de CompareExchange (`Delegate.Combine` + `Interlocked.CompareExchange`
em loop); 448 identificados mecanicamente, 1 por forward (ver abaixo).
Tipo delegate do evento = parâmetro 0 do `add_` (154 tipos distintos;
`System.Action` 102, `Action`1<I4>` 33, `Action`1<BOOLEAN>` 28, …).
Saída: `add_bodies.jsonl`.

**Fase C — atribuições diretas.** Varredura dos métodos do tipo declarante
(+ aninhados) por stores no offset do campo backing (6.146 métodos
rastreados, cada um uma vez). Só 2 stores, ambos clear. Saída:
`direct_assignments.jsonl`.

**Fase D — montagem.** `events_resolved.jsonl` (458 linhas; metadados do
censo copiados verbatim da Onda A, 0 divergências), `result.json` (este
resumo) e estas notas. `T024/invocation_order_unknown` incluído em
`unknown_ids` de todos os eventos (correção cosmética da revisão da Onda A).

## Correções ao rastreador (Onda B)

- **Restore de epílogo:** carga de stack para reg callee-saved escrito após
  o spill pertence ao bloco de retorno, não ao caminho corrente — ignorada.
  (Sem isso, 8 arestas Register/Unregister viravam `never_written`.)
- **Campos estáticos:** `Il2CppClass.static_fields` em 0xb8 reconhecido;
  cargas `[static_fields+N]` dão o campo estático com offset.
- **GOT TypeInfo é `&klass` (dupla indireção):** provado pela âncora de D2
  (o check de cctor lê `[x0, #0xe0]` com `x0 = [slot]`; logo `[slot]` é o
  klass). Antes, o decode tag 1 caía em `usage_token_unresolved` porque
  `decode_usage_token` devolve `kind: "token"` com tag, nunca `kind: "type"`.
- **Pre-index com writeback** (`ldr xR, [xB, #N]!`): a base passa a valer
  base+N (endereço do campo) — padrão do CompareExchange de instância.
- **`str xzr`:** `xzr` lido como zero (antes, `never_written`); sem isso os
  2 clears não seriam reconhecidos.
- **`add Rd, Rs, #N`:** endereço de campo (static_fields+N / this+N).
- **Carga de klass por qualquer objeto** (`ldr xR, [xBase]` com base de prov
  objeto): lookup de vtable no tipo declarante (heurística documentada).
- **`this_copies` e `slot_regs`:** limpos ao sobrescrever o reg (evita
  proveniência obsoleta); `x29` como reg de slot respeitado (o check de
  stack vem depois do check de slot).

## Resíduos quantificados (por motivo exato)

| motivo | arestas/eventos |
|---|---|
| `no_subscriber_no_direct` (sem BL e sem atribuição direta) | 99 eventos |
| `forwarded_delegate` (delegate é argumento do chamador) | 10 arestas / 6 eventos |
| `runtime_lookup` (delegate de `Dictionary.get_Item`) | 2 arestas / 2 eventos |
| `unresolved_load` (`load_from:x9+0x3`, elemento de array) | 2 arestas / 2 eventos |
| `cached_delegate_field` (delegate de campo `this+0x40`) | 2 arestas / 1 evento |
| `closure_capture` (delegate de campo de closure) | 1 aresta / 1 evento |

- **104 unknown:** 99 sem assinante estático nem atribuição direta + 5 com
  só arestas não resolvidas (RateUs.OnButtonClick; OnTargetEnter/Exit de
  LevelDragActionHandler e LevelDragActionPointHandler — Register/Unregister
  encaminham o delegate recebido como argumento).
- **6 partial:** 265, 267, 268 (removers por `Dictionary.get_Item` /
  elemento de array); 282 (subscriber/remover via interface, delegate
  encaminhado); 286 (resolved + virtual com 11 candidatos); 388 (likely +
  removers de campo em cache).
- **5 `likely` (não promovidos):** o mecanismo varia por aresta — 2 usam `Dictionary`/`get_Item` (`LevelCatTunnel.Awake` → `<>c__DisplayClass9_0.<Awake>b__0` e `b__1`, `set_Item` em 0x28b1c1c + `get_Item` em 0x28b1b90, mesmo dicionário e mesma chave); 2 usam round-trip por array (`EnsureOnReadyPostLoad`, ev267/ev268: o delegate é guardado no array `[x19, #0x50]`/`[x19, #0x58]` e lido de volta antes do `add_` — ev267 com handler corrigido para `b__0`/mdi 12811); 1 usa slot store/load (`OnAnimationBeginHandler`, ev388: `str x22, [x19]` em 0x1dd4960 → `ldr x1, [x19]` em 0x1dd49c8). Em todos, o handler armazenado é o único delegate construído no método (ou o primeiro, no caso do array), mas a igualdade de instância/chave não é provada estaticamente.
- **Virtuais:** 2 eventos `resolved_virtual` (73: `CanPlaceOnAvatarHands`,
  2 candidatos; 333: `FilterTarget`, 2 candidatos) e 1 `virtual_no_override`
  (387: `OverrideDragPosition`, base `LevelItemDragPositionHandlerBase`,
  sem nenhuma implementação no metadata — o tipo base tem 0 subclasses).
  Evento 286 é `partial`: resolved + virtual (`CanConsumeItem`, 11 candidatos).
- **2 clears (efeito determinado):** `MPManager.Disconnect` zera o campo
  estático de `OnPreSaveCurrentSceneAndSendStartSceneEventAction`
  (`str xzr, [x0, #8]!`); `GamePopup.ClearInstanceButtonPressSubscribers`
  zera o campo de `OnInstanceButtonPressAction` (`str xzr, [x0, #0x20]!`).

## Casos especiais documentados

- **Evento 284** (`IItemsHolderArea.OnItemsHolderItemEndDropAction`): o
  `add_` é um tail call para `LevelHangArea.add_OnItemHangAction`; o campo
  backing é o do alvo (offset 96, instância). O evento fica `unknown`
  (nenhum BL direto ao seu `add_` — assinaturas via interface usam dispatch
  em runtime, invisível ao grafo BL).
- **RateUs.OnButtonClick (site 0x1cbd8f4):** correção manual documentada.
  O rastreador registra um uso tag-5 por confluência de caminhos na varredura
  linear (o bloco não-tomado sobrescreve x20 com uma carga GOT); no caminho
  tomado (`b.eq` de 0x1cbd898) x20 é `this` e o delegate vem do campo de
  captura `<>c__DisplayClass41_0.onFinish` (this+0x10, único campo da
  closure). O handler não é determinável a partir deste método — análise de
  closures (T024/CLOSURES).
- **Eventos de interface (9, vaddr nulo):** sem corpo nativo; subscribers
  por BL não levantáveis. Os implementadores carregam as arestas (ex.: as
  arestas do add_ de interface de LevelHangArea estão no evento
  `OnItemHangAction`, 282).
- **Efeito por tipo de evento:** 202 eventos estáticos (campo em
  static_fields, offsets 0/8/16/… — 110 eventos usam offset 0) e 246 de
  instância (campo em `this+N`).

## Limites (não são defeitos, são fronteiras da evidência)

- A varredura é linear (sem merge de caminhos): um bloco condicionalmente
  pulado pode poluir registradores no ponto de junção (caso RateUs, acima).
  Os 17 não-resolvidos foram todos verificados por leitura do disassembly.
- Atribuições diretas fora do tipo declarante (ex.: via instância do tipo
  externo guardada num método de tipo aninhado) não são varridas; o campo
  backing é privado, então o tipo declarante (+ aninhados, via `this`) é o
  escopo correto para stores diretos, salvo acesso por reflexão.
- Stores via slot GOT `resolved_pointer` (sem token decodificável) não são
  reconhecidos como stores de campo estático na fase C (a fase B os cobre
  por fallback estrutural no corpo do `add_`, mas a fase C usa só o
  rastreio de proveniência).
- `game_executed=false`: nenhum efeito foi observado em runtime; a ordem de
  invocação dos handlers de cada evento é `unknown_runtime_only`.
- Aceite do pai T024 depende de T022/T023 de fato
  (`T024/t022_inventory_incomplete`, `T024/t023_unreconciled`).

## Artefatos

- `events_resolved.jsonl` (458 linhas), `result.json`, `notes.md` (este).
- `subscriber_handlers.jsonl` (fase A), `add_bodies.jsonl` (fase B),
  `direct_assignments.jsonl` (fase C).
- `scripts/t024b_events.py` (biblioteca + rastreador),
  `scripts/validate_tracker.py` (24/24),
  `scripts/resolve_subscriber_handlers.py` (fase A),
  `scripts/analyze_add_bodies.py` (fase B),
  `scripts/find_direct_assignments.py` (fase C),
  `scripts/build_events_b.py` (fase D).
