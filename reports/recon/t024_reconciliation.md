# Reconciliação do T024 — Generics, virtual dispatch, reflexão e callbacks

**Data:** 2026-12-13. **Base:** main HEAD `5b583264`, `reports/recon/tasks.json`
revisão 2210, 4.567.858 bytes, SHA-256
`c1c36dfa866ce0aaa4a4bcc7ae97f07bc152894848877392c062419e9b61ebdd`,
done=667, ready=11, pending=209, blocked=20, rejected=1, total 908.
Base verificada por download fresco de `raw.githubusercontent.com` no início
do trabalho; cópia em `tasks_main_base.json`.
**PRs abertas sobre a mesma base:** #204 (lote 3 do T026, rev 2210 → 2220)
e #205 (lotes 20–24, rev 2210 → 2256), ambas abertas, não mergeadas, não
tocadas. Se qualquer uma mergear, a proposta desta reconciliação precisa
ser reconstruída sobre a nova base.
**Método:** o da reconciliação do T026 (2026-12-11 15:05): registro da fila
vs evidência real, recontagem (não cópia de prosa), metadados verbatim.
Três trabalhadores em paralelo: docs (8 documentos), evidência estruturada
(7 arquivos), ferramentas/diretórios/revisões T025.
**Nenhuma escrita no GitHub. Zero 429.**

## 1. O que o registro do T024 afirma

Registro `T024` na fila (rev 2210), `pending`, `planning_seed: true`,
`baseline_maturity: "planned"`, papel `lógica`, dependências `[T022, T023]`:

- **Título:** "Generics, virtual dispatch, reflexão e callbacks".
- **input_and_steps:** "vtables, interfaces, generic sharing/RGCTX,
  invokers, delegates, reflexão, registro de eventos e callbacks;
  reconstruir conjuntos possíveis de alvos e identidade de instanciações."
- **outputs:** "grafo de chamadas com resolução/proveniência e unknown por
  call site."
- **acceptance:** "nenhuma ligação é presumida só por nome; mesmo endereço
  pode representar vários contratos genéricos; alvos desconhecidos impedem
  certificação dos efeitos dependentes."
- **spec_ref:** `{path: "AVATAR_WORLD_MASTER_PLAN.md",
  heading: "#### T024 — Generics, virtual dispatch, reflexão e callbacks",
  line: 296}`.
- **allowed_paths:** `["out/recon/tasks/T024/**"]`.
- **input_refs: [] — evidence_refs: [] — unknown_ids: [] — attempts: [] —
  owner: null — lease: null — review: null.**
- **next_action:** "Reconcile inherited evidence and generate bounded child
  tasks with exact inputs, paths, locks and acceptance before claim."
- **Filhos: 0.** É um pai sem filhos, igual ao T026 antes da reconciliação.

## 2. O que a evidência confirma

### 2.1 A especificação existe — mas o spec_ref tem o caminho errado

- O plano mestre existe em **`docs/AVATAR_WORLD_MASTER_PLAN.md`** (57.766
  bytes, SHA-256
  `de0a67c31a9ccd41954990d8d438d69e49244ec7654374be706a2748a634f9ff`),
  e a seção do T024 está **na linha 296, exatamente como o registro diz**.
- **DIVERGÊNCIA D1:** o `spec_ref.path` do registro é
  `AVATAR_WORLD_MASTER_PLAN.md` (raiz) — esse arquivo **não existe** na
  raiz (HTTP 404 verificado). O caminho correto é
  `docs/AVATAR_WORLD_MASTER_PLAN.md`. O campo `source_doc` do topo da fila
  já traz o caminho correto (`docs/AVATAR_WORLD_MASTER_PLAN.md`); só o
  `spec_ref` do T024 está errado.
- O conteúdo da seção confere com o registro (papel lógica, deps T022–T023,
  planned, mesmas entradas/saída/aceite).
- **DIVERGÊNCIA D2 (fora do escopo do T024, registrada):** o
  `source_doc_sha256` do topo da fila
  (`7c2bd4dbb3a3e29c12e347cfd66e232996a25ae36303de2e33d29d8cfd70611f`)
  **não confere** com o SHA do arquivo atual na main (`de0a67c3…`).
  O plano mudou depois da semente da fila (ou o hash da semente foi
  calculado sobre outra versão). Os `input_refs` dos filhos vivos do T026
  também carregam o SHA antigo do plano. Não alterado nesta proposta —
  é decisão de fila, não de T024.

