# T024 — Revisão de evidência herdada (evidence review)

- **Data:** 2026-12-13
- **Rota:** `raw.githubusercontent.com/c1c3ru/avtrwolrdcraft/main/...`, um arquivo por vez, com pausa entre downloads. Nenhum HTTP 429.
- **Método:** amostragem + recontagem com Python sobre o JSON baixado (não foi lido o conteúdo inteiro de arquivos grandes; não foi lido/executado nada de `~/workspace/avtrwolrdcraft`; nenhum clone).
- **Cópias brutas:** salvas neste mesmo diretório (`evidence-review/`), com os nomes originais, para re-verificação.
- **Escopo do T024 (manifesto):** generics, virtual dispatch, reflexão e callbacks — vtables, interfaces, generic sharing/RGCTX, invokers, delegates, reflexão, registro de eventos e callbacks; saída: grafo de chamadas com resolução/proveniência e unknown por call site.

---

## 1. `reports/recon/discovery_children.json`

- **Tamanho conferido:** 1.434.173 bytes (exato). SHA-256: `717f9a7e8517b8a4c592785704f04d1aee5976be6acaecf274b5cd2f902ad49a`
- **Esquema (chaves de topo):** `schema_version`, `kind`, `generator_version`, `target`, `scope`, `sources`, `counts`, `required_existing_dependencies`, `limits`, `tasks`.
- **Conteúdo medido:**
  - `kind = "child_planning_specs"`, `schema_version = 1`. `target`: "Avatar World v1.227 / baseline-bound local artifacts".
  - `tasks`: **387**, todas `state = "pending"`, por `parent_id`: **T015 = 254, T020 = 126, T021 = 1, T022 = 1, T025 = 5. T024 = 0.**
  - Por `role`: artefatos 380, lógica 5, validação 2.
  - `counts`: tasks 387; failing_classes 126; failed_objects_preserved 2813; scenes 254; narrow_prerequisites 2; selected_methods 5.
  - Ocorrências de texto (recontadas no bruto): `"closure"` = **0**; `"event"` = 30, das quais apenas 8 nomes de classe/cena contêm "Event" (7 classes T020 — ex. `LevelCAEventHandler…`, `LevelSpineObjectEventHelper` — e 1 cena T015 `Level_EventVenue_L224`); `"458"` = **0**.
  - `sources` (8 entradas, com SHA-256 e bytes): `assets/base.apk` (28.991.662), `out/navigation-map/scenes.json` (2.758.211), `out/recon/il2cpp/assembly_csharp_methods.jsonl` (25.894.414), `out/recon/il2cpp/global-metadata.dat` (16.072.324), `out/recon/il2cpp/libil2cpp.so` (74.680.624), `reports/recon/baseline.json` (993.910), `reports/recon/dump_coverage.json` (775.448), `reports/recon/il2cpp_bootstrap.json` (56.727 — confere com o arquivo 7).
  - `limits` (5): filhos são specs de planejamento pendentes, nunca conclusão automática; bindings serializados mantêm status inferred/unknown; unknowns de corpo/semântica preservados.
- **ESTABELECE:** a estrutura-semente de planejamento dos 387 filhos originais (T015/T020/T021/T022/T025) e o inventário de insumos locais com hashes.
- **NÃO ESTABELECE:** **não é o censo dos 458 eventos + 1.147 closures citados no plano do T026 — REFUTADO para este arquivo.** Não contém nenhuma contagem de eventos, closures, delegates ou callbacks como censo. Não contém nenhum filho do T024. Os números 458/1.147 não aparecem em nenhum dos 7 arquivos revisados (ver §8); se existem, estão em outro arquivo não coberto por esta revisão, ou precisam ser re-derivados.

## 2. `reports/recon/t025_generic_bindings_investigation.json`

