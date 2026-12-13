# Revisão de evidência — Reconciliação do T023 ("Tipos, layouts e ABI")

**Data:** 2026-12-13. **Base:** main HEAD `5b583264`, `reports/recon/tasks.json`
rev 2210, 4.567.858 bytes, SHA-256
`c1c36dfa866ce0aaa4a4bcc7ae97f07bc152894848877392c062419e9b61ebdd`
(cópia local `../tasks_main.json` re-medida por mim: mesmo SHA).
**Método:** recontagem a partir dos arquivos baixados, nada copiado de
prosa de relatório alheio; metadados verbatim; rota alternativa
`raw.githubusercontent.com` com o commit pinado, um arquivo por vez com
pausa; API de contents só para listagens pontuais. **Nenhuma escrita no
GitHub. Zero 429. Nenhum clone. Nenhum código do repo executado.**
Arquivos baixados em `raw/` neste diretório.

## 0. O registro do T023 na fila (rev 2210, lido por mim)

- **Título:** "Tipos, layouts e ABI". **Estado:** `pending`,
  `planning_seed: true`, `baseline_maturity: "partial"`, papel `lógica`,
  dependências `[T021, T022]`.
- **input_and_steps:** "fields offsets, value/reference types, arrays,
  interfaces, delegates, strings e ABI arm64/IL2CPP; conferir offsets por
  acessos de código e dados, incluindo GC/write barriers e chamadas
  runtime."
- **outputs:** "dicionário de tipos e contratos de layout versionados."
- **acceptance:** "estruturas usadas nos dossiês têm offsets justificados;
  não confundir objeto managed com estrutura nativa nem renomear acesso
  incerto como campo conhecido."
- **spec_ref:** `{path: "AVATAR_WORLD_MASTER_PLAN.md",
  heading: "#### T023 — Tipos, layouts e ABI", line: 289}`.
- **allowed_paths:** `["out/recon/tasks/T023/**"]`.
- **input_refs: [] — evidence_refs: [] — unknown_ids: [] — attempts: [] —
  owner: null — lease: null — review: null.**
- **Filhos: 0** (nenhum id `T023/*` na fila — verificado por mim).
- **next_action:** "Reconcile inherited evidence and generate bounded
  child tasks with exact inputs, paths, locks and acceptance before claim."

A seção do plano existe: `docs/AVATAR_WORLD_MASTER_PLAN.md`, linha 289,
texto idêntico ao registro (papel lógica, T021–T022, partial, mesmas
entradas/saída/aceite). Ver §7, D1/D2, para as duas divergências do
registro.

## 1. Tabela de existência + SHA (tudo verificado por mim)

