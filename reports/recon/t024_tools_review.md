# T024 — Reconciliação: revisão de diretórios, ferramentas e revisões T025

- **Repo:** `c1c3ru/avtrwolrdcraft`, branch `main`
- **Data da leitura:** 2026-12-13 (America/Fortaleza)
- **Método:** API de contents do GitHub (1 diretório por vez, com pausa) + `raw.githubusercontent.com` (cabeçalhos ≤ ~60 linhas das ferramentas; revisões na íntegra). Nada clonado, nada executado, nada lido em `~/workspace/avtrwolrdcraft`. Zero HTTP 429.
- **Arquivos brutos desta sonda:** neste mesmo diretório (`dir_*.json`, `hdr_*.py`, `t025_*.json`).

---

## A — Diretórios

**Resultado geral: nenhum arquivo ou subdiretório com `T024` no nome em nenhum dos 7 diretórios listados.**

### A.1 `out/recon/t025-generics-investigation/` — 5 arquivos, 10.811 bytes

| Nome | Tipo | Tamanho |
|---|---|---|
| `IsSceneAvailable.asm.txt` | file | 6.008 |
| `MPOwnership.Clear.asm.txt` | file | 2.634 |
| `registration-storage.asm.txt` | file | 856 |
| `registration.asm.txt` | file | 467 |
| `verification.json` | file | 846 |

Evidência estática da investigação de generics do T025 (bindings `HashSet<string>` de `IsSceneAvailable`, `Dictionary.Clear` de `MPOwnership`, tabelas de registro). Arquivos citados como fontes na revisão `t025_generics_review.json` (seção C.1).

### A.2 `out/recon/t026-generic-machines/` — 12 arquivos, 33.778 bytes

6 pares `.bin` + `.json`, um por endereço de máquina genérica:

| Endereço | `.bin` | `.json` |
|---|---|---|
| `272023c` | 124 | 5.256 |
| `2720408` | 132 | 5.736 |
| `27205fc` | 516 | 1.723 |
| `2723784` | 696 | 1.859 |
| `2723aac` | 812 | 1.996 |
| `287aa20` | 308 | 14.620 |

Saída do enumerador de alternativas genéricas (`tools/recon_t026_generic_machines.py`, seção B.7) para as 4 máquinas `MoveNext` nulas — 6 registros, não 4 (há mais de um registro por definição; o conteúdo dos JSONs não foi lido nesta sonda).

### A.3 `out/recon/t026-flow-census/` — 894 arquivos, 19.841.440 bytes (~18,9 MiB)

- 445 arquivos `.bin` + 449 arquivos `.json`, um por ID de máquina (`0200000d` … `0200181c`).
- 445 IDs com par `.bin`/`.json`; **4 JSONs sem `.bin` correspondente:** `020000e8`, `02000143`, `02000144`, `020013cf` (este último é o modelo de exclusão citado nos lotes 20–24 do T026).
- Nenhum `.bin` sem `.json`.
- Maiores JSONs: `02001403.json` (687.662), `020000dd.json` (666.228), `020013ed.json` (350.983).
- É o censo de fluxo das máquinas do T026 (449 máquinas reconciliadas). Não há entrada `T024`.

### A.4 `out/recon/t026-inventory/` — 6 arquivos, 3.966.110 bytes

| Nome | Tamanho | Observação |
|---|---|---|
| `child_specs.json` | 1.423.205 | specs dos filhos do T026 |
| `closure_candidates.jsonl` | 318.006 | candidatos a fechamento |
| `events.jsonl` | 454.159 | declarações de eventos (458 no censo do T026) |
| `historical_unmatched.jsonl` | 0 | vazio |
| `interface_decode_unknowns.jsonl` | 0 | vazio |
| `machines.jsonl` | 1.770.740 | inventário de máquinas |

Inventário do T026. Os dois `.jsonl` de 0 bytes indicam que não há resíduos pendentes nessas duas categorias.

### A.5 `out/recon/scene-unsubscribers/` — 6 arquivos, 68.572 bytes

