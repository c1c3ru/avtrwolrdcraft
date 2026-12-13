# T023 — Reconciliação: revisão de ferramentas e insumos (types/layouts/ABI)

- **Repo:** `c1c3ru/avtrwolrdcraft`, branch `main`
- **Base:** HEAD `5b5832641c022fd22630fbb1402fea758834ce83` (2026-12-12T17:40:33Z, "Merge pull request #202 from c1c3ru/fix/issue-105-npc-accessories"), verificado via API de commits; `tasks.json` rev 2210 (base da reconciliação, cf. T024).
- **Data da leitura:** 2026-12-13 (America/Fortaleza)
- **Método:** API de contents do GitHub (1 diretório por vez, com pausa) + `raw.githubusercontent.com` (um arquivo por vez, com pausa; conteúdo integral dos arquivos ≤ ~27 KB, cabeçalho + pontos de entrada nos maiores). Nada clonado, nada executado, nada lido em `~/workspace/avtrwolrdcraft`. 3 sondas pontuais via MCP `search_code` (ver §D — índice inconclusivo). Zero HTTP 429.
- **Arquivos brutos desta sonda:** neste mesmo diretório (`dir_*.json`, `raw_*.py`, `raw_*.json`, `raw_*.md`, `raw_*.cs`).
- **Especificação do T023** (para ancorar o que o ferramental precisa servir): `docs/AVATAR_WORLD_MASTER_PLAN.md`, linha 289 (SHA-256 `de0a67c31a9ccd41954990d8d438d69e49244ec7654374be706a2748a634f9ff`, confere com o medido pela T024): "fields offsets, value/reference types, arrays, interfaces, delegates, strings e ABI arm64/IL2CPP; conferir offsets por acessos de código e dados, incluindo GC/write barriers e chamadas runtime". Saída: "dicionário de tipos e contratos de layout versionados". Papel lógica; deps T021–T022; maturidade `partial`.

---

## A — `tools/` na main: inventário completo

**283 entradas: 279 arquivos + 4 diretórios** (`csharp_harness`, `data`, `replay-core`, `skel_dump`), **1.825.563 bytes** no total. 275 arquivos `.py`, 77 `test_*.py`, 1 `.json` (`conformance_manifest.json`). Listagem integral com nome/tamanho/blob-SHA em `dir_tools.json`.

Busca por nome na listagem completa (relevante ao T023):

| Padrão | Achados |
|---|---|
| `offset` | 1: `il2cpp_field_offsets.py` |
| `field` | 2: `il2cpp_field_offsets.py`, `recon_type_fields.py` |
| `vtable` | 2: `il2cpp_vtable.py`, `recon_t031_vtable.py` |
| `il2cpp` | 7: `il2cpp_callers.py`, `il2cpp_field_offsets.py`, `il2cpp_lsda.py`, `il2cpp_method_usage.py`, `il2cpp_vtable.py`, `recon_il2cpp.py`, `recon_il2cpp_pair.py` |
| `generic` | 4: `recon_t025_generics.py`, `recon_t026_generic_machines.py` + 2 testes |
| `array` | 1: `recon_static_array.py` |
| `string` | 4: `recon_string_literals.py`, `recon_string_xrefs.py`, `recon_undecoded_strings.py` + 1 teste |
| `type` | 4: `mb_typetree_builder*.py` (v1/v2/v3), `recon_type_fields.py` |
| `layout`, `abi`, `barrier`, `delegate`, `interface`, `metadata`, `elf`, `cpp2il`, `e0`, `neutral`, `t023` | **0** |

Ou seja: **nenhum arquivo com `T023` no nome; nenhum com `layout`, `abi`, `barrier`, `delegate`, `interface` ou `cpp2il` no nome** em `tools/`.

---

## B — Ferramentas relevantes ao T023 (baixadas e lidas; nada executado)

Convenção: `blob SHA` = SHA git da API de contents; `sha256` = SHA-256 do conteúdo baixado via raw (verificado por `sha256sum`). "Estado" = funcional / quebrado / neutralizado **a julgar pelo código lido** — nenhuma ferramenta foi rodada nesta sonda, então "funcional" significa "sem defeito visível no código lido", não "testada aqui".

### B.1 Núcleo de leitura de metadata/ELF