- **Tamanho conferido:** 20.802 bytes. SHA-256: `7739983c26b976874ffc03ac199700a6eebd1292ea68b19ce3aada3bffca4fe1`
- **Esquema (chaves de topo):** `tables`, `bindings`, `clear_bindings`, `field_bindings`, `registration`, `unknowns`, `schema_version`, `scope`, `native_sha256`, `metadata_sha256`, `producer_sha256`, `helper_sha256`, `commands`, `duration_seconds`, `game_executed`, `queue_modified`, `active_REA_target_used`.
- **Conteúdo medido:**
  - `tables` (10 tabelas de registro genérico, com vaddr/count/stride/bytes/SHA): `generic_classes` **13.115**; `generic_insts` **9.494**; `generic_method_functions` **75.923**; `types` **46.980**; `method_specs` **97.827**; `field_offsets` **16.859**; `type_definition_sizes` **16.859**; `generic_method_pointers` **75.683**; `invokers` **16.451**; `codegen_modules` **96**.
  - `bindings`: **3**, todas `STATIC_exact_MethodRef_binding_and_canonical_pointer_join` — `HashSet<object>` `.ctor` (call site 0x2073120), `Add` (0x20731e4), `Contains` (0x2073230), tokens 0x06000ccb/0x06000cdf/0x06000cd5.
  - `clear_bindings`: **2** — `Dictionary`2.Clear` (token 0x06002f5e), 3 call sites (0x20d7eec, 0x20d7f04, 0x20d7f24).
  - `field_bindings`: **2** — `PWC.Multiplayer.MPManager.<IsMultiplayerGame>k__BackingField` offset 0; `PWC.GameSceneManager._availableSceneNames` offset 72.
  - `registration`: `code_registration 0x3f9a2d0`, `metadata_registration 0x40d10c0`, `argument_loader 0x198c8d0..0x198c8e8`, 23 anchors, 2 tail targets.
  - `unknowns`: **5**; `scope`: "IsSceneAvailable HashSet MethodRefs, MPOwnership Dictionary.Clear MethodRefs, MP flag/cache field offsets; narrow static joins." `game_executed = false`, `queue_modified = false`.
- **ESTABELECE:** o layout das tabelas de registro genérico (contagens acima, com vaddrs) e **7 joins estáticos exatos** (3 HashSet + 2 Dictionary.Clear + 2 campos) para o caso estreito IsSceneAvailable/MPOwnership.
- **NÃO ESTABELECE:** comportamento de corpo, exceções, correção de generic sharing, concorrência/invalidação do cache, nem conclusão de T024/T025 — o próprio arquivo diz, literalmente: *"no claim of a universal parser or T024/T025 completion"*. Nenhuma instanciação genérica além dessas 7 foi resolvida aqui.

## 3. `reports/recon/t026_generic_machines.json`

- **Tamanho conferido:** 15.796 bytes. SHA-256: `19c2e27b2761444b5680618edfb21940e26b225337c2e32e32a2c81be964f042`
- **Esquema (chaves de topo):** `records`, `registration`, `generic_target_windows`, `schema_version`, `scope`, `native_sha256`, `metadata_sha256`, `producer_sha256`, `helpers_sha256`, `flow_producer_sha256`, `method_index_sha256`, `semantic_completion`, `can_close_t026`, `game_executed`, `queue_modified`, `limits`.
- **Conteúdo medido:**
  - `records`: **4** máquinas MoveNext com slot direto nulo:
    - `<Enumerate>d__10::MoveNext` (defidx 2009, token 0x060007da) — **3** method specs, 3 alvos distintos (0x272023c, 0x2720408, 0x27205fc);
    - `<ForEachTask>d__18`1::MoveNext` (defidx 2936) — 1 spec, 1 alvo (0x2723784);
    - `<ForEachTaskNonLinear>d__19`1::MoveNext` (defidx 2942) — 1 spec, 1 alvo (0x2723aac);
    - `<WaitForObjects>d__6`1::MoveNext` (defidx 28842) — 1 spec, 1 alvo (0x287aa20).
  - Total: **6 method specs, 6 alvos registrados distintos, 6 janelas de inspeção** (124–812 bytes cada), todas `complete_body_proven = false`, todas `direct_method_pointer_still_unresolved = true`, todas `semantic_completion = false`.
  - `semantic_completion = false`, `can_close_t026 = false`, `game_executed = false`. `scope`: "Registered generic alternatives for four null MoveNext MethodDefs; no instance selection or semantic recovery".
- **ESTABELECE:** existem alternativas genéricas registradas para 4 slots MoveNext nulos, com specs e alvos endereçados.
- **NÃO ESTABELECE:** seleção de instância, uso em runtime, corpos completos, correção de generic sharing, nem fechamento do T026 — os limites dizem explicitamente que registros genéricos não provam uso concreto em runtime, seleção de tipo, corpos completos ou sharing correto.

## 4a. `reports/recon/scene_subscribers.json`