| Nome | Tamanho |
|---|---|
| `20694d4.asm.txt` | 4.803 |
| `21e0738.asm.txt` | 3.955 |
| `2310ee4.asm.txt` | 25.486 |
| `PWC.BackgroundPlanetSoundHandler.OnDestroy.asm.txt` | 4.831 |
| `PWC.Level.LevelManager.OnDestroy.asm.txt` | 25.514 |
| `PWC.PersistentData.PersistentDataManager.OnDestroy.asm.txt` | 3.983 |

Desmontagens ligadas aos `OnDestroy` (cancelamento de inscrição em eventos de cena) dos mesmos 3 tipos cujos `Awake` fazem inscrição em `tools/recon_scene_subscribers.py` (seção B.6). Relevante ao T024 na medida em que inscrição/cancelamento de eventos de cena é parte do grafo de dependências que o T024 precisa reconciliar — mas nada aqui é específico do T024.

### A.6 `out/recon/tasks/T025/` (só nível de topo) — 3 subdiretórios

| Nome | Tipo |
|---|---|
| `DEVICE` | dir |
| `HANDLER` | dir |
| `METHOD` | dir |

### A.7 `out/recon/tasks/T026/` (só nível de topo) — 1 subdiretório

| Nome | Tipo |
|---|---|
| `STATE_MACHINE` | dir |

---

## B — Ferramentas (só cabeçalho, ~60 linhas; nada executado)

Convenção: "saída" só é afirmada quando visível nas primeiras ~60 linhas; caso contrário está marcado como **não estabelecido pelo cabeçalho**.

### B.1 `tools/recon_t031_dispatch.py` — 361 linhas, 21.395 bytes

- **O que faz:** resolve dispatches indiretos (`blr` / tail `br`) dentro do pipeline de drag begin/end e da seleção de prioridade de "hitbox" da drop-area. Re-deriva de forma independente cada acesso a campo e a slot de vtable que alimenta um `blr`/tail `br` a partir do global-metadata (tabela de registro `field_offsets` para campos de instância; `Il2CppMethodDefinition.slot` para métodos virtuais) e cruza com os bytes exatos de opcode observados em cada call site. Não confia em nenhum cache `.jsonl` pré-gerado para os fatos de slot/campo. Sem execução, sem decompilador.
- **Insumos:** par embarcado fixado por SHA — `out/recon/il2cpp/libil2cpp.so` (SHA `b63661fa…`, verificado em `load()`) + `out/recon/il2cpp/global-metadata.dat`; módulos internos `recon_il2cpp`, `recon_navigation` e `recon_t025_generics`.
- **Produz:** não estabelecido pelo cabeçalho (funções `load()`, `typedef_index()`, `field_offsets()` visíveis; destino de escrita fora das 60 linhas).
- **Relevância ao T024:** é a ferramenta de dispatch indireto mais completa do repo — o padrão de re-derivação independente (metadata, não cache) é reutilizável para os dispatches indiretos que o T024 precisa resolver; depende de `recon_t025_generics`.

### B.2 `tools/recon_t031_vtable.py` — 75 linhas, 3.502 bytes

- **O que faz:** resolve slots de vtable de classes IL2CPP para nomes de método, para os dispatches indiretos de drag/input do T031. Slot = `(offset − 0x138) // 16` (base da vtable em `Il2CppClass`, 16 bytes por `VirtualInvokeData {methodPtr; MethodInfo*}`); lê `Il2CppMethodDefinition.slot` direto do global-metadata, cobrindo todas as imagens (incl. `UnityEngine.UI.dll`), não só `Assembly-CSharp.dll`.
- **Insumos:** `--data` (diretório com `global-metadata.dat`; **padrão é um caminho absoluto local** `/home/deppi/avatarworld-re/out/recon/il2cpp`, não relativo ao repo); nomes de tipos como argumentos; `--images` (padrão `Assembly-CSharp.dll` + `UnityEngine.UI.dll`); `--slot` / `--offset` opcionais.
- **Produz:** listagem em stdout (slots por tipo).
- **Relevância ao T024:** resolver de vtable pronto e genérico por tipo; o caminho padrão absoluto é um ponto de fragilidade/portabilidade.

### B.3 `tools/il2cpp_vtable.py` — 57 linhas, 2.290 bytes (arquivo inteiro = cabeçalho)