| # | Caminho testado | HTTP | Bytes | SHA-256 medido | Confere com a fila? |
|---|---|---|---|---|---|
| 1 | `il2cpp_in/libil2cpp.so` | 200 | 74.680.624 | `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728` | sim — igual ao `input_ref` do T022/PILOT_INDEX (que cita o caminho errado `out/recon/il2cpp/libil2cpp.so` com este mesmo SHA). ELF 64-bit ARM aarch64, stripped, BuildID `8b930053897c0dcf891c2a914af1dea238476f0f` |
| 2 | `out/recon/il2cpp/libil2cpp.so` | **404** | — | — | não existe; é caminho local de análise, não do repo |
| 3 | `out/recon/il2cpp/global-metadata.dat` | **404** | — | — | não existe no repo; só no PC/Drive (SHA conhecido `1ea14cf5829d…`, 16.072.324 bytes, citado no bootstrap) |
| 4 | `out/recon/il2cpp/metadata_methods.jsonl` | **404** | — | — | não existe no repo (SHA conhecido `7d6a73ceae5f…`, citado nos filhos T025/T026) |
| 5 | `out/recon/il2cpp/assembly_csharp_methods.jsonl` | **404** | — | — | não existe em nenhum caminho testado (§2) |
| 6 | `reports/recon/baseline.json` | 200 | 993.910 | `4d38fac01457cca71127a285223c09dde8c169ecc649976c3097967c4d77e51b` | sim — igual ao `input_ref` do T022/PILOT_INDEX |
| 7 | `reports/recon/il2cpp_bootstrap.json` | 200 | 56.727 | `6668aaef31e7d1474fa4504ec40f9649806d147f9d0b1c239f03d141ffa1dd9c` | sim — igual ao `input_ref` do T022/PILOT_INDEX |
| 8 | `reports/recon/accepted_prerequisites/pair.json` | 200 | 703 | `187dea5188fe10eba5eaa387c72ef539d7931933db4368f9588bb5e684c9671e` | — (não citado na fila; verificado por download) |
| 9 | `reports/recon/accepted_prerequisites/pilot_index.json` | 200 | 807 | `0ac11e1c04e8252378ff68b1cfa5dbf1a7f1f8c90a57e1943578b6b17b91c1c4` | sim — igual ao `evidence_ref` do T022/PILOT_INDEX |
| 10 | `docs/AVATAR_WORLD_MASTER_PLAN.md` | 200 | 57.766 | `de0a67c31a9ccd41954990d8d438d69e49244ec7654374be706a2748a634f9ff` | diverge do `source_doc_sha256` da fila (`7c2bd4db…`) — §7 D2 |
| 11 | `reports/recon/t025_generic_bindings_investigation.json` | 200 | 20.802 | `7739983c26b976874ffc03ac199700a6eebd1292ea68b19ce3aada3bffca4fe1` | sim — igual ao citado na reconciliação do T024 |
| 12 | `out/recon/t026-inventory/events.jsonl` | 200 | 454.159 | `488d1b84b40169fc166a753e2021e5baac78350ce01a9b089f565424b2fafd04` | sim; **458 linhas recontadas por mim** |
| 13 | `out/recon/t026-inventory/closure_candidates.jsonl` | 200 | 318.006 | `5e9a5520fc7366823da774c67b3028f1d8eb8662088625b7de10f0635d95eb57` | sim; **1.147 linhas recontadas por mim** |
| 14 | `docs/RECON_FIELD_OFFSETS_2026-11-23.md` | 200 | 2.166 | `2600e2362d55e60e32932608550e855c587b8704c54d148aa18d119cc2e49807` | sim — igual ao `evidence_ref` dos filhos T025/HANDLER/00002d72 e 000032a8 |
| 15 | `docs/RECON_RUNTIME_HELPERS_2026-11-23.md` | 200 | 2.080 | `cfd4ae096aac922eb45e25906473e012dc7a14f6988bafa335d30d90daa3d978` | sim — igual ao `evidence_ref` de T025/HANDLER/000032a8 |
| 16 | `docs/RECON_LEVELITEM_VTABLE_2026-11-23.md` | 200 | 1.740 | `05774736e66166169ee2851470c671a105f9698ff2c9e57e040bb6a5629fb397` | sim — igual ao `evidence_ref` de T025/HANDLER/000032a8 |
| 17 | `docs/RECON_GENERIC_USAGES_2026-11-23.md` | 200 | 2.235 | `3312a9316e788415493557cd1e89517834a6887fb4ea38f5297f1f6199e47450` | sim — igual ao `evidence_ref` de T025/HANDLER/000032a8 |
| 18 | `docs/RECON_IL2CPP_BOOTSTRAP.md` | 200 | 9.655 | `812ad6101c20b4586c6abfeaf131252b7d67b0b8f42b28c3530e0b8c8a719e3b` | — |
| 19 | `docs/RECON_IL2CPP_USAGE_TABLE_2026-11-24.md` | 200 | 6.643 | `0cec2fe7a1e5c4786d5774e7d938831ee40a51d6674e693644a4c48b99b4b49b` | — |
| 20 | `docs/RECON_LSDA_2026-11-24.md` | 200 | 3.312 | `cdb498e6edc523b81cd91cbfd32efb6c33a7c17930586fc2c3ad981849439319` | — |
| 21 | `tools/il2cpp_field_offsets.py` | 200 | 3.332 | `cef049a1cb77ddbd6870cb196b640be2c367ebca4dd38fe48e808a88391f1891` | — |
| 22 | `tools/recon_type_fields.py` | 200 | 1.855 | `b1e195b4d04ab14b062c14b85de39b7c6aee6f22dd257fef4c9c0aa75eed2260` | — |
| 23 | `tools/il2cpp_vtable.py` | 200 | 2.290 | `124904e715935ec9ba43b01a8823d9b0fbc5c64d173fa5df0894dbb39883b9ae` | — |
| 24 | `out/recon/tasks/T025/HANDLER/00008659/method-contract.json` | 200 | 11.976 | `944df937faf6208a5ed0dedddb52a4d0c2c4993e6c731de2318e42548575e499` | sim — igual ao `evidence_ref` do filho (ready) |
| 25 | `out/recon/tasks/T025/HANDLER/00002d72/method-contract.json` | 200 | 3.893 | `2bbcc00352791e6e7049da2b22ac1a1616be69567fcce2b43b5dc7d1b4787de9` | sim — igual ao `evidence_ref` do filho (done) |
| 26 | `out/recon/tasks/T025/HANDLER/000032a8/method-contract.json` | 200 | 5.595 | `7e237310a3313c7ac3fd2c172d5729af5ed6816515cacb0323800100e1d72f62` | sim — igual ao `evidence_ref` do filho (done) |
| 27 | `out/recon/tasks/T026/STATE_MACHINE/execute-next-frame/claim.json` | 200 | 613 | `a4271f268f8f29a6c2730a37b75709f90e25e772ce74388508f533f1bb70423f` | sim — igual ao `evidence_ref` do filho (done) |
| 28 | `out/recon/tasks/T026/STATE_MACHINE/020000e8/claim.json` | 200 | 612 | `b79b094b339c0da7d94bd025f52ee0bf6300bc211075eca1ae304ba00bf07ce4` | sim — igual ao `evidence_ref` do filho (done) |
| 29 | `out/recon/tasks/T026/STATE_MACHINE/execute-next-frame/result.json` | 200 | 37.437 | `61f0bf2930040e348d4c5e184bc96f4897a12243fcc29abcf46fc299b0119da4` | **NÃO — a fila registra `f90b96c323d4…`; ver §7 D4** |
| 30 | `out/recon/tasks/T026/STATE_MACHINE/020000e8/result.json` | 200 | 22.458 | `e162e8f2033eb0ccb9c2e1f824f596077b89a8a9f444f4d897c476de38be0cdb` | sim — igual ao `evidence_ref` do filho (done) |
| 31 | `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Level/LevelMakerSwitcher.cs` | 200 | 421 | `823efc15ee77c82d83f7b5b9600f2fcb5dd9fc4f8f4847e6cb502d73a2a95f0d` | — (citado no `field_context_from_cpp2il` do contrato 00008659; SHA não registrado na fila) |

Itens 2–5 confirmados 404 independentemente (o coordenador já os tinha
visto 404; re-verifiquei cada um). O item 1 (`il2cpp_in/libil2cpp.so`)
confirma o achado do T024: o caminho real no repo é `il2cpp_in/`, não
`out/recon/il2cpp/`; `il2cpp_in/` contém **só** esse arquivo (listagem via
API: 1 entrada).