| Ferramenta | Linhas / tamanho | blob SHA | sha256 (conteúdo) | O que faz | Entradas (caminhos exatos) | Estado |
|---|---|---|---|---|---|---|
| `recon_il2cpp.py` | 468 / 27.276 B | `f85054fc…` | `5b07fad8…` | Biblioteca central do bootstrap metadata-v31/AArch64: `Elf` (LOADs, relocations, `pointer`, `offset`, `executable`), `Metadata` (tabelas v31, `image_methods`), `codegen_module`, `bounded_disassembly`, `getter_operands`, `run`, `self_test`. Só stdlib. É a base importada por quase todas as `recon_*`. | Par `.so` + `global-metadata.dat` (via APK em `run`, ou pasta em `recon_il2cpp_pair.py`) | Funcional (código lido; cabeçalho + pontos de entrada) |
| `recon_il2cpp_pair.py` | 45 / 2.033 B | `f3ca6131…` | `b2395fd1…` | Gera `assembly_csharp_methods.jsonl` (+ disassembly limitado) para um par qualquer `.so` + metadata. | Diretório com `libil2cpp.so` + `global-metadata.dat` (ex.: `out/recon/il2cpp_1.230`) | Funcional |
| `recon_navigation.py` | 412 / 25.910 B | `29626a12…` | `c0d160ee…` | Biblioteca compartilhada de evidência navegacional: `verify_pair` (SHAs fixados `NATIVE_SHA b63661fa…`, `META_SHA 1ea14cf5…`), `word`/`expect` (opcode exato), `branch`, `adrp_ldr`, `metadata_usage`, `literal`, `enum_value`, `verify_getter`, `load_index`, `code_window`. | Par fixado por SHA (`out/recon/il2cpp/libil2cpp.so` + `global-metadata.dat`) | Funcional; par fixado por SHA é intencional (contrato version-specific) |

### B.2 Field offsets e campos — o coração do T023

| Ferramenta | Linhas / tamanho | blob SHA | sha256 (conteúdo) | O que faz | Entradas (caminhos exatos) | Estado |
|---|---|---|---|---|---|---|
| `il2cpp_field_offsets.py` | 85 / 3.332 B | `30e2aa11…` | `cef049a1…` | **O extrator de field offsets do repo.** Junta `global-metadata.dat` (v31) com `MetadataRegistration.fieldOffsets` do `.so`: acha a tabela pelo padrão `qword N \| ptr(fieldOffsets) \| qword N` (N = nº de typeDefinitions) em `.data.rel.ro`, com ponteiros de `R_AARCH64_RELATIVE` (`.rela.dyn`), e imprime offset por campo (estáticos com offset dentro de `static_fields`). **Validado em 2026-11-23: `DeepLinkManager._mapLinkToLevel == 0x28` (igual ao Cpp2IL).** | `python3 -I tools/il2cpp_field_offsets.py <libil2cpp.so> <global-metadata.dat> Nome [Nome...]` | Funcional; **defeito de dependência: requer `pyelftools`, que NÃO está em `tools/requirements-recon.txt`** (só `capstone>=5.0`) — ver G11 |
| `recon_type_fields.py` | 38 / 1.855 B | `0b31193e…` | `b1e195b4…` | Lista campos de um tipo no metadata (nome + índice de tipo por campo), com `typedef` e `byvalTypeIndex`. Lê as tabelas `fields`/`typeDefinitions` direto do metadata. Não emite offsets nem classifica value/reference. | `--data <dir com global-metadata.dat>` (padrão `out/recon/il2cpp`, **não existe no repo**); sufixo de tipo | Funcional; escopo estreito (só nomes/índices de tipo) |
| `recon_t031_dispatch.py` | 361 / 21.395 B | `9ec6d7e5…` | `8eb3ff85…` | Resolve dispatches indiretos (`blr`/tail `br`) re-derivando cada acesso a campo e slot de vtable **a partir do metadata** (tabela de registro `field_offsets`; `Il2CppMethodDefinition.slot`) e cruzando com opcodes exatos por call site. Não confia em cache. É a única ferramenta que **confere offsets por acessos de código** — mas só para os call sites do T031 (drag/drop), não como extrator geral. | Par embarcado `out/recon/il2cpp/libil2cpp.so` (SHA fixado) + `global-metadata.dat`; módulos `recon_il2cpp`, `recon_navigation`, `recon_t025_generics` | Funcional (já coberta pela T024, B.1; tamanho/linhas idênticos — inalterada) |
| `recon_pd_schema.py` | 95 / 4.889 B | `63384742…` | `87e61f68…` | Catálogo dos tipos de payload de dados persistentes (classes `*PD` + campos). **Extrai offsets de campo de arquivos `.cs` do Cpp2IL** via regex `//Field offset: (0x...)` — ver §E. Só cobre os namespaces `PWC/PersistentData`, `Game/PersistentData`, `PWC/ScavengerHunt/PersistentData`, `PWC/Level/PWC/PersistentData`, `PWC/Level/ContextualAnimation/PersistentData` + 5 arquivos extras; `implementers()` acha implementadores de `IHasPersistentData` em todo o dump. | Dump Cpp2IL em `out/cpp2il/DiffableCs/Assembly-CSharp` (padrão; **existe no repo**, ver §E) ou `RECON_DUMP_ROOT` | Funcional; escopo deliberadamente estreito (só PD) |

