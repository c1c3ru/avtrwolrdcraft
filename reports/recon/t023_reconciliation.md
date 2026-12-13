# T023 — Reconciliação: Tipos, layouts e ABI

**Data:** 2026-12-13. **Base:** main HEAD `5b583264`, `tasks.json` rev 2210,
4.567.858 bytes, SHA-256
`c1c36dfa866ce0aaa4a4bcc7ae97f07bc152894848877392c062419e9b61ebdd`,
contagens done=667, ready=11, pending=209, blocked_external=20, rejected=1,
total 908, histórico 200. **Nenhuma escrita no GitHub. Zero 429.**

Trabalho em `~/workspace/avtrwolrdcraft-t026/t023-reconciliation/`:
`BASE_NOTE.md`, `tasks_main.json` (cópia local da fila rev 2210),
`plan.md` (cópia de `docs/AVATAR_WORLD_MASTER_PLAN.md`, 57.766 bytes,
SHA `de0a67c31a9ccd41954990d8d438d69e49244ec7654374be706a2748a634f9ff`),
`docs-review/docs-review.md`, `evidence-review/evidence-review.md`,
`tools-review/tools-review.md`, `t023_proposed_tasks.json`,
`queue_proposal/`.

## 0. O que o T023 é

**Pai que precisa de filhos — não é folha executável.** Registro `pending`,
`planning_seed: true`, **0 filhos**, dependências `[T021, T022]`,
`input_refs`/`evidence_refs`/`unknown_ids` todos vazios, `next_action`:
"Reconcile inherited evidence and generate bounded child tasks with exact
inputs, paths, locks and acceptance before claim."

Escopo (plano, linha 289; registro, string idêntica): field offsets,
value/reference types, arrays, interfaces, delegates, strings e ABI
arm64/IL2CPP; conferir offsets por acessos de código e dados, incluindo
GC/write barriers e chamadas runtime. Saída declarada: **dicionário de
tipos e contratos de layout versionados**. Aceite: estruturas usadas nos
dossiês têm offsets justificados; não confundir objeto managed com
estrutura nativa nem renomear acesso incerto como campo conhecido.

Dependências: T021 (pai pending + 1 filho done, PAIR) e T022 (pai pending +
1 filho done, PILOT_INDEX — 5 tokens piloto de 36.421 MethodDefs). O T024
depende de [T022, T023] e o T025 de [T022, T023, T024]: o aceite final do
T024 e os dossiês do T025 dependem do T023 de fato.

**Proposta: duas ondas.** Onda A: 10 filhos delimitados, propostos agora
(§4). Onda B: contratos de layout por tipo para todos os tipos do
dicionário + derivação de `interfaceOffsets` + validação integral contra
`MetadataRegistration.fieldOffsets` — gerada A PARTIR do dicionário da
Onda A; contagem **não enumerável agora** sem fabricar números.

## 1. Registro vs plano — o que confere

Verificação campo a campo (docs-review): título, papel `lógica`, deps
`[T021, T022]`, maturidade `partial`, `input_and_steps`, `outputs` e
`acceptance` são **strings literalmente idênticas** às linhas 291–294 do
plano. `spec_ref.heading` e `spec_ref.line` (289) conferem. Dependências
de T021–T026 conferem todas com o plano (T021: T004/T013 L277; T022: T021
L284; T023: T021–T022 L291; T024: T022–T023 L298; T025: T022–T024 L305;
T026: T024–T025 L312). **Nenhuma divergência de dependências.**

## 2. O que a evidência confirma (STATIC, `game_executed=false`)

- **Par `.so`+metadata (identidade):** `il2cpp_in/libil2cpp.so`,
  74.680.624 bytes, SHA `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728`,
  ELF64 AArch64, stripped, BuildID `8b930053…`; `pair.json` (703 B,
  `187dea51…`) e `pilot_index.json` (807 B, `0ac11e1c…`) com SHAs iguais
  aos da fila. O caminho real é `il2cpp_in/` (único arquivo do
  diretório), não `out/recon/il2cpp/`.
- **Censo canônico:** `il2cpp_bootstrap.json` (56.727 B, `6668aaef…`):
  36.421 métodos Assembly-CSharp, 35.831 ponteiros resolvidos, 590 nulos,
  120.743 métodos em 96 imagens, 10.336 nulos, 16.859 typeDefs (stride
  88), 55 pilot targets. É a fonte dos números — não o `pilot_index.json`
  (que não cita nenhum insumo com SHA). Sobre tipos/layouts/ABI ele só
  tem larguras de registro e contagens: `field` 0×, `vtable` 0×,
  `barrier` 0×, `delegate` 0× no arquivo.