## 2. A caça ao `assembly_csharp_methods.jsonl` — NÃO EXISTE no repo

O arquivo é `input_ref` do filho done `T022/PILOT_INDEX/b63661fa60c2`
(SHA `30dbb43d44e8e984d1382c3afd6511c8ff09ecca99b1f78ec88896ad59da13d8`,
25.894.414 bytes segundo a fila) e `methods_index` declarado em
`il2cpp_bootstrap.json`. Caminhos testados (todos 404, HEAD ou GET):

1. `out/recon/il2cpp/assembly_csharp_methods.jsonl` (o citado)
2. `out/recon/assembly_csharp_methods.jsonl`
3. `reports/recon/assembly_csharp_methods.jsonl`
4. `out/recon/metadata_methods.jsonl`
5. `reports/recon/metadata_methods.jsonl`
6. `il2cpp_in/assembly_csharp_methods.jsonl`
7. `out/recon/il2cpp/assembly-csharp-methods.jsonl`
8. `out/assembly_csharp_methods.jsonl`
9. `reports/recon/il2cpp/assembly_csharp_methods.jsonl`
10. `out/recon/il2cpp/assembly_csharp_methods.json`
11. `reports/recon/assembly_csharp_methods.json`
12. `out/recon/il2cpp_1.230/assembly_csharp_methods.jsonl`
13. `out/recon/il2cpp_1.230/metadata_methods.jsonl`
14. `out/recon/il2cpp_1.230/libil2cpp.so`
15. `out/recon/il2cpp_1.230/global-metadata.dat`
16. `out/recon/il2cpp/pilot_disassembly.json` (também citado no doc de bootstrap — 404)
17. `out/recon/il2cpp/getter_operands.json` e `self_test.json` (idem — 404)

A listagem de `out/recon/` via API confirma: **não existe `il2cpp/` nem
`il2cpp_1.230/`** dentro de `out/recon/`. O próprio doc
`RECON_IL2CPP_BOOTSTRAP.md` diz que "o índice completo e os binários
extraídos são derivados volumosos locais, não devem ser adicionados ao Git
indiscriminadamente" — ou seja, esses derivados nunca foram commitados.
**Conclusão: o arquivo não está no repo em nenhum caminho testado; vive
só no PC/Drive do usuário, como `global-metadata.dat` e
`metadata_methods.jsonl`.** É o bloqueador dominante do T023: sem ele
não há como re-derivar ou auditar o índice de 36.421 métodos a partir do
repo.

### De onde vêm os números do censo (36.421 / 35.831 / 590 / 120.743)?

- O `pilot_index.json` baixado (807 bytes) **não cita nenhum arquivo de
  entrada com SHA**. Ele cita só o review:
  `review_path: "reports/recon/review_navigation_wave2.json"`,
  `review_sha256: "8354afbb94a2be4b1622fa482ca547c0aaf53550f0e3bc2c0f8e15a68565be7a"`,
  e diz que o revisor "parsed raw metadata records and ELF LOAD/RELA
  tables, checked Assembly-CSharp name/count/pointer table, then joined
  each of five names/types/MethodDef tokens…". Os números **não estão**
  nesse arquivo.
- Os números vêm de **`reports/recon/il2cpp_bootstrap.json`** (56.727
  bytes, SHA `6668aaef…`, conferido): `counts.assembly_csharp_methods =
  36421`, `counts.nonzero_executable_method_pointers = 35831`,
  `counts.null_method_pointers = 590`,
  `cross_image_index = {images: 96, methods: 120743, null_pointers: 10336}`,
  `metadata.tables.methods.count = 120743` (stride 36),
  `metadata.tables.types.count = 16859` (stride 88),
  `metadata.tables.images.count = 96`, `pilot_targets` = 55 métodos.
- O bootstrap cita como insumos, com SHAs: `libil2cpp.so`
  `b63661fa60c2…` (74.680.624 bytes, `derived_path:
  "out/recon/il2cpp/libil2cpp.so"`) e `global-metadata.dat`
  `1ea14cf5829d…` (16.072.324 bytes, `derived_path:
  "out/recon/il2cpp/global-metadata.dat"`) — ambos os `derived_path`
  apontam para o diretório que **não existe** no repo (§1, itens 2–3).
- O doc `RECON_IL2CPP_BOOTSTRAP.md` repete os mesmos números em tabela
  (120.743 / 10.336 / 36.421 / 35.831 / 590 / 55).

## 3. Inventário dos diretórios (listagens via API de contents, ref `5b583264`)

### `out/recon/` — 200. Sem `il2cpp/`. Sem nada de tipos/layouts no topo.

Arquivos no topo (41 entradas: 25 arquivos + 16 diretórios). Os mais
próximos do escopo do T023: `method-extents.jsonl` (2.376.982 bytes —
extensões de métodos, não layouts), `missing_items_cause.json`,
`load_scene_callback.json`, `playerprefs_inventory.json`. Subdiretórios:
`tasks/`, `t026-inventory/`, `t026-flow-census/`, `t026-generic-machines/`,
`t025-generics-investigation/`, `t025/`, `t026-condition/`,
`t026-gameplay/`, `t026-next-frame/`, `t026-review/`, `t026-scene-hook/`,
`t026-scheduler/`, `avatar_speech/`, `ca_dropareas/`, `deeplink/`,
`editorapp/`, `game_sound_player/`, `localization/`, `loops/`,
`navigation/`, `resume-2026-11-03/`, `scene-unsubscribers/`,
`species_spine/`.