### 2.2 A base estrutural existe e está validada

`reports/recon/il2cpp_bootstrap.json` (56.727 bytes, SHA
`6668aaef31e7d1474fa4504ec40f9649806d147f9d0b1c239f03d141ffa1dd9c`,
confere com o SHA citado em `discovery_children.json`):

- Metadata v31 + ELF, joins token→ponteiro→VA→offset validados para
  Assembly-CSharp: **36.421 métodos, 35.831 ponteiros resolvidos, 590
  nulos**; índice cruzado de 96 imagens: **120.743 métodos, 10.336
  ponteiros nulos**.
- Insumos com hashes: `libil2cpp.so` SHA `b63661fa…`, `global-metadata.dat`
  SHA `1ea14cf5…`.
- **Limite declarado no próprio arquivo (8 limitations):** "Generic
  instantiations, virtual/interface targets, RGCTX, exception paths and
  callbacks require further analysis" — isto é, o bootstrap adia
  explicitamente todo o escopo do T024 para análise posterior.
  `CodeRegistration`/`MetadataRegistration` completos ainda não foram
  recuperados.

### 2.3 Tabelas de registro genérico localizadas e contadas

`reports/recon/t025_generic_bindings_investigation.json` (20.802 bytes,
SHA `7739983c26b976874ffc03ac199700a6eebd1292ea68b19ce3aada3bffca4fe1`):

- 10 tabelas: `generic_classes` **13.115**, `generic_insts` **9.494**,
  `generic_method_functions` **75.923**, `types` **46.980**,
  `method_specs` **97.827**, `field_offsets` **16.859**,
  `type_definition_sizes` **16.859**, `generic_method_pointers` **75.683**,
  `invokers` **16.451**, `codegen_modules` **96**.
- **7 joins estáticos exatos** num caso estreito (IsSceneAvailable /
  MPOwnership): 3 `HashSet<string>` (`.ctor`/`Add`/`Contains`), 2
  `Dictionary.Clear`, 2 campos. Revisão independente
  (`t025_generics_review.json`, 2026-11-07, 13 testes, 0 falhas) aceita as
  identidades estáticas e deixa `UNKNOWN`: resolução de `MethodInfo` em
  runtime, correção de generic sharing, corpos de coleções, efeitos.
  `queue_done_supported=false`.
- O próprio arquivo diz: *"no claim of a universal parser or T024/T025
  completion"*. `game_executed=false`.

### 2.4 Mecanismo de invoke de delegate decodificado; 5 registros de cena

- `docs/RECON_STAGE_DELEGATE_INVOKE.md` + `reports/recon/stage_dispatch.json`
  (7.376 bytes, SHA `4910504a…`): os 3 dispatches Stage1–3 de `LoadScene`
  totalmente decodificados (guard null `cbz`, alvo em `+0x18`, args em
  `+0x40`/`+0x28`, `blr x9`); a sequência de 4 instruções ocorre **467
  vezes** no `.so` (scan bruto, não contagem verificada por desassembly) —
  é o idioma genérico IL2CPP de invoke de delegate. Quais handlers rodam e
  em que ordem (Stage2 tem 2 assinantes) é propriedade de runtime do
  objeto delegate — **não estabelecido**.
- `docs/RECON_SCENE_SUBSCRIBERS.md` + `reports/recon/scene_subscribers.json`
  (41.173 bytes, SHA `e1654dea…`): **5 arestas estáticas** registro→handler
  (4 Stage1/2/3 + 1 Unity `activeSceneChanged`), **13 candidatos** `B`/`BL`
  diretos (8+3+2), todos com edges positivos estáticos após o follow-up.
  `reports/recon/scene_unsubscribers.json` (18.276 bytes, SHA
  `ce012d99…`): **4 pares** `Awake` → `OnDestroy`. **A 5ª aresta
  (`activeSceneChanged`) não tem remoção investigada.**
- Tudo `STATIC`, `game_executed=false`: inscrição efetiva, ordem de
  invocation lists, execução, efeitos, duração e desinscrição efetiva são
  **desconhecidos**.