- **DiffableCs:** `out/cpp2il/DiffableCs/`, **11.413 arquivos `.cs`
  contados** (12.357 entradas, 19.377.262 bytes de `.cs`; Assembly-CSharp:
  4.197). Os `.cs` trazem declarações de campo com `//Field offset:` —
  ex. `LevelMakerSwitcher.cs`: `_directionType; //Field offset: 0x48`.
  É a matéria-prima dispersa dos offsets, não um dicionário.
- **Censos recontados:** `events.jsonl` 458 linhas (`488d1b84…`),
  `closure_candidates.jsonl` 1.147 linhas (`5e9a5520…`).
- **Offsets espalhados por contrato (amostra):** 00008659 (4 campos,
  `_directionType` 0x48, write barrier `0x1b88694`); 00002d72 (4 campos,
  só Cpp2IL, sem corroboração de metadata); 000032a8 (7 campos, **único
  com dupla corroboração** metadata+assembly); execute-next-frame
  (3 campos 0x10/0x18/0x20 com endereço do slot no `.so`); 020000e8
  (6 campos sem offset — `0x0` placeholder). O doc
  `RECON_FIELD_OFFSETS_2026-11-23.md` (2.166 B, `2600e236…`) é o único
  artefato de offsets do repo: **7 campos, 6 tipos, 1 caso**.
- **Ferramentas usáveis (com o par `.so`+metadata em mãos):**
  `il2cpp_field_offsets.py` (extrator, validado 2026-11-23:
  `DeepLinkManager._mapLinkToLevel == 0x28`, igual ao Cpp2IL);
  `recon_il2cpp.py` + `recon_il2cpp_pair.py` (biblioteca central
  metadata-v31/ELF); `il2cpp_vtable.py` e `recon_t031_vtable.py`;
  `il2cpp_method_usage.py` (GOT tag 6 → método + type args);
  `recon_t025_generics.py:verify()` (SHA `ff9be2f3…`, idêntico ao da
  T024, inalterada); `recon_t031_dispatch.py` (re-derivação de acessos
  a campo por call site); ferramentas de strings; `recon_static_array.py`
  (só conteúdo de array estático inicializado); `recon_pd_schema.py`
  (extrai `//Field offset:` de `.cs`, só namespaces PD).
- **Resposta à pergunta central: NÃO existe dicionário consolidado.**
  Nenhum dicionário de tipos nem contrato de layout versionado no repo.
  Varredura de todos os `path` da fila: o único com "field_offset" no
  nome é o doc de 7 campos. É exatamente a saída declarada do T023 —
  0 filhos, 0 artefatos.

## 3. Divergências e ausências (D1–D13)