- **`out/recon/tasks/`** — 200. Subdiretórios: T002, T004, T015, T020,
  T021, T022, T025, T026, T029, T030, T031, T032, T033, T034, T035, T042,
  T043. **Não existe `T023/`** (o `out/recon/tasks/T023/` dá 404 —
  confirmado). `out/recon/tasks/T022/` contém só o diretório
  `PILOT_INDEX/` (que contém o subdiretório `b63661fa60c2/`).
- **`out/recon/t026-inventory/`** — 200, 6 arquivos:
  `child_specs.json` (1.423.205), `closure_candidates.jsonl` (318.006,
  SHA-256 verificado §1 item 13), `events.jsonl` (454.159, SHA-256
  verificado §1 item 12), `machines.jsonl` (1.770.740),
  `historical_unmatched.jsonl` (0 bytes),
  `interface_decode_unknowns.jsonl` (0 bytes).
- **`out/recon/t025-generics-investigation/`** — 200, 5 arquivos:
  `IsSceneAvailable.asm.txt` (6.008), `MPOwnership.Clear.asm.txt`
  (2.634), `registration-storage.asm.txt` (856),
  `registration.asm.txt` (467), `verification.json` (846).

### `reports/recon/` — 200, ~120 entradas.

Arquivos relevantes a tipos/layouts/offsets/ABI (nome, tamanho, SHA
quando medido por mim; demais só tamanho + git blob SHA da listagem):

| Arquivo | Bytes | SHA-256 (medido) / git blob SHA |
|---|---|---|
| `baseline.json` | 993.910 | SHA-256 `4d38fac0…` (§1 item 6) |
| `il2cpp_bootstrap.json` | 56.727 | SHA-256 `6668aaef…` (§1 item 7) |
| `t025_generic_bindings_investigation.json` | 20.802 | SHA-256 `7739983c…` (§1 item 11) |
| `t026_generic_machines.json` | 15.796 | git `19c2e27b…` (citado no T024; não re-baixado aqui) |
| `t026_flow_census.json` | 198.920 | git `1ebd68d3a9026ea0275a34f9bc25c69c52d7421b` |
| `discovery_children.json` | 1.434.173 | git `2f01a537e1a473280206b2b02d432acb6ed5317b` |
| `dump_coverage.json` | 775.448 | git `59427afa0492691f4bc589c2a5deeaf4221a256f` |
| `existing_work.json` | 75.384 | git `48e4d5385fc9f142911cd23af1dd0ac5c099a37d` |
| `persistent_data_schema.json` | 68.705 | git `fcfd27c60f7c2c68f49da2c20e36475aa4951fba` |
| `stage_dispatch.json` | 7.376 | git — SHA-256 `4910504a…` citado no T024 |
| `scene_subscribers.json` | 41.173 | SHA-256 `e1654dea…` citado nos `input_refs` dos filhos T025 |
| `scene_unsubscribers.json` | 18.276 | SHA-256 `ce012d99…` citado no T024 |
| `tasks.json` | 4.567.858 | git `b25e4bad4226b61aac792ba6c0351958148e8bfc`; SHA-256 da cópia local `c1c36dfa…` (§0) |
| `accepted_prerequisites/pair.json` | 703 | SHA-256 `187dea51…` (§1 item 8) |
| `accepted_prerequisites/pilot_index.json` | 807 | SHA-256 `0ac11e1c…` (§1 item 9) |

Nenhum arquivo em `reports/recon/` se chama dicionário de tipos,
layout, offsets ou ABI. Os únicos com conteúdo de offsets são o
`il2cpp_bootstrap.json` (contagens) e o
`t025_generic_bindings_investigation.json` (descritores de tabelas, §5).

### `docs/` — 200, 121 entradas.

Relevantes ao T023 (todos com tamanho medido na listagem; SHA-256
medido só nos baixados): `RECON_FIELD_OFFSETS_2026-11-23.md` (2.166),
`RECON_RUNTIME_HELPERS_2026-11-23.md` (2.080),
`RECON_LEVELITEM_VTABLE_2026-11-23.md` (1.740),
`RECON_GENERIC_USAGES_2026-11-23.md` (2.235),
`RECON_IL2CPP_BOOTSTRAP.md` (9.655),
`RECON_IL2CPP_USAGE_TABLE_2026-11-24.md` (6.643),
`RECON_LSDA_2026-11-24.md` (3.312),
`RECON_STAGE_DELEGATE_INVOKE.md` (5.494),
`RECON_T025_COMPLETION_2026-11-07.md` (12.625),
`AVATAR_WORLD_MASTER_PLAN.md` (57.766).

### `tools/` — 200, 283 entradas.

Relevantes ao T023: `il2cpp_field_offsets.py` (3.332),
`recon_type_fields.py` (1.855), `il2cpp_vtable.py` (2.290),
`recon_t031_vtable.py` (3.502), `recon_t031_dispatch.py` (21.395),
`recon_t025_generics.py` (20.006), `il2cpp_lsda.py` (4.590),
`il2cpp_method_usage.py` (4.295), `il2cpp_callers.py` (2.176),
`recon_usage_table.py` (2.766), `recon_usage_impact.py` (4.260),
`recon_il2cpp.py` (27.276), `recon_static_array.py` (4.267),
`recon_string_literals.py` (2.319), `recon_string_xrefs.py` (11.823),
`recon_t026_generic_machines.py` (7.478),
`recon_type_fields.py` (1.855). Nenhuma ferramenta gera ou persiste um
dicionário de tipos — todas operam sob demanda a partir dos dois insumos
locais (`libil2cpp.so` + `global-metadata.dat`).

## 4. DiffableCs / arquivos `.cs` — contados por mim

- Localização: `out/cpp2il/DiffableCs/` (árvore git recursiva do
  subdiretório, `truncated: false`).