### B.3 Vtables

| Ferramenta | Linhas / tamanho | blob SHA | sha256 (conteúdo) | O que faz | Entradas | Estado |
|---|---|---|---|---|---|---|
| `il2cpp_vtable.py` | 57 / 2.290 B | `d4342837…` | `124904e7…` | Standalone (só `struct`/`sys`): slot vtable → método, fórmula `(offset − 0x138) / 16`, formatos v31 documentados. Validado 2026-11-23 (slots 0–3 = `Equals`/`Finalize`/`GetHashCode`/`ToString`). | `il2cpp_vtable.py <global-metadata.dat> <Namespace.Tipo> [slot ...]` | Funcional |
| `recon_t031_vtable.py` | 75 / 3.502 B | `5b8575ef…` | `ddb1f962…` | Slot vtable → método por tipo, todas as imagens (não só Assembly-CSharp). | `--data <dir com global-metadata.dat>` (**padrão é caminho absoluto local** `/home/deppi/avatarworld-re/out/recon/il2cpp` — fragilidade já registrada como D12 na T024); `--images`, `--slot`/`--offset` | Funcional, com a fragilidade de caminho conhecida |

### B.4 Generics / MethodRef (fronteira T024, reutilizável pelo T023 para tipos genéricos)

| Ferramenta | Linhas / tamanho | blob SHA | sha256 (conteúdo) | O que faz | Entradas | Estado |
|---|---|---|---|---|---|---|
| `recon_t025_generics.py` | 269 / 20.006 B | `476f8611…` | `ff9be2f3…` | Guard dos bindings `MethodRef`/`MethodSpec` (`HashSet<string>`, `Dictionary.Clear`); `verify()` das tabelas de registro, reutilizada por `recon_t031_dispatch.py` e `recon_t026_generic_machines.py`. | Par embarcado + tabelas `SPECS`/`REG_ANCHORS` fixas | Funcional; **SHA-256 idêntico ao registrado pela T024 (`ff9be2f3…`) — inalterada desde então** |
| `il2cpp_method_usage.py` | 103 / 4.295 B | `727b8896…` | `478c70df…` | Decodifica slots GOT de metadata-usage (MethodRef, tag 6) → método genérico + argumentos de tipo (`methodSpecs` → `genericInsts` → `Il2CppType`, kinds `CLASS 0x12`/`VALUETYPE 0x11`). Acha `MetadataRegistration` pelo mesmo padrão de `fieldOffsetsCount` de `il2cpp_field_offsets.py` (campos anteriores por offset fixo do struct: `genericInsts = +3*8`, `types = +7*8`, `methodSpecs = +9*8`). Validado 2026-11-23 (`PDSceneObject.TryGetComponent`, `LevelItem.GetComponentsInChildren`). | `il2cpp_method_usage.py <libil2cpp.so> <global-metadata.dat> <GOT_hex>...` | Funcional; requer `pyelftools`; depende da ordem dos campos do struct `MetadataRegistration` (frágil a mudança de layout, mas fixado para este build) |
| `recon_t026_generic_machines.py` | 105 / 7.478 B | `456ca0f9…` | — (não baixado aqui) | Enumera alternativas genéricas registradas para 4 `MoveNext` nulos; não força conclusão. | `verify()` + `flow_census` + `TARGETS` fixos | Já coberta pela T024 (B.7); tamanho idêntico — inalterada |

### B.5 Arrays, strings e exceções