| # | Divergência / ausência | Evidência |
|---|---|---|
| D1 | `spec_ref.path` do T023 aponta para a raiz (`AVATAR_WORLD_MASTER_PLAN.md`); o plano está em `docs/` — raiz dá **404 ao vivo** @ `5b583264`; `docs/AVATAR_WORLD_MASTER_PLAN.md` dá 200, 57.766 bytes, SHA `de0a67c3…` | docs-review §1; mesmo padrão do T024, D1 |
| D2 | `source_doc_sha256` do topo da fila (`7c2bd4db…`) ≠ SHA do plano atual na main (`de0a67c3…`, 57.766 bytes) — o plano mudou depois da semente | docs-review §3; confirma D2 do T024. **Não alterado** — decisão de fila |
| D3 | D1 é **sistêmico**: os **60 registros** da fila que têm `spec_ref` usam todos o caminho da raiz (recontagem sobre os 908 registros) | docs-review §3. Correção precisa atingir os 60, não um só — fora do escopo do T023 |
| D4 | `input_refs` dos filhos T022/T025/T026 apontam `out/recon/il2cpp/*` — **diretório inexistente** no repo (`out/recon/` listado sem `il2cpp/`); caminho real do `.so` é `il2cpp_in/libil2cpp.so` | evidence-review §1/§7 D3 |
| D5 | `T026/STATE_MACHINE/execute-next-frame/result.json` na main (37.437 bytes, SHA `61f0bf29…`, dois downloads idênticos) ≠ SHA registrado na fila (`f90b96c3…`) — arquivo atualizado sem atualizar o `evidence_ref` | evidence-review §1 item 29 / §7 D4 |
| D6 | Em `t025_generic_bindings_investigation.json`, `tables.field_offsets.sha256` == `tables.type_definition_sizes.sha256` (`94394be6…`), mesmo `bytes` (134.872) e vaddrs diferentes (`0x4235148` vs `0x4256020`) — verificar antes de confiar no descritor | evidence-review §5/§7 D5 |
| D7 | `assembly_csharp_methods.jsonl` (25.894.414 bytes, SHA `30dbb43d…` na fila) **não existe no repo em nenhum dos 17 caminhos testados** (incl. `out/recon/il2cpp_1.230/`, variantes de nome, `reports/recon/`, `il2cpp_in/`) | evidence-review §2 |
| D8 | T023 tem 0 filhos, `input_refs`/`evidence_refs` vazios, e não existe `out/recon/tasks/T023/` (404; `out/recon/tasks/` tem 17 subdirs, sem T023) | evidence-review §3/§7 D6 |
| D9 | `pilot_disassembly.json`, `getter_operands.json`, `self_test.json` (citados em `RECON_IL2CPP_BOOTSTRAP.md` como `out/recon/il2cpp/*`) também dão 404 | evidence-review §2/§7 D8 |
| D10 | `global-metadata.dat` (SHA `1ea14cf5…`, 16.072.324 bytes) e `metadata_methods.jsonl` (SHA `7d6a73ce…`) **não estão no repo** — só no PC/Drive | evidence-review §1; T024 §6. **Bloqueador dominante**: sem o `.dat`, nenhuma ferramenta do §2 roda a partir de um clone fresco |
| D11 | `pyelftools` exigido por 4 ferramentas (`il2cpp_field_offsets.py`, `il2cpp_method_usage.py`, `il2cpp_callers.py`, `il2cpp_lsda.py`) mas **ausente** do `tools/requirements-recon.txt` (só `capstone>=5.0`) | tools-review §F G11 |
| D12 | `build_e0.py` **não está no repo** (ausente da listagem completa de `tools/`, 283 entradas; 0 menções em `LOOP_STATE.md`) — o fix-up do lote 4 do T026 que neutralizou literais nele **não é auditável na main** | tools-review §D |
| D13 | Caminhos de dados padrão apontam para fora do repo: maioria das `recon_*` usa `out/recon/il2cpp` (inexistente); `recon_t031_vtable.py` tem padrão absoluto local (`/home/deppi/avatarworld-re/out/recon/il2cpp`, já D12 no T024) | tools-review §F G12 |

## 4. Correções a reconciliações anteriores (R1–R2)

| # | Correção | Evidência |
|---|---|---|
| R1 | **D11 do T024 REFUTADA.** O T024 afirmou que o plano (linha 305) diz que o T025 depende de "T024–T025" ("T025 dependendo de si mesmo"). Leitura independente no plano e no download fresco: a **linha 305** diz literalmente *"lógica; T022–T024; planned."* — confere exatamente com a fila (`[T022, T023, T024]`). A cadeia "T024–T025" existe no plano, mas na **linha 312, seção do T026**, que também confere com a fila (`[T024, T025]`). Foi erro de atribuição de linha. A decisão de fila pendente do T024 ("corrigir o erro de dependência do plano na linha 305", §8) **não tem objeto**. | docs-review §4 |
| R2 | **D4 do docs-review desta reconciliação REFUTADA (pelo coordenador).** O `seed_sha256` do topo da fila (`ab08eee1…`) **É** o SHA-256 de `docs/AVATAR_WORLD_TASKS.json` na main (101.227 bytes, verificado por download fresco) — nunca foi um hash do plano. A comparação "seed_sha256 ≠ SHA do plano" é categoria errada: o valor está correto para o seu referente real (o documento-semente, cujo `source_doc_sha256` interno é `7c2bd4db…`, igual ao do topo da fila). D2 (plano mudou desde a semente) permanece de pé. | download fresco + SHA medido pelo coordenador |

## 5. O que falta (além de D1–D13)