### 2.5 5 call sites genéricos e 3 slots de vtable provados — escopo local

- `docs/RECON_GENERIC_USAGES_2026-11-23.md` (2.235 bytes, SHA
  `3312a931…`): cadeia GOT → `.data` → `methodSpecs` (97.827) →
  `genericInsts` (9.494) decodifica MethodRefs; **5 call sites genéricos
  provados** em `DestroyCurrentItems`/`DestroyLevelItem`
  (`GetComponent`/`GetComponentsInChildren`/`TryGetComponent` ×2/
  `GetComponentInParent<ICATarget>`), 4 typeDefs provados. Falta validação
  dinâmica e revisão independente.
- `docs/RECON_LEVELITEM_VTABLE_2026-11-23.md` (1.740 bytes, SHA
  `05774736…`): fórmula de slot `(offset − 0x138) / 16` validada; **3 slots
  virtuais provados** de `LevelItem` (96, 97, 61; `vtable_count` 103).
  Escopo: **1 classe, 1 método**. Nada sobre outras vtables, interfaces
  ou o conjunto global de despachos virtuais.
- `reports/recon/t026_generic_machines.json` (15.796 bytes, SHA
  `19c2e27b…`): 4 máquinas `MoveNext` nulas com **6 method specs e 6 alvos
  registrados** (alternativas genéricas, não seleção). Todas
  `complete_body_proven=false`, `semantic_completion=false`,
  `can_close_t026=false`.

### 2.6 O censo de 458 eventos + 1.147 closures EXISTE — como inventário

- `out/recon/t026-inventory/events.jsonl` (**454.159 bytes, 458 linhas
  recontadas**; SHA
  `488d1b84b40169fc166a753e2021e5baac78350ce01a9b089f565424b2fafd04`) e
  `out/recon/t026-inventory/closure_candidates.jsonl` (**318.006 bytes,
  1.147 linhas recontadas**; SHA
  `5e9a5520fc7366823da774c67b3028f1d8eb8662088625b7de10f0635d95eb57`).
- **Correção de registro:** a revisão de evidência desta reconciliação
  refutou o censo para os 7 arquivos que examinou
  (`discovery_children.json` NÃO é o censo — são 387 filhos de
  planejamento, zero do T024); o censo estruturado existe noutro diretório
  (`out/recon/t026-inventory/`), não examinado por aquele trabalhador.
  O que os arquivos provam é o inventário por item (accessors, tokens,
  donos); o que **não** provam — dito explicitamente em
  `docs/RECON_COROUTINES.md` — é **assinantes, efeitos ou cobertura global
  de callbacks**. A classificação dos closures é
  `INFERRED_name_shape_closure_candidate_not_complete_callback_universe`.
- `out/recon/t026-inventory/` tem ainda `child_specs.json` (1.423.205),
  `machines.jsonl` (1.770.740), `historical_unmatched.jsonl` (0 bytes) e
  `interface_decode_unknowns.jsonl` (0 bytes).

### 2.7 O bloco de 6.390 entradas não-token — limite estrutural documentado

`docs/RECON_IL2CPP_USAGE_TABLE_2026-11-24.md` (6.643 bytes, SHA
`0cec2fe7…`): das 66.844 entradas da `.data` apontadas pela `.got`,
**6.390 formam um único bloco contíguo** (`0x42e55f8`..`0x42f1da0`) que
**não decodifica** como token IL2CPP. **9.364 de 35.831 métodos (26,1%)**
e **3.089 de 4.715 tipos** são afetados — entre eles o despacho de
`HomePlayButton` e interfaces associadas, que ficam inferidos. Não se sabe
se o bloco é cifrado/ofuscado (PairIP já documentado) ou outra estrutura;
nenhum decodificador foi achado nas 24 funções de `.init_array`; a
medição de impacto foi feita com script corrigido mas **não reexecutada
por inteiro** (só `--limit 300`). Resolver exige dump de memória
pós-inicialização ou achar a rotina que escreve o bloco.

### 2.8 Ferramental pronto — e o que falta nele

Pronto para reutilizar (só cabeçalhos lidos, nada executado):