| Ferramenta | Linhas / tamanho | blob SHA | sha256 (conteúdo) | O que faz | Entradas | Estado |
|---|---|---|---|---|---|---|
| `recon_static_array.py` | 86 / 4.267 B | `87d2c02c…` | `daec9ac6…` | Lê o conteúdo de um array estático inicializado por `RuntimeHelpers.InitializeArray` num `.cctor`: acha no `.cctor` o slot GOT de tag 4 (FieldInfo) via disassembly capstone, resolve `fieldRefs` → campo global em `<PrivateImplementationDetails>` → `fieldDefaultValues` → blob, imprime int32s. | `--data <dir com global-metadata.dat + libil2cpp.so + assembly_csharp_methods.jsonl>` (padrão `out/recon/il2cpp`, fora do repo); tipo + `--count` | Funcional; é a **única** ferramenta de arrays do repo — e só lê conteúdo de array estático inicializado, não layout de array (sem `SZARRAY`/bounds/length) |
| `recon_string_literals.py` | 48 / 2.319 B | `05e253c7…` | `b0a41f2c…` | Resolve operandos `adrp+ldr` GOT em janelas `.asm` para literais de metadata-usage (kind 5 = string). | Arquivos `.asm` + `--output` (JSON); dados **fixos** em `ROOT/out/recon/il2cpp` (fora do repo) | Funcional; caminho de dados fixo |
| `recon_string_xrefs.py` | 265 / 11.823 B | `a3d038db…` | `accae7d9f…` | Xrefs estáticos de usages de metadata (string literals, `typeof`) direto das palavras de instrução (`ADRP+LDR`); subcomandos `strings` (por regex) e `dict` (pares key/`typeof` de mapa estático). Limites documentados no docstring (página ADRP esquecida só quando LDR sobrescreve o registrador; corpos terminam no próximo início de método, cap `--cap`). | `--data` (padrão `out/recon/il2cpp`); `*_methods.jsonl` | Funcional; limites declarados |
| `recon_method_literals.py` | 53 / 2.850 B | `e8c8e57e…` | `98b6b37d…` | Literais de string por método de tipos dados, decodificados de AArch64 cru (`adrp+ldr`, sem disassembler); janela = início do método .. próximo início (cap 0x1400). | Tipos + `--output`; dados fixos em `ROOT/out/recon/il2cpp` | Funcional |
| `recon_undecoded_strings.py` | 165 / 7.919 B | `b9642eb2…` | `393c42c4…` | Recupera strings de MonoBehaviours cuja classe falhou no dump `out/mb` (126 classes): varre bytes crus por strings com prefixo de comprimento int32. Nível de evidência declarado ("C holds this string", não qual campo nem como o jogo usa). | Datapack UnityFS (só leitura); precisa UnityPy | Funcional; **lado asset/Unity, não layout IL2CPP** — tangencial ao T023 |
| `il2cpp_lsda.py` | 136 / 4.590 B | `d2ab6b03…` | `85f4742a…` | Mostra FDE + tabela de call-sites (LSDA) de um método (`.eh_frame`/`.gcc_except_table`, ARM64). **Não interpreta as ações (typeinfo/filtros).** | `il2cpp_lsda.py <libil2cpp.so> <addr_hex>...` | Funcional, com o limite declarado; requer `pyelftools` |

### B.6 Chamadores e tipos Unity (apoio)

| Ferramenta | Linhas / tamanho | blob SHA | sha256 (conteúdo) | O que faz | Entradas | Estado |
|---|---|---|---|---|---|---|
| `il2cpp_callers.py` | 57 / 2.176 B | `e7d827de…` | `90e2db2d…` | Chamadores diretos (`BL`/`B` imediato) de endereços, nomeados pelo índice de métodos; varre a seção `il2cpp` palavra a palavra. **Não vê chamadas indiretas (`blr`/vtable/delegate).** Atribuição por "maior início ≤ endereço" (aproximação). | `<libil2cpp.so> <dir out/recon/il2cpp> <addr_hex>...` + `assembly_csharp_methods.jsonl` / `UnityEngine.CoreModule_methods.jsonl` | Funcional; requer `pyelftools` |
| `mb_typetree_builder_v3.py` | 351 / 16.847 B | `f700bbab…` | `43604e2b…` | Constrói type trees Unity de MonoBehaviours a partir do Cpp2IL (v3 resolve tipos aninhados no contexto da classe; v1/v2 congeladas como evidência hasheada de tarefas done). Lê a lista de campos serializados do `.cs`, classifica cada tipo (`PRIM`, `VEC`, `NOT_SER`) e emite `{m_Level, m_Type, m_Name, m_MetaFlag}`; o UnityPy só aceita se consumir exatamente todos os bytes. Limites: tipos Unity não mapeados abortam a classe; enums assumidos int32; `UnityEvent` via molde fixo; layout de dicionário RotaryHeart documentado (`_keyValues`/`_keys`/`_values`). | `<dir_bytes_crus> <dir_saida> [Classe...]`; lê `out/cpp2il/DiffableCs/Assembly-CSharp` | Funcional; **classificação de tipos para serialização Unity — não é layout/ABI IL2CPP** |
| `build_t015_classification_rules.py` | 80 / 3.240 B | `7671ac18…` | `fd98f4db…` | Reconstrói `tools/data/t015_type_category_rules.json` a partir de todo `objects.jsonl` já classificado em `out/recon/tasks/T015/SCENE/*/`: categoria de voto majoritário por `qualified_type` de MonoBehaviour + `total_seen`/`purity`. Prioridade de categoria documentada (`gameplay_logic > gameplay_ui > ui_infrastructure > auxiliary_data`). | `out/recon/tasks/T015/SCENE/*/` (local, fora do repo) | Funcional (gerador de regras, não de tipos/layouts) |