Ferramental ausente, itens nomeados (tools-review §F): G1 Cpp2IL não
versionado (só a saída `out/cpp2il/DiffableCs`); G2 nenhum extrator de
offsets por desassembly (o trabalho de T025/T026 foi manual por
contrato); G3 nenhum validador de layout/ABI e nenhum dicionário de
tipos versionado; G4 nenhum extrator de interfaces/`interfaceOffsets`;
G5 nenhum detector de GC/write barriers; G6 nenhum decodificador de
layout de delegate; G7 nenhum validador de layout de `System.String`;
G8 nenhum validador de layout de array; G9 nenhum classificador
value/reference em escala; G10 nenhum inventário de chamadas runtime;
G13 nenhum artefato com `T023` no nome; G14 zero testes
`test_il2cpp_*.py`. `tools/data/t015_type_category_rules.json` (1.587
entradas) existe, mas é **classificação de cena do T015** (voto
majoritário), não regra de tipos/layouts — **não existe análogo para
tipos/layouts/ABI**. `baseline.json` (993.910 B, 2.385 entradas) é
manifesto de integridade de APKs: zero entradas sob `out/recon/` ou
`out/cpp2il/`, nada de tipos/layouts/ABI. Toda a evidência herdada é
`STATIC` (`game_executed=false`); sem validação dinâmica em nenhum doc
lido. Fração desconhecida dos 11.413 `.cs` traz `0x0` como placeholder —
contar é o filho 1 da Onda A.

## 6. Onda A — 10 filhos delimitados propostos

Em `t023_proposed_tasks.json` (detalhes, insumos com SHA, locks e aceite
por filho). Todos `pending`, `allowed_paths` sob `out/recon/tasks/T023/**`,
revisão independente por filho, nada marcado done sem ela.

| # | Filho | O que faz | Executável a partir do repo? |
|---|---|---|---|
| 1 | `T023/FIELD_OFFSETS/dictionary` | Dicionário de field offsets versionado a partir dos comentários `//Field offset:` dos 11.413 `.cs` do DiffableCs; `0x0` auditado e sinalizado como unknown, nunca afirmado como offset; contagens reconciliadas aos 11.413 arquivos | sim (DiffableCs versionado) |
| 2 | `T023/FIELD_OFFSETS/corroborate-dossiers` | Corroborar os offsets espalhados dos dossiês (00008659, 00002d72, 000032a8, execute-next-frame) por re-medição em assembly (`ldr`/`str`) no `.so` — o caminho do 000032a8, único com dupla corroboração | sim (`.so` + contratos no repo) |
| 3 | `T023/TYPES/value-reference` | Classificação value vs reference por tipo a partir das declarações do DiffableCs, reconciliada aos 16.859 typeDefs do bootstrap (stride 88) | sim (`.cs` + bootstrap); validação por metadata: unknown |
| 4 | `T023/LAYOUT/dossier-contracts` | Contratos de layout versionados para as estruturas usadas nos dossiês done (00008659, 00002d72, 000032a8, execute-next-frame, 020000e8), com proveniência por campo; `0x0` permanece unknown | sim (contratos no repo) |
| 5 | `T023/STRINGS/layout` | Contrato de layout de `System.String` (offset de length/chars; managed vs buffer nativo) a partir do DiffableCs + xrefs de literais | parcial (validação por metadata: unknown) |
| 6 | `T023/ARRAYS/layout` | Contrato de layout de SZARRAY (header, length, stride de elemento) a partir do DiffableCs + `recon_static_array.py` (só conteúdo de array estático inicializado) | parcial (validação por metadata: unknown) |
| 7 | `T023/DELEGATES/layout` | Contrato de layout de `MulticastDelegate` (alvo/método/lista de invocação) a partir do DiffableCs + `stage_dispatch.json` + `RECON_STAGE_DELEGATE_INVOKE.md` | sim (insumos no repo) |
| 8 | `T023/INTERFACES/inventory` | Inventário de interfaces por tipo a partir do DiffableCs (declarações + implementadores, padrão `recon_pd_schema.py:implementers()`); `interfaceOffsets` derivados: unknown (precisa do metadata) | parcial |
| 9 | `T023/ABI/arm64-il2cpp` | Documento de ABI arm64/IL2CPP: calling convention, âncoras de layout `Il2CppClass`/`Il2CppObject` (`+0x138` vtable, `+0xb8` static_fields — ambos já medidos), a partir do `.so` somente-leitura + bootstrap | sim |
| 10 | `T023/RUNTIME/barriers-calls` | Inventário de GC/write barriers e chamadas runtime a partir das amostras dos contratos (helpers `0x1b88694` write barrier, `0x1b88980`, `0x1b88988`, `0x1b8885c`, `0x1b886e8`) + `RECON_RUNTIME_HELPERS_2026-11-23.md`; resolução para nomes runtime: unknown | parcial |