- **O que faz:** resolve slots de vtable de um tipo IL2CPP (metadata v31) para nomes de método. Uso: `il2cpp_vtable.py <global-metadata.dat> <Namespace.Tipo> [slot ...]`; sem slots imprime a vtable inteira. Offset de chamada no assembly → slot: `(offset − 0x138) / 16`. Formatos v31 documentados no docstring (typeDefinition 88 bytes, methodDefinition 36 bytes, vtableMethods uint32 codificado). Validado em 2026-11-23: slots 0–3 de qualquer classe = `Equals`/`Finalize`/`GetHashCode`/`ToString`.
- **Insumos:** caminho de `global-metadata.dat` + nome do tipo (+ slots opcionais). Standalone, só `struct`/`sys`.
- **Produz:** stdout (`slot N (+0x...): Tipo.Metodo`).
- **Relevância ao T024:** ferramenta mínima e autocontida para resolver qualquer slot de vtable — útil imediato para o T024, sem dependências do repo.

### B.4 `tools/recon_t025_generics.py` — 269 linhas, 20.006 bytes

- **O que faz:** guarda ("guard") os bindings exatos `MethodRef`/`MethodSpec` de `IsSceneAvailable` no par embarcado. Investigação estreita v31/AArch64, sem execução. Layout de registro corroborado por fluxo de argumentos, limites de tabelas e joins de metadata; **nenhuma alegação de que a recuperação de tabelas reconstrói generics em runtime ou corpos de coleções.**
- **Insumos:** par embarcado via `recon_navigation`/`recon_il2cpp` (registros `CODE_REG 0x3f9a2d0`, `META_REG 0x40d10c0`); tabela `SPECS` fixada com os 3 bindings `HashSet<string>` (`.ctor`/`Add`/`Contains`, MethodDefs 91258/91278/91268, MethodSpecs 90082/90084/90086); tabela `REG_ANCHORS` de opcodes.
- **Produz:** não estabelecido pelo cabeçalho; a função `verify(elf, meta)` (tabelas de registro) é **reutilizada por outras ferramentas** (`recon_t031_dispatch.py`, `recon_t026_generic_machines.py`) — é a API de registro de generics do repo.
- **Relevância ao T024:** é a fundação de evidência de generics; qualquer trabalho de generics do T024 passa por `verify()` ou por seus resultados já revisados (seção C.1).

### B.5 `tools/recon_callback_probe.py` — 137 linhas, 7.842 bytes

- **O que faz:** evidência estática limitada ("bounded") para o closure de `LoadScene`; não executa o jogo. Prova a cadeia de decisão entre o caminho local e o caminho multiplayer de carregamento de cena: 5 guard sites (`TBZ`/`CBZ`), flag estática `MPManager.IsMultiplayerGame`, instância `MPManager.Instance` (offset `0x38`), chamada `IsHostAndOnlyPlayer`. Decisão: caminho multiplayer sse `sceneName != "Home" && considerMultiplayer && IsMultiplayerGame && !Instance.IsHostAndOnlyPlayer()`; senão `LoadSceneImplement(sceneName)`; instância nula levanta exceção.
- **Insumos:** ELF + metadata via `recon_navigation` (endereços em torno de `0x20734fc`–`0x2073788`).
- **Produz:** não estabelecido pelo cabeçalho (funções retornam dicts de evidência, ex. `multiplayer_guard()`; destino de escrita fora das 60 linhas).
- **Relevância ao T024:** prova o padrão "closure com guard + callback" que o T024 precisa classificar em escala (1.147 candidatos a closure no censo do T026, fora do escopo desta sonda); útil como modelo de evidência, não como ferramenta genérica — os endereços são fixos para `LoadScene`.

### B.6 `tools/recon_scene_subscribers.py` — 220 linhas, 15.250 bytes