- **Total: 12.357 entradas; 11.413 arquivos `.cs`; 19.377.262 bytes de
  `.cs`.** `Assembly-CSharp`: **4.197** `.cs`. (Os 9 `.cs` que aparecem
  na árvore truncada da raiz são só probes de Editor em
  `client/AvatarWorldClient/Assets/Editor/` — não são o DiffableCs.)
- Os 448 donos citados pelo T024 ("DiffableCs 448/448 donos com .cs")
  referem-se aos donos dos 449 filhos do T026 — não re-verifiquei esse
  número aqui; o que contei foi o universo: 11.413 `.cs`.
- **Os `.cs` contêm declarações de campo usáveis como evidência de
  layout — sim, com ressalvas.** O Cpp2IL emite cada campo com comentário
  de offset. Amostra lida por mim
  (`out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Level/LevelMakerSwitcher.cs`,
  421 bytes, SHA-256 `823efc15…`):

  ```csharp
  [SerializeField]
  private LevelMakerSwitcherDirectionType _directionType; //Field offset: 0x48
  ```

  O mesmo padrão aparece citado dentro dos contratos: `Utils.cs` linha
  338 `private int <>1__state; //Field offset: 0x10`, linha 339
  `private object <>2__current; //Field offset: 0x18`, linha 340
  `public Action action; //Field offset: 0x20`.