Dependências entre filhos: 2 ← 1; 4 ← 1, 2, 3; 5, 6, 7, 8 ← 1; 10 ← 4.
Todos carregam T021/T022 (deps do pai) como unknowns explícitos.

**Onda B (não enumerável agora):** contratos de layout por tipo para
todos os tipos do dicionário do filho 1 + derivação de `interfaceOffsets`
+ validação integral contra `MetadataRegistration.fieldOffsets`
(`il2cpp_field_offsets.py`, que exige o `.dat`). Gerada a partir do
dicionário da Onda A; contagem depende da cobertura do dicionário e da
disponibilidade do `global-metadata.dat`.

## 7. Unknowns registrados (pai + filhos)

- `T023/t022_inventory_incomplete` — T022: 5/36.421 tokens revisados
- `T023/metadata_missing` — `global-metadata.dat` + `metadata_methods.jsonl` fora do repo (D10)
- `T023/assembly_methods_missing` — `assembly_csharp_methods.jsonl` ausente em 17 caminhos (D7)
- `T023/spec_ref_root_404` — D1 (sistêmico: 60 registros, D3)
- `T023/source_doc_sha_mismatch` — D2 (plano mudou desde a semente)
- `T023/d11_t024_refuted` — R1 (D11 do T024 não tem objeto)
- `T023/seed_sha_correct` — R2 (`seed_sha256` é o hash de `docs/AVATAR_WORLD_TASKS.json`, correto)
- `T023/execute_next_frame_sha_mismatch` — D5 (result.json na main ≠ `evidence_ref` da fila)
- `T023/generic_bindings_sha_collision` — D6 (duas tabelas, mesmo SHA)
- `T023/pyelftools_undeclared` — D11
- `T023/build_e0_not_in_repo` — D12 (fix-up do lote 4 não auditável na main)
- `T023/dictionary_missing` — a saída declarada (dicionário + contratos de layout) não existe
- `T023/placeholder_0x0_unmeasured` — fração de `.cs` com `0x0` desconhecida até o filho 1

## 8. Proposta de fila

`queue_proposal/tasks_new_t023.json` — minificado, base rev 2210 →
**nova revisão 2221** (11 registros: 1 pai + 10 filhos; mesma regra dos
lotes: revisão = base + nº de registros alterados). O pai muda só 5
campos (`spec_ref`, `evidence_refs`, `input_refs`, `unknown_ids`,
`next_action`) e segue pending. **Atenção:** a PR #206 (T024) também
reivindica a revisão 2221 a partir da mesma base — as duas propostas são
alternativas sobre a rev 2210; quem mergear primeiro obriga a outra a
ser reconstruída (e o escapado, remedido).

Contagens após envio: done=667, ready=11, pending=219, blocked=20,
rejected=1, **total 918** (+10 filhos). Histórico com janela rolante de
200. Pacote: 6 arquivos (este relatório, `t023_proposed_tasks.json`,
3 revisões, `tasks.json`). **NÃO enviado** — aguarda autorização do
Cícero no chat, com ele presente para os cartões de aprovação; antes do
envio, re-verificar drift da main e o estado das PRs #204/#205/#206.

## 9. O que fica para depois

- Enviar a proposta (autorização separada); executar a Onda A com
  revisão independente por filho; depois gerar a Onda B a partir do
  dicionário.
- T022 (inventário canônico — 5/36.421) e T021 (pareamento) são
  pré-requisitos estruturais; o aceite final do T023 depende deles de
  fato, e o do T024 depende do T023.
- Decisões de fila pendentes (fora do T023, para o usuário):
  corrigir `spec_ref.path` nos 60 registros (D3) e `source_doc_sha256`
  do topo (D2); o `evidence_ref` defasado do execute-next-frame (D5);
  o descritor de `field_offsets`/`type_definition_sizes` com SHA
  idêntico (D6).
- Depois: T025 (9 ready + 1 rejected), T020 (20 blocked_external),
  pais T002–T060, V/L/C.