- **O que faz:** guarda ("guard") 5 arestas estáticas de inscrição/handler de eventos de cena no par embarcado. Scan bruto de chamadores diretos é só descoberta de candidatos; as 5 arestas relatadas exigem também metadata `MethodDef`, joins de ponteiros codegen e opcodes explícitos de fluxo de argumentos. Sem execução, sem mudança de fila.
- **Insumos:** par embarcado via `recon_navigation`; tabela `SPECS` fixada com 5 arestas: `BackgroundPlanetSoundHandler.Awake → OnBeforeSceneLoadStage1`, `PersistentDataManager.Awake → OnBeforeSceneLoadStage2`, `LevelManager.Awake → OnBeforeSceneLoadStage2` e `→ OnBeforeSceneLoadStage3`, e uma 5ª (`SceneManager.activeSceneChanged`, cortada no limite das 60 linhas).
- **Produz:** não estabelecido pelo cabeçalho.
- **Relevância ao T024:** é a ferramenta que materializa o grafo inscrição/handler de eventos de cena; os `.asm.txt` de `scene-unsubscribers/` (A.5) são o lado `OnDestroy` do mesmo grafo. É o ponto de partida mais direto para reconciliar dependências de eventos no T024.

### B.7 `tools/recon_t026_generic_machines.py` — 105 linhas, 7.478 bytes

- **O que faz:** enumera alternativas genéricas registradas para 4 definições `MoveNext` nulas. Docstring: **"uma instanciação canônica / candidato a ponteiro não substitui o slot não-genérico nulo nem prova o contrato de instância/corpo em runtime solicitado."**
- **Insumos:** ELF + metadata; `recon_t025_generics.verify()` (tabelas de registro); `recon_t026_flow_census.flow`; `TARGETS` fixos — idx 2009 `<Enumerate>d__10`, 2936 `<ForEachTask>d__18\`1`, 2942 `<ForEachTaskNonLinear>d__19\`1`, 28842 `<WaitForObjects>d__6\`1`.
- **Produz:** lista de registros (identidade + `method_specs` + `class_instantiation`/`method_instantiation` + `registered_functions`, com `direct_method_pointer_still_unresolved=True`); destino de escrita não estabelecido pelo cabeçalho. Saída correspondente: `out/recon/t026-generic-machines/` (A.2).
- **Relevância ao T024:** é o modelo de como tratar máquinas genéricas nulas sem forçar conclusão — classificação `STATIC_registered_generic_alternative_not_runtime_selection`. Se o T024 tiver máquinas genéricas, este é o padrão a seguir.

### Resumo das ferramentas

| Ferramenta | Linhas | Papel | Insumo principal | Saída conhecida? |
|---|---|---|---|---|
| `recon_t031_dispatch.py` | 361 | dispatch indireto (drag/drop) | `out/recon/il2cpp/*` (SHA fixado) | não (cabeçalho) |
| `recon_t031_vtable.py` | 75 | slot vtable → método (por tipo) | `global-metadata.dat` | stdout |
| `il2cpp_vtable.py` | 57 | slot vtable → método (standalone) | `global-metadata.dat` + tipo | stdout |
| `recon_t025_generics.py` | 269 | guard de bindings `MethodRef`/`MethodSpec` | par embarcado + SPECS fixos | `verify()` reutilizada |
| `recon_callback_probe.py` | 137 | closure `LoadScene` (local × multiplayer) | ELF + metadata (ends. fixos) | não (cabeçalho) |
| `recon_scene_subscribers.py` | 220 | guard de 5 arestas inscrição/handler | par embarcado + SPECS fixos | não (cabeçalho) |
| `recon_t026_generic_machines.py` | 105 | alternativas genéricas p/ 4 `MoveNext` nulos | `verify()` + `flow_census` | registros (destino n/c) |

Dependências entre elas: `recon_t025_generics.verify()` é a base compartilhada (usada por B.1 e B.7); B.7 usa ainda `recon_t026_flow_census.flow`; B.2/B.3 são independentes entre si (B.3 é standalone, B.2 usa `recon_il2cpp`).

---

## C — Revisões T025 sobre generics

### C.1 `reports/recon/t025_generics_review.json` — 7.722 bytes, revisor `/root/t025_audit`, 2026-11-07

**Escopo:** revisão estática independente dos `MethodRefs`/joins de ponteiros canônicos solicitados de `HashSet`, duas instanciações solicitadas de `Dictionary.Clear`, e joins de campo/offset registrado de `MPManager`/`GameSceneManager`. Fontes: `tools/recon_t025_generics.py` (SHA `ff9be2f3…`, 20.006 bytes — idêntico ao lido em B.4), `tools/test_recon_t025_generics.py`, `reports/recon/t025_generic_bindings_investigation.json` e os 4 `.asm.txt` + `verification.json` de A.1.