- **Tamanho conferido:** 41.173 bytes. SHA-256: `e1654deafc615dfeed02e1d047d0f154f06e0a58a1a1b1c0c104cb78fbb3d38e`
- **Esquema (chaves de topo):** `schema_version`, `scope`, `evidence_class`, `native_sha256`, `metadata_sha256`, `method_index_sha256`, `producer_sha256`, `helper_sha256`, `summary`, `edges`, `inspection_windows`, `direct_encoding_candidates`, `commands`, `unknowns`, `queue_modified`, `game_executed`, `active_REA_target_used`.
- **Conteúdo medido:**
  - `summary`: `validated_positive_edges = 5`, `inspected_windows = 4`, `raw_direct_candidates = 13`; `candidate_event_add_counts`: `add_OnBeforeSceneLoadStage1Action` **8**, Stage2 **3**, Stage3 **2** (8+3+2 = 13).
  - `edges` (**5**, todas `DERIVED_static_registration_edge_not_runtime_observed`):
    1. `GameSceneManager.OnBeforeSceneLoadStage1Action` — `PWC.BackgroundPlanetSoundHandler.Awake` → `OnBeforeSceneLoadStage1`;
    2. `…Stage2Action` — `PWC.PersistentData.PersistentDataManager.Awake` → `OnBeforeSceneLoadStage2`;
    3. `…Stage2Action` — `PWC.Level.LevelManager.Awake` → `OnBeforeSceneLoadStage2`;
    4. `…Stage3Action` — `PWC.Level.LevelManager.Awake` → `OnBeforeSceneLoadStage3`;
    5. `UnityEngine.SceneManagement.SceneManager.activeSceneChanged` — `PWC.GameSceneManager..cctor` → `OnActiveSceneChanged`.
  - `direct_encoding_candidates`: **13** (7× `B` + 6× `BL`), todos `STATIC_direct_encoding_candidate_nearest_owner_not_CFG_proven`.
  - `inspection_windows`: 4 (os 3 `Awake` + `GameSceneManager..cctor`).
  - `unknowns`: **6** — inclui: nenhum registro/invocação em runtime observado; registro indireto, delegates criados elsewhere, **reflexão**, código carregado dinamicamente, unsubscription e ordenação entre instâncias permanecem abertos; "No absence claim or complete subscriber graph follows from this bounded scan."
- **ESTABELECE:** 5 arestas estáticas validadas de inscrição em eventos de cena + 13 candidatos brutos de codificação direta, com janelas inspecionadas e hashes.
- **NÃO ESTABELECE:** registro ou invocação em runtime, ordem de handlers, grafo completo de subscribers, nem nada sobre reflexão — explicitamente aberto.

## 4b. `reports/recon/scene_unsubscribers.json`

- **Tamanho conferido:** 18.276 bytes. SHA-256: `ce012d99e8a4f9d83d9f9e89b169a7ad4f141a71f16beb62c1f26d19ee72e4ba`
- **Esquema (chaves de topo):** `schema_version`, `scope`, `native_sha256`, `metadata_sha256`, `method_index_sha256`, `producer_sha256`, `helpers_sha256`, `edges`, `inspection_windows`, `commands`, `duration_seconds`, `queue_modified`, `game_executed`, `active_REA_target_used`, `precondition`, `unknowns`.
- **Conteúdo medido:**
  - `scope`: "Four paired stage-event removals across three OnDestroy windows."
  - `edges` (**4**, todas `STATIC_paired_remove_call_not_runtime_observed`): Stage1 `BackgroundPlanetSoundHandler.OnDestroy` → `OnBeforeSceneLoadStage1`; Stage2 `PersistentDataManager.OnDestroy` → `OnBeforeSceneLoadStage2`; Stage2 `LevelManager.OnDestroy` → `OnBeforeSceneLoadStage2`; Stage3 `LevelManager.OnDestroy` → `OnBeforeSceneLoadStage3`.
  - `inspection_windows`: **3** (`OnDestroy` dos 3 tipos acima).
  - `unknowns`: **5** — inclui: execução/reachability de `OnDestroy` não observada; igualdade de delegates e internos dos acessores não modelados ("a remove call does not prove successful removal"); sem conclusão de remoção para o `activeSceneChanged` estático; "nine prior registration candidates remain open"; sem CFG completo nem claim de completude.
  - `precondition`: "Normal execution reaches each guarded delegate construction and remove call."