### B.7 Não relevantes ao T023 (listadas para fechar o inventário do escopo)

- `tools/csharp_harness/` (3 arquivos: `Harness.csproj`, `NUnitShim.cs`, `README.md`) — harness C# sem Unity para lógica pura do cliente (`DragIntentDetectorTests` etc., 29 testes esperados); SDK em `tools/dotnet` **não versionado**. Não é ferramental de tipos/ABI.
- `tools/skel_dump/Program.cs` (2.346 B, blob `b0ac475f…`, sha256 `24678a2d…`) — dump de nomes de esqueletos Spine (`.skel` → JSON: animações, skins, slots, bones, eventos). Não é ferramental de tipos/ABI.
- `tools/replay-core/` (2 arquivos: `Program.cs` 653 B, `ReplayCore.csproj` 620 B) — esqueleto mínimo, sem relevância.
- `recon_callback_probe.py` (137 linhas, 7.842 B), `recon_scene_subscribers.py` (220 linhas, 15.250 B) — já cobertas pela T024 (B.5/B.6); tamanhos idênticos aos medidos lá — inalteradas.
- `recon_stage_dispatch.py` (9.963 B, blob `45c9c32d…`) — **listada, não lida nesta sonda**; é a ferramenta por trás de `stage_dispatch.json` (idioma de invoke de delegate, T024 §2.4). Relevante a delegates, mas fora do lote de leitura desta sonda — cabe ao executor do T023 lê-la antes de usá-la para delegates.

**Testes:** entre as ferramentas relevantes, só `test_recon_t025_generics.py` (13 testes, 0 falhas, cf. T024 C.1) e `test_recon_t031_dispatch.py` existem. **Não existe nenhum `test_il2cpp_*.py`** (0 arquivos) — nenhuma das 5 ferramentas standalone `il2cpp_*.py` tem teste no repo.

---

## C — `tools/data/` e regras de tipos

`tools/data/` tem **4 entradas** (listagem em `dir_tools_data.json`):

| Nome | Tipo | Tamanho | blob SHA |
|---|---|---|---|
| `t015_type_category_rules.json` | file | 192.192 B | `20dee2c0…` |
| `scene_items.json` | file | 1.675.494 B | `7861a3e0…` |
| `level_scene_map.json` | file | 7.788 B | `9eef82fa…` |
| `interior_dropareas/` | dir | — | 58 arquivos `.json` de drop areas por cena (ex.: `bakery_build_t1s3_dropareas.json`, 53.988 B) |

### C.1 `t015_type_category_rules.json` — existe, mas NÃO é regra de tipos/layouts

- SHA-256 do conteúdo baixado: `914105b8…`; **1.587 entradas** (dict `qualified_type → {category, total_seen, purity}`).
- Distribuição: `gameplay_logic` 1.378, `gameplay_ui` 139, `ui_infrastructure` 41, `auxiliary_data` 29.
- O que ele afirma sobre os dois tipos citados na tarefa:
  - `UnityEngine.EventSystems.EventSystem` → `ui_infrastructure`, `purity` 0,815, `total_seen` 243.
  - `PWC.PersistentData.PersistentDataManager` → `gameplay_logic`, `purity` 0,866, `total_seen` 232.
  - (`EventTrigger` → `ui_infrastructure`, purity 0,553; `StandaloneInputModule` → `ui_infrastructure`, purity 0,815.)
- Natureza: tabela de **voto majoritário de classificação de cena do T015** (qual categoria um script MonoBehaviour costuma receber quando aparece num GameObject), reconstruída por `build_t015_classification_rules.py` (§B.6). **Não afirma nada sobre layout, offsets, tamanho, alinhamento, value/reference ou ABI** — é uma regra de classificação de cena, não de tipos. O "mapeamento errado" citado na tarefa é um problema de classificação de cena do T015, não um insumo de tipos do T023.
- **Não existe análogo para tipos/layouts/ABI**: nenhum arquivo em `tools/data/` (nem em `tools/`) traz regras de categoria de tipo IL2CPP, tamanhos, alinhamentos, offsets canônicos ou contratos de layout. `scene_items.json` e `level_scene_map.json` são dados de cena/mapa, não de tipos.

---

## D — Neutralizações e `build_e0.py`: o que foi verificado