**Conclusões (classificação `STATIC`, aceitas):**

1. Loader de argumentos de registro com `x0=0x3f9a2d0`, `x1` = relocação GOT para `0x40d10c0`, tail por `0x1b886e4` até `0x1bc67f0`, com preservação/armazenamento de argumentos; tabelas de registro com contagens/ponteiros limitados; nomes de módulos codegen conferem com as 96 imagens de metadata.
2. `MethodRef` tag 6 em cada callsite original decodifica para MethodSpecs 90082/90084/90086, MethodDefs 91258/91278/91268, `classInst` 320, sem instanciação de método — `HashSet\`1` `.ctor`/`Add`/`Contains` com argumento `System.String` solicitado (typecode `0e` + nome exato de TypeDef).
3. Os alvos de branch direto conferem com as entradas de ponteiros genéricos canônicos 28106/28113/28119, cujos MethodSpecs canônicos 31746/31753/31759 usam os mesmos MethodDefs e `classInst` 62 com `System.Object` — **o `MethodInfo` de string solicitado permanece separado da identidade de código nativo canônico de object**.
4. `Dictionary\`2.Clear`, MethodDef 48546, MethodSpecs 86334/86341 solicitando `GameObject`/`Int32` e `GameObject`/`Object`; chamadas diretas coincidem com ponteiros genéricos canônicos `Object`/`Int32` e `Object`/`Object`. Identidades e correlação de ponteiros aceitas; **efeitos de corpo não reconstruídos** (callsites `0x20d7eec`, `0x20d7f04`, `0x20d7f24`).
5. `MPManager` TypeDef 4173, campo local 17 — `<IsMultiplayerGame>k__BackingField`, offset registrado 0.
6. `GameSceneManager` TypeDef 3803, campo local 10 — `_availableSceneNames`, offset registrado 72 (`0x48`). O decodificador **não estabelece a identidade completa de tipo genérico de campo** só a partir dessa entrada de tipo de campo.

**Conclusão `UNKNOWN` (não provado):** nada disso prova resolução de `MethodInfo` em runtime, correção de compartilhamento de generics, corpos de coleções, efeitos, semântica de comparador de igualdade, exceções, comportamento de init ou semântica completa do chamador.

**Veredito:**

| Chave | Valor |
|---|---|
| `narrow_HashSet_identity_progress_supported` | true |
| `final_current_producer_review_complete` | true |
| `body_or_runtime_semantic_approval` | **false** |
| `queue_done_supported` | **false** |
| `field_offset_joins_supported` | true |
| `dictionary_identity_joins_supported` | true |

**Consumo permitido:** `Getter`/`LoadSceneImplement` podem citar as identidades exatas de método solicitadas, correlações de alvos nativos canônicos e offsets registrados brutos sob par/layout fixados. Manter como unknowns corpo, runtime, exceções e correção de generics compartilhados. **Não segue:** linha de código nativo direta de `HashSet<string>`, completude semântica de `Add`/`Contains`/`Clear`, nem alegação de `done`.

**Testes:** `python3 -m unittest discover -s tools -p test_recon_t025_generics.py -v` — 13 testes, 0 falhas, 2,335 s.

**Nota de processo:** o snapshot inicial da revisão mostra que a fonte mudou concorrentemente (SHA do produtor `2a413223…` ≠ final `ff9be2f3…`, 9 testes no snapshot inicial) e exigiu regeneração final e reconciliação de hashes — resolvido na versão final.

### C.2 `reports/recon/t025_scope_review_2026-11-07.json` — 16.184 bytes, revisor `/root/t025_audit`, 2026-11-07

**Classificação:** `STATIC_independent_scope_review_not_semantic_approval`. Auditoria somente-leitura do escopo do T025, fila viva, 5 condições de aceitação dos pilotos e evidência selecionada de getter/`LoadSceneImplement`. **Revisão da fila 28** (estado antigo; a fila atual está na revisão 2210+).