- `tools/il2cpp_vtable.py` (57 linhas, standalone) e
  `tools/recon_t031_vtable.py` (75 linhas) — slot vtable → método, fórmula
  validada. **Fragilidade:** `recon_t031_vtable.py` tem como padrão um
  caminho absoluto local (`/home/deppi/avatarworld-re/out/recon/il2cpp`).
- `tools/recon_t031_dispatch.py` (361 linhas) — dispatch indireto com
  re-derivação independente a partir de metadata (não confia em cache).
- `tools/recon_t025_generics.py` (269 linhas) — `verify()` das tabelas de
  registro, reutilizada por `recon_t031_dispatch.py` e
  `recon_t026_generic_machines.py`.
- `tools/recon_scene_subscribers.py` (220 linhas) — guard das 5 arestas;
  `tools/recon_callback_probe.py` (137 linhas) — modelo de evidência de
  closure com guards (`<LoadScene>b__0`); `tools/recon_t026_generic_machines.py`
  (105 linhas) — padrão de máquinas genéricas nulas sem forçar conclusão.
- Critérios de fechamento de piloto e de pai do T025
  (`t025_scope_review_2026-11-07.json`, 2026-11-07): **todos os alvos
  indiretos/callback/genéricos relevantes resolvidos; caminhos semânticos
  desconhecidos requeridos impedem completude**; dependências T022/T023/
  **T024 todas `pending`**; 3 achados bloqueadores (corpo não provado,
  sem reconciliação de inventário, bindings genéricos do getter não
  resolvidos); `parent_completion_supported=false`.

Falta:

- **Nada com `T024` no nome** em nenhum diretório sondado
  (`out/recon/tasks/` não tem `T024/`; nenhum artefato ou ferramenta
  específica do T024).
- Destinos de escrita não estabelecidos pelo cabeçalho em 4 das 7
  ferramentas — é preciso ler o corpo antes de encadear qualquer pipeline.
- Nenhum inventário de vtables, interfaces, RGCTX ou reflexão.

## 3. Divergências e ausências (resumo)

| # | Divergência / ausência | Evidência |
|---|---|---|
| D1 | `spec_ref.path` do T024 aponta para a raiz; o plano está em `docs/` | `AVATAR_WORLD_MASTER_PLAN.md` → 404 na raiz; `docs/AVATAR_WORLD_MASTER_PLAN.md` linha 296 confere |
| D2 | `source_doc_sha256` da fila (`7c2bd4db…`) ≠ plano atual na main (`de0a67c3…`) | SHA medido do download fresco; fora do escopo do T024 — registrado, não alterado |
| D3 | `input_ref` do T024/T026 aponta `out/recon/il2cpp/libil2cpp.so` — caminho não existe no repo | Real: `il2cpp_in/libil2cpp.so` (commit d59ef7f3); corrigido nos filhos novos |
| D4 | Registro do T024 vazio: `input_refs`, `evidence_refs`, `unknown_ids` todos `[]`; 0 filhos | Registro lido da fila rev 2210 |
| D5 | `discovery_children.json` NÃO é o censo 458/1.147 (387 filhos de planejamento, zero do T024) | Recontagem: `"closure"` 0×, `"458"` 0× no arquivo |
| D6 | O censo 458/1.147 existe (`t026-inventory/`), mas só como inventário por item — sem assinantes/efeitos/cobertura | `events.jsonl` 458 linhas, `closure_candidates.jsonl` 1.147 linhas, recontadas |
| D7 | Nenhum inventário de vtables, interfaces, RGCTX, reflexão | `il2cpp_bootstrap.json` adia tudo para "further analysis" |
| D8 | Dependências do T024 incompletas: T022 só tem 1 filho done (5 tokens piloto de 36.421 MethodDefs); T023 tem 0 filhos, sem reconciliação | Fila rev 2210; cópia local do LOOP_STATE (11/12) afirma o universo de 36.421 |
| D9 | Toda a evidência herdada é `STATIC` (`game_executed=false` em todos os arquivos que trazem o campo) | Arquivos 2–5 da revisão de evidência |
| D10 | Bloco de 6.390 entradas não-token: 26,1% dos métodos afetados; natureza desconhecida | `RECON_IL2CPP_USAGE_TABLE_2026-11-24.md` |
| D11 | Plano mestre diz T025 depende de "T024–T025" (linha 305); a fila diz T022, T023, T024 | Plano vs fila; T025 dependendo de si mesmo é erro do plano — registrado, fora de escopo |
| D12 | `recon_t031_vtable.py` usa caminho absoluto local como padrão | Cabeçalho da ferramenta |