- **Nenhuma neutralização encontrada nas ferramentas lidas.** Grep por `neutraliz`/`NEUTRALIZ` em todos os 17 arquivos baixados (§B): **0 ocorrências**. Nenhum aviso de "não usar", `DO NOT`, `deprecated` ou literal neutralizado aparece nos arquivos lidos. As ferramentas do §B não carregam marcadores do fix-up do lote 4 do T026.
- **`build_e0.py` NÃO está no repo (na main `5b583264`).** Evidência: (1) a listagem completa de `tools/` (283 entradas) não contém nenhum `build_e0.py` nem nada com `e0` no nome; (2) `LOOP_STATE.md` (671.841 B, SHA-256 `06d92871…`, baixado fresco) tem **0 menções** a `build_e0` e 0 a `neutraliz`; (3) sonda MCP `search_code` por `build_e0` retornou `total_count: 0`.
- **Caveat sobre as sondas MCP:** `search_code` retornou `total_count: 0` com `incomplete_results: true` também para `Cpp2IL` e `neutraliz` — e `Cpp2IL` aparece dezenas de vezes em `LOOP_STATE.md` (baixado e lido aqui), então o índice de busca do MCP está desatualizado/limitado. As sondas MCP são, portanto, **inconclusivas** e não são usadas como prova de ausência; as ausências afirmadas neste relatório apoiam-se na listagem completa de `tools/` e nos arquivos baixados, não no `search_code`.
- **Conclusão:** o fix-up do lote 4 do T026 que neutralizou literais em geradores como `build_e0.py` **não é verificável no repo na main atual** — o gerador não está versionado aqui (provavelmente gerador local, só no PC, ou removido). Nada nas ferramentas versionadas do §B depende dele ou carrega seus literais. Se o coordenador precisar auditar essa neutralização, o artefato precisa ser localizado fora do repo (PC/Drive) ou no histórico de PRs do T026.

---

## E — Insumos no repo usáveis pelo T023 (existência verificada)

| Insumo | Caminho no repo | Existência | Tamanho / SHA |
|---|---|---|---|
| `libil2cpp.so` | `il2cpp_in/libil2cpp.so` | **200** (único arquivo do diretório) | 74.680.624 B; blob SHA `34e1a319…`; SHA-256 do conteúdo `b63661fa…` (cf. T024 §6 — confere com o `NATIVE_SHA` fixado em `recon_navigation.py`) |
| `global-metadata.dat` | — | **ausente do repo** (só no PC/Drive, cf. T024 §6) | SHA `1ea14cf5…` (citado em `il2cpp_bootstrap.json` e fixado como `META_SHA` em `recon_navigation.py`) |
| Dump Cpp2IL | `out/cpp2il/DiffableCs/` | **200** — diretório versionado com 96 imagens, incl. `Assembly-CSharp` (verificado: `PWC/PersistentData/` tem 94 arquivos) | Ex.: `PWC/PersistentData/PersistentDataManager.cs`, 208 linhas, 7.389 B, SHA-256 `7c73aa89…` |
| `//Field offset:` nos `.cs` | `out/cpp2il/DiffableCs/Assembly-CSharp/**/*.cs` | **200, confirmado por leitura**: `PersistentDataManager.cs` traz `//Field offset: 0x...` em todos os campos (ex.: `<Instance>k__BackingField` 0x38; `_newAndSyncedSceneGuidsPerScene` 0x20; `StringList.list` 0x10). Constantes aparecem com `0x0` (não são offsets reais — armadilha conhecida: `recon_pd_schema.py` já exclui `static`/`const` do catálogo) | — |
| `out/recon/il2cpp/` (diretório de dados padrão da maioria das `recon_*`) | — | **ausente do repo** (48 entradas listadas em `out/recon/`, nenhuma `il2cpp`) | — |
| `metadata_methods.jsonl` / `assembly_csharp_methods.jsonl` | — | **ausentes do repo** (só no PC/Drive; geráveis por `recon_il2cpp_pair.py` se houver o par) | — |

**Consequência prática:** de um clone fresco, **nenhuma** ferramenta do §B roda ponta a ponta: todas exigem `global-metadata.dat` (fora do repo) e a maioria exige `out/recon/il2cpp/` (fora do repo) ou os `*_methods.jsonl`. Só `il2cpp_field_offsets.py`, `il2cpp_vtable.py`, `il2cpp_lsda.py`, `il2cpp_method_usage.py` e `il2cpp_callers.py` aceitam os dois arquivos como argumentos diretos — e mesmo essas precisam do metadata. O dump Cpp2IL versionado é o único insumo de tipos que funciona sem o par.

---

## F — O que FALTA de ferramental para executar o T023 (itens nomeados)

Nenhum destes existe em `tools/` (listagem completa) nem foi achado nos arquivos lidos:

1. **G1 — Cpp2IL não versionado.** Nenhum binário, script ou wrapper de Cpp2IL no repo (0 arquivos com `cpp2il` no nome; `requirements-*.txt` não o citam). Só a **saída** (`out/cpp2il/DiffableCs`) está versionada. Regenerar o dump exige Cpp2IL externo (o LOOP_STATE registra 2022.1.0-pre-release.21, única versão que suporta metadata v31; 2022.0.7 falhou) + o par `.so`+metadata — ou seja, o T023 não pode regenerar seu insumo de referência dentro do repo.
2. **G2 — Nenhum extrator de FieldDef/field offsets a partir de desassembly.** `il2cpp_field_offsets.py` lê a tabela de registro (não o código); `recon_t031_dispatch.py` só cruza acessos com a tabela em call sites do T031. Não existe ferramenta que, dado um método, enumere os acessos a campo (`ldr/str` com offset) e os reconcilie com os offsets registrados — que é exatamente o "conferir offsets por acessos de código e dados" do aceite do T023.
3. **G3 — Nenhum validador de layout/ABI.** Nada computa ou valida tamanho de tipo, alinhamento, packing, ordem de campos, layout de value type vs reference type, nem gera o "dicionário de tipos e contratos de layout versionados" (saída declarada do T023). As tabelas `interfaces`, `interfaceOffsets`, `vtableMethods` do metadata não são lidas por nenhuma ferramenta do §B (só aparecem como nomes de tabela em `recon_type_fields.py`, sem uso).
4. **G4 — Nenhum extrator/classificador de interfaces.** Nenhuma ferramenta inventaria interfaces por tipo, `interfaceOffsets`, ou implementações — o dispatch de interface do T024 depende disso e o T023 precisaria fornecê-lo. (`recon_pd_schema.py:implementers()` só cobre `IHasPersistentData` via `.cs`.)
5. **G5 — Nenhum detector/validador de GC/write barriers.** Nada procura chamadas de write barrier (`il2cpp_gc_wbarrier*` ou equivalentes) nem valida stores em campos de referência — item explícito do escopo do T023 ("incluindo GC/write barriers").
6. **G6 — Nenhum decodificador de layout de delegate.** Nada decodifica o layout de `MulticastDelegate` (alvo/método/lista de invocação) nem valida offsets de campos de delegate. O idioma de invoke está documentado em `docs/RECON_STAGE_DELEGATE_INVOKE.md` + `stage_dispatch.json` (T024 §2.4) e existe `recon_stage_dispatch.py` (não lida aqui), mas não há ferramenta de layout de delegate.
7. **G7 — Nenhum validador de layout de string.** As ferramentas de string (§B.5) resolvem literais e xrefs; nenhuma valida o layout do objeto `System.String` (offset de `length`/chars) nem distingue string managed de buffer nativo — distinção que o aceite do T023 exige ("não confundir objeto managed com estrutura nativa").
8. **G8 — Nenhum validador de layout de array.** `recon_static_array.py` só lê o **conteúdo** de arrays estáticos inicializados; nada valida layout de `SZARRAY` (offset de length/bounds, stride de elemento) nem acessos indexados.
9. **G9 — Nenhum classificador value/reference em escala.** Nada classifica os 16.859+ tipos do metadata como value vs reference (flags de `TypeDefinition`, `byvalTypeIndex`), nem enumera tipos por categoria. `recon_type_fields.py` imprime `byvalTypeIndex` por tipo consultado, sem classificar; `mb_typetree_builder_v3.py` classifica só tipos de serialização Unity.
10. **G10 — Nenhum inventário de chamadas runtime.** Nada inventaria chamadas a helpers do runtime IL2CPP (`il2cpp_object_new`, `il2cpp_string_new`, `il2cpp_array_new`, `il2cpp_runtime_class_init`, etc.) por método — item explícito do escopo ("chamadas runtime").
11. **G11 — `pyelftools` não declarado como dependência.** `il2cpp_field_offsets.py`, `il2cpp_method_usage.py`, `il2cpp_callers.py` e `il2cpp_lsda.py` fazem `from elftools...`, mas `tools/requirements-recon.txt` (14 bytes, SHA-256 `956e4eb4…`) contém só `capstone>=5.0`. Clone fresco + `pip install -r requirements-recon.txt` deixa 4 das 5 ferramentas standalone quebradas por `ImportError`. (`requirements-avatar.txt`, 63 bytes, SHA-256 `0186b670…`, só tem `UnityPy==1.25.4`.)
12. **G12 — Caminhos de dados padrão apontam para fora do repo.** A maioria das `recon_*` usa como padrão `out/recon/il2cpp` (inexistente no repo, §E) ou caminho absoluto local (`recon_t031_vtable.py`: `/home/deppi/avatarworld-re/out/recon/il2cpp`); `recon_string_literals.py` e `recon_method_literals.py` têm o diretório fixo no código. Nada disso impede o uso com `--data` explícito, mas nenhum filho do T023 pode assumir os padrões.
13. **G13 — Nada com `T023` no nome e nenhum dicionário de tipos versionado.** Zero arquivos, ferramentas, saídas ou regras com `T023` no nome em `tools/`, `tools/data/`, `out/recon/` ou `reports/recon/` sondados; não existe esboço do "dicionário de tipos e contratos de layout" (saída do pai).
14. **G14 — Sem testes para as ferramentas standalone de IL2CPP.** 0 arquivos `test_il2cpp_*.py`; as 5 ferramentas `il2cpp_*.py` não têm cobertura de teste no repo (só `test_recon_t025_generics.py` e `test_recon_t031_dispatch.py` existem no escopo relevante).