- **ESTABELECE:** 4 chamadas estáticas pareadas de remoção, espelhando 4 das 5 arestas de inscrição.
- **NÃO ESTABELECE:** remoção efetiva (a chamada `remove_*` não prova remoção bem-sucedida), lifetime, registros duplicados, ordenação, efeitos dos handlers — e **não há remoção investigada para o `activeSceneChanged`** (a 5ª aresta de inscrição fica sem par).

## 5. `reports/recon/stage_dispatch.json`

- **Tamanho conferido:** 7.376 bytes. SHA-256: `4910504a298a784ec025b74973c5615c8c55c8396758f00423352c91a44e8206`
- **Esquema (chaves de topo):** `schema_version`, `scope`, `evidence_class`, `native_sha256`, `metadata_sha256`, `method_index_sha256`, `producer_sha256`, `helper_sha256`, `stages`, `idiom_corroboration`, `candidate`, `unknowns`, `status`.
- **Conteúdo medido:**
  - `stages`: **3**, todos dentro de `GameSceneManager.LoadScene`, com o mesmo padrão por estágio:
    - Stage 1: campo estático do evento em `static-fields+0x0`, guarda nula `CBZ x8` (0x2072b60), `BLR x9` em 0x2072b70;
    - Stage 2: `static-fields+0x8`, `CBZ` 0x2072b90, `BLR` 0x2072ba0;
    - Stage 3: `static-fields+0x10`, `CBZ` 0x2072bc0, `BLR` 0x2072bd0.
    - Em cada estágio: palavras do objeto delegate `+0x18 → x9` (alvo do BLR), `+0x40 → x0`, `+0x28 → x1` — chamada indireta por ponteiro de função por instância, não branch para endereço fixo. O ponteiro de statics (`+0xb8`) é relido a cada estágio.
  - `idiom_corroboration`: **467 ocorrências** do idioma load/load/load/blr em segmentos executáveis (scan de palavras alinhadas a 4 bytes; **10 sample sites** listados), classificação `STATIC_recurring_idiom_candidate_not_a_claim_about_every_hit`.
  - `unknowns`: **4** — os rótulos `delegate+0x18/+0x40/+0x28 = invoke_impl/m_target/method` são candidatos do ABI público do IL2CPP, não confirmados contra os headers deste build; quais handlers rodam e em que ordem (Stage2 tem 2 arestas) é propriedade de runtime do objeto delegate; reflexão/delegates reconstruídos dinamicamente não descartados; nenhuma observação em runtime.
- **ESTABELECE:** a forma do mecanismo de dispatch indireto dos 3 estágios de `LoadScene` (guarda nula + BLR por ponteiro de instância) e que o idioma é recorrente no `.so` (467 ocorrências brutas).
- **NÃO ESTABELECE:** quais handlers concretos rodam, em que ordem, nem a identidade exata dos campos do delegate; o count 467 é scan bruto, não contagem verificada por desassembly.

## 6. `docs/AVATAR_WORLD_TASKS.json`

- **Tamanho conferido:** 101.227 bytes. SHA-256: `ab08eee1673a35f904e7aef12ef4dec83ed0ea075d07bfcceee760d03f3ea437`
- **Esquema (chaves de topo):** `schema_version`, `kind`, `source_doc`, `source_doc_sha256`, `target`, `milestones`, `initial_state_policy`, `expansion_required`, `tasks`.
- **Conteúdo medido:**
  - `kind = "planning_seed_not_live_execution_state"`; `source_doc = "docs/AVATAR_WORLD_MASTER_PLAN.md"`; `milestones`: V (complete classified scan), L (recovered local required logic), C (validated offline reconstruction).
  - `tasks`: **60** (T001–T060), **todas `state = "pending"`**. Por `role`: lógica 18, validação 12, artefatos 10, implementação 8, coordenador 6, comportamento 6.
  - Registro **T024** (recontado, campos completos):
    - `title`: "Generics, virtual dispatch, reflexão e callbacks"; `role`: lógica; `dependencies`: **[T022, T023]**; `baseline_maturity`: "planned"; `planning_seed`: true.
    - `input_and_steps`: "vtables, interfaces, generic sharing/RGCTX, invokers, delegates, reflexão, registro de eventos e callbacks; reconstruir conjuntos possíveis de alvos e identidade de instanciações."
    - `outputs`: "grafo de chamadas com resolução/proveniência e unknown por call site."
    - `acceptance`: "nenhuma ligação é presumida só por nome; mesmo endereço pode representar vários contratos genéricos; alvos desconhecidos impedem certificação dos efeitos dependentes."
    - `allowed_paths`: `out/recon/tasks/T024/**`; `input_refs`: **[]**; `evidence_refs`: **[]**; `unknown_ids`: **[]**.
    - `next_action`: "Reconcile inherited evidence and generate bounded child tasks with exact inputs, paths, locks and acceptance before claim." — exatamente esta reconciliação.
  - T024 é dependência de: **T025, T026, T027, T039** (4 tarefas). T022 ("Inventário canônico de métodos e código", maturity partial) e T023 ("Tipos, layouts e ABI", maturity partial) são as dependências do T024.
  - "T024" ocorre 7 vezes no arquivo (o registro + 4 dependências + menções em T025/T026 — ver acima).