## 4. Natureza do T024: pai que precisa de filhos — em duas ondas

O T024 **não é folha executável diretamente**: seu aceite exige "grafo de
chamadas com resolução/proveniência e unknown por call site", e não existe
nenhum inventário por item de vtables, interfaces, RGCTX ou reflexão a
partir do qual gerar filhos de resolução — ao contrário do T026, que tinha
o censo de fluxo de 449 máquinas pronto antes da reconciliação.

- **Onda A (10 filhos delimitados, propostos agora):** censos e resoluções
  delimitadas sobre a evidência que já existe (tabelas genéricas
  localizadas, idioma de delegate, grafo de cena, censos 458/1.147) +
  montagem do grafo. Cada filho tem insumos exatos com SHA, caminhos,
  locks e aceite próprios (ver `t024_proposed_tasks.json`).
- **Onda B (a gerar depois da Onda A):** filhos de resolução por item
  (por vtable, por instanciação, por call site, por evento, por closure),
  gerados A PARTIR dos censos da Onda A — no modelo do T026, cujos 449
  filhos nasceram do censo de fluxo. A contagem da Onda B depende dos
  resultados da Onda A e **não pode ser enumerada agora** sem fabricar
  números.

Os 10 filhos da Onda A:

| # | Filho | Escopo delimitado |
|---|---|---|
| 1 | `T024/VTABLE/census` | Inventário de vtables: classe → slots → método, com proveniência (metadata + `libil2cpp.so`) |
| 2 | `T024/GENERICS/instantiation-identity` | Identidade das instanciações genéricas das tabelas localizadas (13.115 classes / 9.494 insts / 75.923 funções / 97.827 specs) |
| 3 | `T024/GENERICS/invokers-rgctx` | Invokers (16.451) + RGCTX: qual invoker serve qual instanciação |
| 4 | `T024/DELEGATES/indirect-call-census` | Censo das 467 ocorrências do idioma delegate-invoke + resolução de alvo por site |
| 5 | `T024/EVENTS/scene-subscribers` | Completar o grafo de subscribers de cena: 9 candidatos restantes + remoção ausente de `activeSceneChanged` + ordem de invocation |
| 6 | `T024/EVENTS/declarations` | Resolver as 458 declarações de eventos (censo já existe) |
| 7 | `T024/CLOSURES/candidates` | Resolver os 1.147 candidatos a closure (censo já existe) |
| 8 | `T024/REFLECTION/call-sites` | Censo de call sites de reflexão (nenhum inventário existe) |
| 9 | `T024/INTERFACES/dispatch` | Dispatch de interface: call site → implementações possíveis (depende do filho 1) |
| 10 | `T024/CALLGRAPH/assembly` | Montar o grafo de chamadas do T024 (saída declarada do pai; depende dos filhos 1–9) |

Dependências: todos carregam T022 e T023 (deps do pai) como unknowns
explícitos — no modelo do T026, que trabalhou com T024/T025 pendentes.
O filho 9 depende do filho 1; o filho 10 depende dos filhos 1–9.
Nenhum filho presume ligação por nome; nenhum vai a `done` sem revisão
independente; o que a evidência não fechar fica `pending` documentado.

## 5. Unknowns do T024 (registrados na proposta)

- `T024/vtable_inventory_missing` — nenhum inventário de vtables.
- `T024/interface_dispatch_unresolved` — dispatch de interface sem
  inventário nem resolução.
- `T024/rgctx_not_inventoried` — RGCTX não inventariado.
- `T024/reflection_call_sites_not_inventoried` — nenhum censo de reflexão.
- `T024/non_token_block_6390` — bloco de 6.390 entradas não-token; 26,1%
  dos métodos afetados; natureza desconhecida.
- `T024/generic_sharing_correctness_unknown` — correção de generic sharing
  em runtime desconhecida (só identidades estáticas).
- `T024/subscriber_graph_incomplete` — 9 candidatos de registro abertos;
  `activeSceneChanged` sem remoção investigada.