---

## G — Resposta direta à pergunta 5: já existe automação que extraia offsets de campo de desassembly ou de `.cs`?

**De `.cs`: sim, mas estreita.** `recon_pd_schema.py` extrai `//Field offset: 0x...` por regex — só para os namespaces de PersistentData + 5 arquivos extras. O dump inteiro (`out/cpp2il/DiffableCs/Assembly-CSharp`, versionado) carrega esses comentários em todos os campos, então um extrator geral por regex é trabalho pequeno — mas **não existe** como ferramenta. `mb_typetree_builder_v3.py` também lê listas de campos do `.cs`, mas emite TypeTrees Unity, não offsets.

**De desassembly: não.** Nenhuma ferramenta emite offsets de campo a partir de código. O mais próximo: `recon_static_array.py` resolve um token `FieldInfo` a partir de `adrp+ldr` no `.cctor` (para achar o blob do array, não o offset do campo) e `recon_t031_dispatch.py` re-deriva acessos a campo do metadata e os confere contra opcodes (por call site, escopo T031). O trabalho de T025/T026 de conferir offsets por código foi manual por contrato, como diz a tarefa — e continua sem automação geral.

**Autoritativo (nem `.cs`, nem desassembly):** `il2cpp_field_offsets.py`, que lê `MetadataRegistration.fieldOffsets` direto do `.so` + metadata e foi validado contra o Cpp2IL (`DeepLinkManager._mapLinkToLevel == 0x28`). É a ferramenta que o T023 deve usar como fonte de offsets — e contra a qual os acessos de código (G2) precisam ser conferidos.

---

## H — Resumo para o coordenador

**Existe e está usável (com o par `.so`+metadata em mãos):** o extrator de field offsets (`il2cpp_field_offsets.py`, validado contra Cpp2IL); o leitor de metadata/ELF (`recon_il2cpp.py` + `recon_il2cpp_pair.py`); os resolvedores de vtable (`il2cpp_vtable.py` standalone, `recon_t031_vtable.py`); o decodificador de MethodRef genérico (`il2cpp_method_usage.py`); o guard de generics (`recon_t025_generics.py:verify()`, inalterado desde a T024); o resolvedor de dispatch indireto com re-derivação (`recon_t031_dispatch.py`); as ferramentas de strings (`recon_string_xrefs.py`, `recon_method_literals.py`, `recon_string_literals.py`); o leitor de array estático (`recon_static_array.py`); o catálogo PD a partir do `.cs` (`recon_pd_schema.py`); e o dump Cpp2IL versionado (`out/cpp2il/DiffableCs`), único insumo de tipos que funciona sem o par.

**Quebrado / neutralizado / frágil:** nada neutralizado nas ferramentas lidas (0 ocorrências de `neutraliz`; `build_e0.py` não está no repo — o fix-up do lote 4 do T026 não é auditável aqui). Frágil: `pyelftools` exigido por 4 ferramentas mas ausente do `requirements-recon.txt` (G11); caminhos padrão apontando para `out/recon/il2cpp` (fora do repo) ou absoluto local (G12); `recon_t031_dispatch.py`/`il2cpp_method_usage.py` dependem da ordem fixa dos campos do struct `MetadataRegistration`; `il2cpp_lsda.py` não interpreta ações de exceção; 0 testes para as `il2cpp_*.py` (G14).

**Falta (para executar o T023):** G1 Cpp2IL não versionado; G2 extrator de offsets por desassembly; G3 validador de layout/ABI e o dicionário de tipos versionado; G4 interfaces/`interfaceOffsets`; G5 GC/write barriers; G6 layout de delegate; G7 layout de `System.String`; G8 layout de array; G9 classificador value/reference em escala; G10 inventário de chamadas runtime; G13 qualquer artefato com `T023` no nome. E, como bloqueador de insumos (não de ferramenta): `global-metadata.dat` e `out/recon/il2cpp/` não estão no repo — sem eles, nenhuma ferramenta do §B roda a partir de um clone fresco.

**Nada enviado ao GitHub. Somente leitura. Zero 429.**