- **Ressalva medida:** nem todo `.cs` tem offsets reais. No contrato
  T026/STATE_MACHINE/020000e8 o próprio arquivo registra: "Every field
  in this file shows `//Field offset: 0x0`. Those are unrecovered
  placeholder offsets, NOT real field offsets" (arquivo
  `Poly2Tri/Utility/FixedArray3`1.cs`, 6 campos sem offset). Ou seja: o
  DiffableCs é a matéria-prima dispersa dos offsets, não um dicionário
  — e uma fração desconhecida dos 11.413 arquivos traz `0x0` como
  placeholder. Contar quantos trazem `0x0` vs offset real exigiria
  varrer os 11.413 arquivos (não feito nesta revisão; fica como filho
  candidato do T023).

## 5. Amostra de field offsets ESPALHADOS nos contratos — resposta à pergunta do item 5

### T025/HANDLER/00008659 (ready) — `PWC.Level.LevelMakerSwitcher.OnBeforeSceneLoadStage3`, token `0x0600865a`, VA `0x233d360`

Fonte: `method-contract.json` (SHA conferido §1 item 24), seção
`field_context_from_cpp2il` — offsets vindos do Cpp2IL, confirmados
verbatim no `.cs`:

| Dono | Campo | Offset | Tipo / papel |
|---|---|---|---|
| `PWC.Level.LevelMakerSwitcher` | `_directionType` | **0x48** | `private LevelMakerSwitcherDirectionType` (enum None=0, Up=1, Down=2); lido como discriminante do switch |
| `PWC.WorldMakerData.WorldMakerDataManager` | `<CurrentMakerHouseID>k__BackingField` | **0x0** | `private static string`; lido (argumento houseID) |
| `PWC.WorldMakerData.WorldMakerDataManager` | `<CurrentMakerLevelID>k__BackingField` | **0x10** | `private static int`; lido, incrementado/decrementado condicionalmente |
| `PWC.GameSceneManager` | `CurrentSceneSuffix` | **0x18** | `public static string`; escrito com GC write barrier (tail-branch para o helper `0x1b88694`) |

O contrato ainda registra 4 guards lazy de init estático (bytes em
`0x44fe233`, `0x44fe274`, `0x44fc86a`, `0x44fc86d`), helper de init
`0x1b886e8`, helper secundário `0x1b8885c` (guard `int` em offset `0xe0`
do ponteiro de classe) e helper de write barrier `0x1b88694` — todos
"native-only", papéis inferidos por posição no fluxo, não resolvidos
para nomes de função runtime.

### T025/HANDLER/00002d72 (done) — `Game.Level.LevelDigHoleArea.OnBeforeSceneLoadStage1`, token `0x06002d73`, VA `0x1e29da8`

Fonte: `method-contract.json` (SHA conferido §1 item 25),
`field_context_from_cpp2il` — 4 campos, **só do Cpp2IL gerado; o
próprio contrato diz: "raw metadata field-offset corroboration remains
outstanding"**:

| Dono (implícito: `LevelDigHoleArea`) | Campo | Offset | Tipo |
|---|---|---|---|
| `LevelDigHoleArea` | `_containerAreaLevelItems` | **0x78** | `List<LevelItem>` |
| `LevelDigHoleArea` | `_containerArea` | **0x68** | `LevelContainerArea` |
| `LevelDigHoleArea` | `_spawner` | **0x70** | `LevelSpawner` |
| `LevelDigHoleArea` | `_index` | **0x98** | `int` |

### T025/HANDLER/000032a8 (done) — `Game.Level.LevelSpawnOnLevelPostInit.DestroyCurrentItems`, token `0x060032a9`, VA `0x1e64abc`

Fonte: `method-contract.json` (SHA conferido §1 item 26) +
`docs/RECON_FIELD_OFFSETS_2026-11-23.md` (SHA conferido §1 item 14).
É o **único** caso da amostra com offsets corroborados por duas fontes
independentes (tabela `MetadataRegistration.fieldOffsets` do `.so` +
assembly `ldr`):

| Dono | Campo | Offset | Corroboração |
|---|---|---|---|
| `Game.Level.LevelSpawnOnLevelPostInit` | `_points` | **0x30** | `ldr x20,[x19,#0x30]` |
| `Game.Level.LevelSpawnOnLevelPostInit` | `_isNewEveryLoad` | **0x38** | `ldrb w8,[x19,#0x38]` |
| `PWC.PersistentData.PDSceneObject` | `sceneGuid` | **0x20** | `ldr x0,[x8,#0x20]` após `TryGetComponent` |
| `PWC.Inventory.InventoryManager` (estáticos) | `<Instance>k__BackingField` | **0x8** | `ldr x9,[statics,#8]` |
| `PWC.Inventory.InventoryManager` | `<ItemsTracker>k__BackingField` | **0x38** | `ldr x0,[x9,#0x38]` |
| `PWC.Level.LevelUtils` (estáticos) | `OnBeforeDestroyLevelItemAction` | **0x8** | `ldr` na chamada do `Action<LevelItem>` |
| `PWC.Inventory.ItemsTracker.InventoryItemsTracker` | `_itemsState` | **0x10** | (não usado aqui) |

O doc corrige ainda um erro anterior: o rastreador é
`InventoryManager.Instance.ItemsTracker` (estático `+8`, depois campo
`+0x38`), não um "static `+0xb8`" solto; `+0xb8` é só o ponteiro
`static_fields` da classe IL2CPP. A tabela `fieldOffsets` foi achada por
busca em `.data.rel.ro` do padrão `qword 16859 | ptr | qword 16859`
(contador em `0x40d1110`, tabela em `0x4235148`); validação cruzada:
`DeepLinkManager._mapLinkToLevel = 0x28`, igual ao Cpp2IL e ao uso em
`HomePlayButton.LoadPlayScene`.

### T026/STATE_MACHINE/execute-next-frame (done) — `PazuCore.Utils`, type token `0x02000277`, type_definition_index 629

Fonte: `result.json` (SHA **divergente** — §7 D4), seção `fields` — 3
campos com offset **e** endereço do slot de offset no `.so`:

| Campo | Offset | token | `offset_address` | Confirmação Cpp2IL |
|---|---|---|---|---|
| `<>1__state` | **0x10** (16) | `0x4000c15` | `0xb59b5c` | `Utils.cs` linha 338 |
| `<>2__current` | **0x18** (24) | `0x4000c16` | `0xb59b60` | `Utils.cs` linha 339 |
| `action` | **0x20** (32) | `0x4000c17` | `0xb59b64` | `Utils.cs` linha 340 (`public Action action`) |

O `claim.json` correspondente **não menciona offset nem field** — só
metadados de escopo. Ou seja, mesmo dentro de um filho, os offsets
vivem no `result.json`, não no `claim.json`.

### T026/STATE_MACHINE/020000e8 (done) — `Poly2Tri.Utility.FixedArray3`1::<Enumerate>d__10`, type token `0x020000e8`, type_definition_index 230

Fonte: `result.json` (SHA conferido §1 item 30), seção `owner_cs.fields`
— 6 campos **sem offset** (todos `//Field offset: 0x0` no `.cs`,
placeholders não recuperados; o contrato se recusa a afirmar offsets):

| Campo | Tipo | Offset |
|---|---|---|
| `<>1__state` | `int` | — (0x0 placeholder) |
| `<>2__current` | `T` | — (0x0 placeholder) |
| `<>l__initialThreadId` | `int` | — |
| `<>4__this` | `FixedArray3<T>` | — |
| `<>3__<>4__this` | `FixedArray3<T>` | — (duplicado no `.cs`; registrado sem interpretação) |
| `<i>5__2` | `int` | — |

### RESPOSTA à pergunta do item 5

**Não existe nenhum dicionário de tipos nem contrato de layout
consolidado no repo. Só offsets espalhados por contrato.**

Evidência contada por mim:

- Varri todos os `path` citados na fila rev 2210 (908 tarefas): o único
  caminho com "field_offset" no nome é
  `docs/RECON_FIELD_OFFSETS_2026-11-23.md` — um doc de **7 campos, 6
  tipos, 1 caso** (§5, 000032a8). Não há `type_dict`, `dictionary` de
  tipos ou `layout` como artefato (os 472 "layout" na fila são quase
  todos nomes de cena `Level_*Layout*` ou o próprio registro do T023;
  os 82 "abi" são ABI de APK Android ou o próprio registro do T023).
- `reports/recon/t025_generic_bindings_investigation.json` tem
  `tables.field_offsets` e `tables.type_definition_sizes` — mas são
  **descritores de posição** (vaddr, count, stride, bytes, SHA dos bytes
  brutos da tabela no `.so`), não um dicionário por campo: `field_offsets
  {vaddr: 0x4235148, count: 16859, stride: 8, bytes: 134872, sha256:
  94394be6…}`; `field_bindings` tem só **2 entradas** (contadas por mim).
  O arquivo diz explicitamente: *"no claim of a universal parser or
  T024/T025 completion"*.
- Cada contrato amostrado carrega seus próprios offsets no seu próprio
  arquivo (`field_context_from_cpp2il`, `fields`, ou tabela no doc),
  com proveniência diferente por caso: Cpp2IL puro (00002d72,
  00008659), Cpp2IL + tabela de metadata + assembly (000032a8),
  Cpp2IL + endereço do slot no `.so` (execute-next-frame), ou nenhum
  offset (020000e8). Nenhum deles referencia um dicionário comum; não
  há `out/recon/tasks/T023/` nem arquivo versionado de layouts.
- A matéria-prima existe e é grande (11.413 `.cs` com comentários
  `//Field offset:`, tabela `fieldOffsets` de 16.859 entradas localizada
  no `.so`, ferramentas `il2cpp_field_offsets.py` /
  `recon_type_fields.py` / `il2cpp_vtable.py` que derivam offsets sob
  demanda), mas **nunca foi consolidada num artefato versionado** — que
  é exatamente a saída declarada do T023.

## 6. Conteúdo de `baseline.json` e `il2cpp_bootstrap.json` (lidos por mim)

### `baseline.json` (993.910 bytes, SHA `4d38fac0…`)

- **Não é um documento de tipos/layouts/ABI.** É um manifesto de
  integridade de arquivos coletado em 2026-11-01 (`schema_version: 1`,
  `evidence_class: "STATIC_local_tools"`, `collector_sha256:
  d105cf6e…`), com **2.385 entradas em `inputs`** (contadas por mim):
  `out/` 2.342, `client/` 35, `docs/` 4, `assets/` 3, `apk/` 1.
- **Zero entradas sob `out/recon/` e zero sob `out/cpp2il/`**; zero
  chaves com `il2cpp`, `metadata`, `libil2cpp` ou `DiffableCs`. Os 12
  "layout" no arquivo são classes de UI do Unity
  (`HorizontalLayoutGroup`, `GridLayoutGroup`, `LayoutElement`…) e
  `HomeLayout.cs` — nada de layout de memória.
- Cobre 3 APKs (`assets/base.apk` 28.991.662 bytes,
  `assets/split_UnityDataAssetPack.apk` 1.537.516.203 bytes,
  `assets/split_config.arm64_v8a.apk` 28.984.016 bytes) com
  `package_version_identity_consistent: true` e assinaturas verificadas.
  `git.head` registrado: `420b2ae6b47b035adeffa51d490e4bbde569c3cf`.
- Relevância para o T023: **só indireta** — prova a identidade dos APKs
  de origem, mas não contém nenhuma informação de tipos, offsets ou ABI
  do IL2CPP. Não serve como insumo de layout.

### `il2cpp_bootstrap.json` (56.727 bytes, SHA `6668aaef…`)

- **É a fonte canônica dos números do censo** (§2). Contém: metadata
  v31 (`magic 0xfab11baf`), tabelas (`strings` 2.305.256 bytes,
  `methods` 120.743 × 36 bytes, `types` 16.859 × 88 bytes, `images` 96 ×
  40 bytes), ELF (`ELF64 little-endian`, `EM_AARCH64`, `ET_DYN`,
  entry `0x1914d6c`, 8 LOAD segments, 29 sections, 477.256 relocações
  `R_AARCH64_RELATIVE` tipo 1027 + 152/1.631/373 de outros tipos),
  `codegen_module_candidate` (Assembly-CSharp, VA `0x3fccf10`,
  36.421 métodos, tabela de ponteiros `0x4280260`), 6 `checks_passed`,
  contagens (§2), **55 `pilot_targets`** (contados por mim),
  `cross_image_index` (96 imagens, 120.743 métodos, 10.336 ponteiros
  nulos, `index_path: "out/recon/il2cpp/metadata_methods.jsonl"`),
  `methods_index: "out/recon/il2cpp/assembly_csharp_methods.jsonl"`.
- **Sobre tipos/layouts/ABI, o que ele tem:** larguras de registro
  (typeDefinition 88 bytes, methodDefinition 36 bytes, image 40 bytes),
  contagens de tabelas, e os insumos com SHA (§2). **O que ele não
  tem:** nenhum field offset, nenhum tamanho de tipo por tipo, nenhuma
  vtable, nenhum contrato de ABI além de `EM_AARCH64`/`ET_DYN`, nenhum
  delegate/string/array/interface. Ocorrências contadas por mim no
  arquivo: `offset` 96× (quase todas file offsets / table offsets, não
  field offsets), `field` 0×, `layout` 1× (só na limitação "Metadata
  layout is deliberately narrow v31 interpretation"), `abi` 0×,
  `vtable` 0×, `barrier` 0×, `delegate` 0×, `interface` 1× (só numa
  limitação).
- **8 `limitations`** (lidas por mim), entre elas: "full CodeRegistration
  and MetadataRegistration are not yet recovered", "Generic
  instantiations, virtual/interface targets, RGCTX, exception paths and
  callbacks require further analysis", "Derived linked VAs are not
  observed runtime addresses; ELF load base remains unknown". Ou seja,
  o próprio bootstrap declara que o escopo do T023/T024 ficou para
  depois.
- O doc `RECON_IL2CPP_BOOTSTRAP.md` confirma os números e lista como
  artefatos os arquivos `out/recon/il2cpp/*.jsonl` que **não estão no
  repo** (§2, itens 16–17).

## 7. Divergências e ausências encontradas (números meus)

| # | Divergência / ausência | Evidência |
|---|---|---|
| D1 | `spec_ref.path` do T023 aponta para a raiz (`AVATAR_WORLD_MASTER_PLAN.md`); o plano está em `docs/` | raiz → 404 (mesmo padrão do T024, D1); `docs/AVATAR_WORLD_MASTER_PLAN.md` linha 289 confere |
| D2 | `source_doc_sha256` da fila (`7c2bd4db…`) ≠ plano atual na main (`de0a67c3…`, 57.766 bytes) | SHA medido do download fresco; o plano mudou depois da semente (mesmo padrão do T024, D2) |
| D3 | `input_refs` dos filhos T022/T025/T026 apontam `out/recon/il2cpp/*` — diretório inexistente no repo | `out/recon/il2cpp/` → 404; `out/recon/` listado sem `il2cpp/`; caminho real do `.so` é `il2cpp_in/libil2cpp.so` |
| D4 | `T026/STATE_MACHINE/execute-next-frame/result.json` na main (37.437 bytes, SHA-256 `61f0bf29…`) ≠ SHA registrado na fila (`f90b96c3…`) | dois downloads independentes idênticos; `notes.md`/`claim.json` do mesmo filho conferem; o arquivo foi atualizado na main sem atualizar o `evidence_ref` — ou o ref está defasado |
| D5 | Em `t025_generic_bindings_investigation.json`, `tables.field_offsets.sha256` == `tables.type_definition_sizes.sha256` (`94394be6…`), mesmo `bytes` (134.872) e vaddrs diferentes (`0x4235148` vs `0x4256020`) | duas tabelas distintas com hash idêntico: ou os bytes coincidem de fato, ou o produtor hashou a mesma região duas vezes — a verificar antes de confiar no descritor |
| D6 | T023 tem 0 filhos, `input_refs`/`evidence_refs` vazios, e não existe `out/recon/tasks/T023/` | fila rev 2210 + listagem de `out/recon/tasks/` (17 subdirs, sem T023) |
| D7 | `assembly_csharp_methods.jsonl` (25.894.414 bytes, SHA `30dbb43d…` na fila) não existe no repo em nenhum dos 17 caminhos testados | §2 |
| D8 | `pilot_disassembly.json`, `getter_operands.json`, `self_test.json` (citados em `RECON_IL2CPP_BOOTSTRAP.md` como `out/recon/il2cpp/*`) também dão 404 | §2, itens 16–17 |
| D9 | `baseline.json` não cobre nenhum arquivo de `out/recon/` ou `out/cpp2il/` (2.385 entradas, 0 nesses prefixos) | §6 |
| D10 | Toda a evidência herdada é `STATIC` (`game_executed=false` no `t025_generic_bindings_investigation.json`; sem validação dinâmica em nenhum doc lido) | arquivos §1 |

## 8. O que existe vs o que falta para o escopo do T023

| Item do escopo T023 | Existe (verificado) | Falta |
|---|---|---|
| Field offsets | 7 campos corroborados (doc RECON_FIELD_OFFSETS) + offsets espalhados em contratos T025/T026 (§5) + comentários `//Field offset:` em 11.413 `.cs` + tabela `fieldOffsets` de 16.859 entradas localizada no `.so` (só o descritor está no repo) + ferramenta `il2cpp_field_offsets.py` | Dicionário consolidado por tipo; offsets para os demais ~16.852 typeDefs; auditoria dos `.cs` com `0x0` placeholder; `global-metadata.dat` fora do repo impede re-derivar |
| Value/reference types | Tabelas de tipos contadas (16.859 typeDefs, stride 88) no bootstrap; `recon_type_fields.py` lista campos por tipo a partir do metadata local | Nenhuma classificação value vs reference por tipo; nenhum dicionário de tipos |
| Arrays | Menção no USAGE_TABLE (classe de array de `LevelWorldType` via `SzArrayNew`) e no escopo; `recon_static_array.py` existe (não lido) | Nenhum contrato de layout de array (header, length, elemento) |
| Interfaces | 3 slots de vtable de `LevelItem` provados; dispatch de interface adiado no bootstrap; bloco não-token afeta interfaces (`HomePlayButton`) | Inventário de interfaces e dispatch — escopo do T024, depende do T023 |
| Delegates | Idioma de invoke decodificado (`stage_dispatch.json`, 467 ocorrências brutas); `RECON_STAGE_DELEGATE_INVOKE.md` | Alvos por site, invocation lists, ordem — runtime desconhecido |
| Strings | Literais via metadata-usage (ex.: `GAME_CURRENT_WORLD`, índice 6540) no doc de bootstrap | Nenhum contrato de layout de string IL2CPP |
| ABI arm64/IL2CPP | ELF `EM_AARCH64`, metadata v31, strides de registro, fórmula de slot de vtable `(offset − 0x138) / 16`, codificação de `vtableMethods` e de metadata-usage (tags 1–7) | Nenhum documento de ABI consolidado (calling convention, marshalling, layout de `Il2CppClass`/`Il2CppObject` além do `+0x138`/`+0xb8` pontuais) |
| GC / write barriers | Helper `0x1b88694` (write-barrier tail) observado em 00008659/0000849c; `static_fields` em `+0xb8` | Nenhum inventário de write barriers; papéis dos helpers inferidos, não resolvidos para nomes runtime |
| Chamadas runtime | 4 helpers pinados (`0x1b88980` NRE, `0x1b88988` IOORE, `0x1b8885c` ClassInit, `0x1b886e8` metadata-usage) em RECON_RUNTIME_HELPERS; LSDA formal de 13 métodos (só 1 com LSDA) | Resolução dos helpers para nomes de função; `0x1b88694`/`0x1b8885c` com confiança média; sem validação dinâmica |
| **Saída declarada: dicionário de tipos e contratos de layout versionados** | **Nada** | **É o trabalho do T023: 0 filhos, 0 artefatos** |

## Arquivos desta revisão

- Este relatório: `evidence-review.md`
- Brutos baixados e medidos em `raw/`: `libil2cpp.so` (74.680.624),
  `baseline.json`, `il2cpp_bootstrap.json`, `pair.json`,
  `pilot_index.json`, `master_plan.md`,
  `t025_generic_bindings_investigation.json`, `events.jsonl`,
  `closure_candidates.jsonl`, `tools-il2cpp_field_offsets.py`,
  `tools-recon_type_fields.py`, `tools-il2cpp_vtable.py`, e em
  `raw/sample/`: 3 `method-contract.json` (T025), 2 `claim.json` + 2
  `result.json` (T026), 1 `.cs` (LevelMakerSwitcher), 6 docs
  `RECON_*_2026-11-2*.md`.