**Contagens medidas:** 36.421 registros de metadata Assembly-CSharp, 35.831 com `vaddr`, 35.831 `vaddr`s distintos; filhos vivos do T025: 5, concluídos: 0.

**Pai T025:** `pending`; dependências **T022, T023 e T024 todas `pending`**. Limite de escopo: registros de metadata são um inventário medido, **não prova de que cada registro exige um contrato de corpo implementado independentemente**; código abstrato/externo/genérico/compartilhado deve ser classificado explicitamente antes de definir o fechamento requerido.

**Pilotos (5, nenhum `done`):** `LoadPlayScene` (stale), `GetCurrentWorldSceneName` (pending), `LoadScene` (ready), `LoadSceneImplement` (leased), `ClickOnLevel` (pending). Aceitação idêntica para os 5: contrato limitado completo com bytes/ranges/CFG justificados, todos os efeitos observáveis e condições de callee, testes validados e revisão independente; **caminhos de corpo/indiretos relevantes não resolvidos impedem completude semântica**.

**Achados bloqueadores:**

| ID | Severidade | Assunto |
|---|---|---|
| `T025-REVIEW-001` | `blocking_acceptance` | `GetCurrentWorldSceneName`: `result.json` alega `method_body_fully_bounded=true`, mas `control-flow.json` diz que a janela candidata é limitada ao próximo início de metadata; corpo não-contíguo e extensões de exceção não provados. `RET` + próximo início são insuficientes. |
| `T025-REVIEW-002` | `blocking_parent_acceptance` | Só 5 pilotos; nenhuma reconciliação de inventário de métodos requeridos evidenciada; nenhum filho `done`; dependências do pai seguem pendentes. Exige classificar métodos originais requeridos e exceções compartilhado/genérico/externo, criar filhos rastreáveis, fechar dependências verdadeiras e reconciliar todos os filhos descobertos antes da revisão do pai. |
| `T025-REVIEW-003` | `blocking_getter_semantic_acceptance` | O contrato do getter retém explicitamente como não resolvidos os bindings genéricos `HashSet` (ctor/`Add`/`Contains`) de `IsSceneAvailable`, init em runtime e semântica de chamadas externas. Exige vincular os callees genéricos de disponibilidade e condições explícitas de biblioteca/runtime, ou mantê-los como dependências não resolvidas; não equiparar CFG local relativo-a-predicado com completude semântica total. |

**Candidatos prioritários:** `LoadSceneImplement` (janela `0x2072cc8`–`0x2072d84`, 188 bytes) e `GetCurrentWorldSceneName` (`0x2073238`–`0x207330c`, 212 bytes), cada um com 4 itens restantes (provar/limitar cobertura de corpo/CFG; fixar campo/layout e contratos de helpers/callees; init/exceções/término condicional; revisão semântica independente).

**Critérios de fechamento — piloto (7):** identidade nativa/metadata/método exata fixada e insumos revalidados; bytes/ranges e CFG completos e justificados, com janelas de inspeção limitadas claramente distinguidas de prova de corpo total; assinatura/ABI, argumentos/retorno, registradores e significados de campo/layout fundamentados na evidência original; todos os efeitos de memória, transições de estado, entradas inválidas, término e caminhos de exceção contabilizados ou explicitamente limitados por contratos externos aceitos; **todos os alvos indiretos/callback/genéricos relevantes resolvidos; caminhos semânticos desconhecidos requeridos impedem completude**; checks de mutação/contrato significativos + revisor independente; submissão e revisão só após aceitação técnica real (nomes de atores distintos não são revisão independente).

**Critérios de fechamento — pai (5):** universo requerido derivado do inventário reconciliado, incluindo métodos ausentes dos 5 pilotos iniciais; todos os métodos obrigatórios com filhos rastreáveis ou classificação compartilhado/externo justificada; **dependências T022/T023/T024 satisfazendo de fato sua própria aceitação**; todos os filhos descobertos aceitos independentemente e hashes atuais; relatórios agregados de cobertura com unknowns restantes honestos.

**Veredito:** `parent_completion_supported` **false**; `any_pilot_semantic_completion_approved` **false**; `bounded_static_progress_supported` true.