- **ESTABELECE:** este arquivo **é o manifesto de importação da fila** (planning seed, não estado de execução) e define autoritativamente o escopo, os critérios de aceitação e a posição do T024 como gargalo de T025/T026/T027/T039.
- **NÃO ESTABELECE:** nenhuma evidência — `input_refs`, `evidence_refs` e `unknown_ids` do T024 estão vazios; é semente de planejamento, não prova de trabalho feito.

## 7. `reports/recon/il2cpp_bootstrap.json`

- **Tamanho conferido:** 56.727 bytes. SHA-256: `6668aaef31e7d1474fa4504ec40f9649806d147f9d0b1c239f03d141ffa1dd9c` — **confere com o SHA citado em `discovery_children.json` §1** (fonte `reports/recon/il2cpp_bootstrap.json`).
- **Esquema (chaves de topo):** `schema_version`, `scope`, `inputs`, `metadata`, `elf`, `codegen_module_candidate`, `checks_passed`, `counts`, `pilot_targets`, `tool_paths`, `cross_image_index`, `pilot_disassembly_path`, `getter_operands_path`, `llvm_objdump`, `methods_index`, `limitations`.
- **Conteúdo medido:**
  - `scope`: "offline structural IL2CPP bootstrap; no semantic recovery claim".
  - `inputs`: `global-metadata.dat` v31 (16.072.324 bytes, SHA `1ea14cf5…`, de `assets/base.apk`) + `libil2cpp.so` (74.680.624 bytes, SHA `b63661fa…`, de `assets/split_config.arm64_v8a.apk`); ambos `reused_verified: true`.
  - `metadata.tables`: strings 2.305.256 bytes; **methods 120.743** (stride 36); **types 16.859** (stride 88); **images 96**. Imagem selecionada: `Assembly-CSharp.dll` (índice 0, 6.305 tipos).
  - `elf`: ELF64 little-endian, EM_AARCH64, ET_DYN, entry 0x1914d6c, **8 LOAD segments**, 29 seções, **477.256 relative relocations**.
  - `codegen_module_candidate`: module_vaddr 66899728, method_count **36.421**, method_pointers_vaddr 69730912.
  - `counts`: `assembly_csharp_methods` **36.421**; `nonzero_executable_method_pointers` **35.831**; `null_method_pointers` **590**; `unique_nonzero_method_starts` **35.831**; `pilot_target_methods` **55**.
  - `pilot_targets`: **55**, todos `mapping_status = DERIVED_structurally_validated_metadata_module_relocation_join` e todos `semantic_status = UNKNOWN_not_decompiled_or_executed`; 0 com `generic_container_index` ≠ −1; slot 65535 em 50 dos 55.
  - `cross_image_index`: 96 imagens, **120.743 métodos, 10.336 null pointers**, `index_path = "out/recon/il2cpp/metadata_methods.jsonl"`.
  - `checks_passed`: **6** (ranges/divisibilidade das tabelas; relações owner tipo/método; RIDs densos; contagem de métodos da imagem = contagem do módulo codegen; relocação RELATIVE única do nome do módulo + tabela legível; ponteiros não-nulos alinhados em LOAD executável).
  - `limitations`: **8** — inclui: "Full CodeRegistration and MetadataRegistration are not yet recovered"; "Null pointers can denote abstract/generic/shared/runtime-resolved methods; they remain unknown"; "Generic instantiations, virtual/interface targets, RGCTX, exception paths and callbacks require further analysis"; "Derived linked VAs are not observed runtime addresses; ELF load base remains unknown".
  - `tool_paths`: Cpp2IL null, dotnet null, llvm-objdump null (só `readelf`/`objdump` do sistema + llvm-objdump do NDK no PC do Cícero).