- `T024/invocation_order_unknown` — ordem de handlers (Stage2 tem 2
  assinantes) desconhecida.
- `T024/runtime_validation_absent` — nenhuma observação em runtime
  (`game_executed=false` em toda a evidência herdada).
- `T024/t022_inventory_incomplete` — T022: 5/36.421 tokens revisados.
- `T024/t023_unreconciled` — T023: 0 filhos, sem reconciliação.

## 6. Insumos — premissa re-verificada

- `il2cpp_in/libil2cpp.so`: **NO REPO** (commit d59ef7f3, 74.680.624
  bytes, SHA `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728`;
  magic ELF `7f 45 4c 46` confirmado por range request nesta reconciliação).
  O status "404 on main" das propostas do T026 está **desatualizado** para
  este insumo — corrigido nos filhos novos (caminho real
  `il2cpp_in/libil2cpp.so`).
- `global-metadata.dat` (16.072.324 bytes, SHA
  `1ea14cf5…`): **fora do repo** — só no PC/Drive do usuário.
- `metadata_methods.jsonl` (SHA
  `7d6a73ceae5f67589766b8bb7878caed08eb56d1619b1cd55302135482b20eeb`):
  **fora do repo** — só no PC/Drive do usuário. É o bloqueador dominante
  conhecido (índice cruzado de 120.743 métodos).
- `out/recon/il2cpp/` **não existe** no repo (confirmado pela listagem de
  `out/recon/`): os caminhos `out/recon/il2cpp/*` nas propostas antigas
  são caminhos locais de análise, não caminhos do repo.

## 7. Proposta de fila

`queue_proposal/tasks_new_t024.json` (a construir): base rev 2210 → nova
revisão **2221** (11 registros alterados: 1 pai + 10 filhos novos;
convenção +1 por registro, como nos lotes 1–4 do T026 — a exceção do
piloto, +1 para 6 filhos, foi construção diferente da primeira importação).
Contagens após envio: **done=667, ready=11, pending=219,
blocked=20, rejected=1, total 918**. Histórico com janela rolante de 200.
Nada enviado ao GitHub — proposta local, aguardando autorização separada.
**Atenção:** as PRs #204 e #205 estão abertas sobre a mesma base (rev
2210). Se qualquer uma mergear antes do envio desta proposta, ela precisa
ser reconstruída sobre a nova base (2220 ou 2256) e o tamanho escapado
remedido — a margem já é curta (o `tasks.json` escapado da proposta dos
lotes 20–24 media 4.928.562 bytes; 10 filhos novos acrescentam ~15 KB).

## 8. O que fica para depois

- Executar a Onda A (10 filhos) com revisão independente por filho, no
  modelo dos lotes do T026. Depois, gerar a Onda B a partir dos censos.
- T023 (reconciliação — 0 filhos) e T022 (inventário canônico — 5/36.421)
  são pré-requisitos estruturais do T024; o T024 pode avançar com eles
  como unknowns explícitos, mas o aceite final do pai T024 depende deles
  de fato, como o aceite do T026 depende do T024/T025.
- T025 (9 ready + 1 rejected, aguardando terceiros), T020 (20
  `blocked_external`), pais T002–T060, descoberta complementar
  (os 458/1.147 viram filhos de resolução na Onda A, itens 6–7), e por fim
  a verificação V/L/C.
- Decisão de fila pendente (fora do T024): corrigir o
  `source_doc_sha256` do topo da fila (D2) e o erro de dependência do
  plano na linha 305 (D11).

## Arquivos

- Este relatório: `t024-reconciliation.md`
- Registro da base: `tasks_main_base.json` (rev 2210, SHA `c1c36dfa…`)
- Plano mestre (cópia): `master_plan_docs.md`
- Revisão de docs: `docs-review/docs-review.md` (+ 8 documentos brutos)
- Revisão de evidência: `evidence-review/evidence-review.md` (+ 7 brutos)
- Revisão de ferramentas: `tools-review/tools-review.md` (+ 16 brutos)
- Censos recontados: `events.jsonl` (458), `closure_candidates.jsonl` (1.147)
- Proposta de tarefas: `t024_proposed_tasks.json`
- Proposta de fila: `queue_proposal/tasks_new_t024.json` (+ resumo e manifesto)