**Revisão do produtor de readiness (`tools/recon_t025_readiness.py`):** dois defeitos reproduzidos em fixtures e resolvidos no produtor revisado — `T025-READINESS-001` (índice lido uma vez, hash computado de leitura posterior: relatório podia atribuir dados antigos a hashes novos) e `T025-READINESS-002` (registro substituído antes da validação de estabilidade dos insumos). `can_close_t025` incondicionalmente `false`; 5 testes, 0 falhas. Lição de processo: capturar snapshots de bytes dos insumos uma vez, derivar parse + hash desses bytes, e só publicar depois de recomparar — relevante para qualquer ferramenta nova do T024.

**Limites da revisão:** sem execução de jogo/emulação, sem mutação de fila, sem rerun de produtor; nenhuma conclusão sobre paridade de runtime total ou todos os métodos do jogo segue das contagens; nem todos os opcodes dos 5 métodos foram inspecionados.

---

## Conclusão — o que existe de pronto para o T024 e o que falta

**Existe e está pronto para reutilizar:** (1) resolução de vtable em duas formas — `il2cpp_vtable.py` standalone e `recon_t031_vtable.py` (por tipo, todas as imagens), com a fórmula de slot `(offset − 0x138)//16` validada; (2) resolução de dispatch indireto com re-derivação independente a partir de metadata (`recon_t031_dispatch.py`, inclui `field_offsets` via tabela de registro); (3) a API de registro de generics `recon_t025_generics.verify()`, já usada por duas ferramentas, com seus bindings `HashSet`/`Dictionary` revisados independentemente e com a fronteira `STATIC` × `UNKNOWN` explicitada (C.1); (4) o padrão de tratamento de máquinas genéricas nulas sem forçar conclusão (`recon_t026_generic_machines.py` + `out/recon/t026-generic-machines/`, 6 registros); (5) o grafo de inscrição/handler de eventos de cena (`recon_scene_subscribers.py`, 5 arestas) com o lado `OnDestroy` em `out/recon/scene-unsubscribers/`; (6) o modelo de evidência de closure com guards (`recon_callback_probe.py`); (7) o censo de fluxo completo das 449 máquinas do T026 (`out/recon/t026-flow-census/`, 894 arquivos) e o inventário do T026 (`out/recon/t026-inventory/`, incl. `events.jsonl` e `closure_candidates.jsonl`); (8) os critérios de fechamento de piloto e de pai do T025 (C.2), que definem o padrão de aceitação que o T024 precisa satisfazer como dependência — inclusive a exigência de que alvos indiretos/callback/genéricos relevantes estejam resolvidos.

**Falta:** (1) **não existe nada com `T024` no nome** em nenhum dos 7 diretórios sondados, nem ferramenta específica do T024 — todo o ferramental é escopo T025/T026/T031 ou genérico; (2) **não existe reconciliação de escopo/inventário do T024** — a revisão de 2026-11-07 registra T024 `pending` como dependência do T025, sem universo requerido definido, sem filhos e sem classificação compartilhado/genérico/externo; (3) **semântica de generics em runtime permanece `UNKNOWN`**: sem prova de resolução de `MethodInfo` em runtime, de correção de compartilhamento de generics, de corpos de coleções ou de efeitos — só identidades estáticas e correlações de ponteiros canônicos; (4) **destinos de saída não estabelecidos pelo cabeçalho** em 4 das 7 ferramentas (`recon_t031_dispatch.py`, `recon_t025_generics.py`, `recon_callback_probe.py`, `recon_scene_subscribers.py`) — é preciso ler o corpo (ou `--help`) para mapear onde cada uma escreve antes de encadear qualquer pipeline do T024; (5) **fragilidades de caminho**: `recon_t031_vtable.py` tem como padrão um caminho absoluto local (`/home/deppi/avatarworld-re/...`), e os insumos de todas as ferramentas (`out/recon/il2cpp/libil2cpp.so` + `global-metadata.dat`, e `metadata_methods.jsonl` como bloqueador conhecido do T026) **não foram verificados nesta sonda** — a presença e os SHAs desses insumos no `main` atual precisam ser confirmados antes de qualquer execução futura; (6) o censo de fluxo cobre as máquinas do T026, mas **não há censo equivalente mapeado para o escopo do T024** — definir esse universo é o primeiro passo da reconciliação.