- **ESTABELECE:** a fundação estrutural que o T024 precisa — joins token→ponteiro→VA→offset validados para Assembly-CSharp (36.421 métodos, 35.831 ponteiros resolvidos, 590 nulos), o inventário de insumos com hashes, e os caminhos dos índices derivados (`assembly_csharp_methods.jsonl`, `metadata_methods.jsonl`).
- **NÃO ESTABELECE:** vtables, alvos virtuais/interface, RGCTX, instanciações genéricas, callbacks ou reflexão — o próprio arquivo adia tudo isso para "further analysis", isto é, para o T024. Não há nenhuma vtable, interface dispatch ou invoker resolvido aqui; `CodeRegistration`/`MetadataRegistration` completos ainda não foram recuperados.

---

## Conclusão: o que o conjunto PROVA e o que NÃO prova sobre o escopo do T024

**PROVA.** (1) O escopo e os critérios de aceitação do T024 estão definidos no manifesto da fila (arquivo 6), e o T024 é gargalo de T025, T026, T027 e T039 — nada pode ser certificado neles enquanto os alvos do T024 forem desconhecidos. (2) A base estrutural existe e está validada: metadata v31 + ELF com joins token→ponteiro→VA→offset (36.421 métodos Assembly-CSharp, 35.831 ponteiros resolvidos, 590 nulos; 120.743 métodos em 96 imagens, 10.336 nulos no índice cruzado) e os insumos com hashes conferidos entre arquivos (arquivos 1 e 7 concordam). (3) As tabelas de registro genérico estão localizadas e contadas (13.115 classes genéricas, 9.494 instanciações, 75.923 funções de método genérico, 97.827 method specs, 75.683 ponteiros de método genérico, 16.451 invokers, 96 módulos codegen), com 7 joins estáticos exatos num caso estreito e 4 máquinas MoveNext genéricas alternativas registradas (arquivos 2 e 3). (4) O subsistema de eventos de cena é a única evidência concreta de eventos/dispatch: 5 arestas estáticas de inscrição + 4 de remoção pareadas, 13 candidatos brutos de `add_*`, e o mecanismo de dispatch indireto dos 3 estágios de `LoadScene` (guarda CBZ + BLR por ponteiro de instância, idioma com 467 ocorrências brutas) — tudo estático, nada observado em runtime (arquivos 4a, 4b e 5). (5) Toda a evidência herdada é **STATIC** (`game_executed = false` em todos os arquivos que trazem o campo); nenhum arquivo registra observação em runtime.

**NÃO PROVA.** (1) **Não existe censo de 458 eventos + 1.147 closures neste conjunto de arquivos — a afirmação do plano do T026 é refutada para estes 7 arquivos**: `discovery_children.json` é uma semente de planejamento com 387 filhos (T015/T020/T021/T022/T025, zero do T024), sem nenhuma contagem de eventos/closures/delegates; os números 458 e 1.147 não ocorrem em nenhum dos arquivos. Se o censo existe, está noutro arquivo não revisado aqui, ou precisa ser re-derivado do zero. (2) Não existe inventário de vtables, dispatch de interfaces, RGCTX, reflexão, conjuntos de alvos de chamadas virtuais ou callbacks — o `il2cpp_bootstrap.json` adia explicitamente tudo isso para análise posterior, e nenhum dos outros arquivos cobre esses itens. (3) Não existe grafo completo de subscribers/unsubscribers (9 candidatos de registro seguem abertos; o `activeSceneChanged` não tem remoção investigada), nem ordem de handlers, nem prova de remoção efetiva, nem correção de generic sharing, nem conclusão semântica de nenhuma máquina genérica. (4) O T024 tem **zero filhos na fila** e `evidence_refs`/`unknown_ids` vazios no manifesto — a reconciliação precisa gerar os filhos do zero, usando os arquivos 2–5 como evidência inicial limitada e os insumos do arquivo 7 como matéria-prima. Lacuna dominante: `metadata_methods.jsonl` (índice cruzado de 120.743 métodos) e as tabelas de registro genérico existem como insumos, mas vtables/interfaces/RGCTX/reflexão ainda não foram sequer inventariados.
