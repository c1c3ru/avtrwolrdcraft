# Revisão dos documentos de evidência herdada — escopo do T024

**Repositório:** `c1c3ru/avtrwolrdcraft` (público), branch `main`, via `raw.githubusercontent.com`.
**Data da revisão:** 2026-12-13. Método: um arquivo por vez, sequencial, com pausa; sem clone do repo; sem leitura/execução de `~/workspace/avtrwolrdcraft`.
**Par de bytes de referência recorrente nos docs:** `libil2cpp.so` sha256 `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728`;
`global-metadata.dat` v31, sha256 `1ea14cf5829d5c31e5e967b1608b5701020ab0d24bd4ab69d9f1e2b243467bc6`.

---

## 1. RECON_GENERIC_USAGES_2026-11-23.md

- **Caminho no repo:** `docs/RECON_GENERIC_USAGES_2026-11-23.md`
- **Tamanho:** 2.235 bytes (conferido com o download; sha256 `3312a9316e788415…` — 16 primeiros dígitos)
- **Insumos declarados:** `libil2cpp.so` sha256 `b63661fa60c2…` + `global-metadata.dat` v31; ferramenta `tools/il2cpp_method_usage.py`.
- **O que afirma (escopo T024 — generic sharing / RGCTX / MethodRef):**
  - Cadeia de decodificação provada: slot GOT lido pelo código (`adrp/ldr`) → variável em `.data` (via RELATIVE) com valor codificado: bits 29–31 = tipo (6 = MethodRef), índice = `(valor & 0x1FFFFFFF) >> 1` → `MetadataRegistration.methodSpecs[i]` (`{methodDef, classInst, methodInst}`; registro em `0x40d10c0`, `methodSpecs` ×97.827, `genericInsts` ×9.494) → `genericInsts[j]` → `Il2CppType` (CLASS `0x12`, `data` = typeDefIdx).
  - **5 chamadas genéricas provadas** (eram inferência por assinatura; agora provadas):
    - GOT `0x41aceb8`, `0x24f0700` em `DestroyCurrentItems` → `Component.GetComponent<LevelItem>()`
    - GOT `0x41ba5d0`, `0x24f1424` em `DestroyLevelItem` → `Component.GetComponentsInChildren<LevelItem>(bool)`
    - GOT `0x41b6bc0`, `0x24f17fc` no laço → `Component.TryGetComponent<PDSceneObject>(out)`
    - GOT `0x41b8ad8`, `0x24f17fc` após o laço → `Component.TryGetComponent<LevelCAHandlerBase>(out)`
    - GOT `0x41d6210`, `0x24f0dbc` após o laço → `Component.GetComponentInParent<ICATarget>()`
  - Tipos provados: `PWC.Level.ContextualAnimation.LevelCAHandlerBase` (typeDef 6253), `PWC.Level.ContextualAnimation.ICATarget` (6281), `PWC.PersistentData.PDSceneObject` (4923), `PWC.Level.LevelItem` (5880).
  - Correção ao pseudo-código de `DestroyLevelItem`: após o laço, `GetComponentInParent<ICATarget>()` (era "GetComponent<Y>", errado); se o item tem handler de animação contextual e algum ancestral (ou ele mesmo) é `ICATarget`, os handlers de CA são removidos do alvo e o jogo é atualizado.
  - Estado de T025/HANDLER/000032a8: U1–U4, nomes dos virtuais e tipos genéricos: **fechados (estático)**.
- **Limites explícitos:**
  - Resta a **revisão independente e validação dinâmica (não feita)**.
  - Fila não alterada por esta investigação.
  - Escopo restrito a 5 call sites em 2 métodos (`DestroyCurrentItems` / `DestroyLevelItem`); nada sobre o conjunto global de usos genéricos.

---

## 2. RECON_LEVELITEM_VTABLE_2026-11-23.md

- **Caminho no repo:** `docs/RECON_LEVELITEM_VTABLE_2026-11-23.md`
- **Tamanho:** 1.740 bytes (conferido com o download; sha256 `05774736e6616616…`)
- **Insumos declarados:** `global-metadata.dat` v31 + `tools/il2cpp_vtable.py`. Fórmula de slot = `(offset − 0x138) / 16` (vtable de `Il2CppClass` em `+0x138`, 16 bytes por entrada).
- **O que afirma (escopo T024 — vtables / dispatch virtual):**
  - Resolve os **3 despachos virtuais** de `PWC.Level.LevelUtils.DestroyLevelItem` (T025/HANDLER/000032a8), na vtable de `PWC.Level.LevelItem` (typeIdx 5880, `vtable_count` 103):
    - offset `+0x738`, slot 96 → `LevelItem.OnBeforeDestroyWhileInGameplay()` (antes de marcar `tag="Destroyed"`, por item)
    - offset `+0x748`, slot 97 → `LevelItem.AddToCustomRestoreDataBeforeDestroyWhileInGameplay()` (quando o guid não tem dono de cena padrão nem é rastreado pelo inventário)
    - offset `+0x508`, slot 61 → `LevelItem.DetachFromParentIfExists(bool callDetachEvent)` com `true` (dentro do laço só quando `child == levelItem`, e de novo depois do laço antes do `Destroy`)
  - Validação: slots 0–3 da mesma vtable saem `Object.Equals/Finalize/GetHashCode/ToString`, a ordem exata da vtable de `System.Object`; vizinhos coerentes: slot 60 `CacheLevelItemsUnderSelfForNotifyEvents`, 62 `OnBeforeDetachFromParent`, 98 `OnBeforeDestroyDueToItemsCountClamp`.
  - Codificação de `vtableMethods` (v31): `valor >> 29 == 3` (MethodDef), índice = `(valor & 0x1FFFFFFF) >> 1`; sem o `>> 1` os nomes saem sem sentido.
  - Correção de formato: `MethodDefinition` = 36 bytes (o `32` anotado antes estava errado; só afeta ferramentas, não os docs anteriores).
  - Efeito: fecha os nomes dos virtuais (tipos dos genéricos fechados em `RECON_GENERIC_USAGES`); ver `REVIEW_INDEPENDENT_RE_2026-11-23.md`.
- **Limites explícitos:**
  - Escopo restrito a **uma única classe** (`LevelItem`, 3 slots) dentro de **um único método** (`DestroyLevelItem`); nada sobre outras vtables, interfaces ou o conjunto global de despachos virtuais.
  - É evidência estática; nenhuma validação em runtime é citada neste documento.

---

## 3. RECON_CALLBACK_2026-11-03.md

- **Caminho no repo:** `docs/RECON_CALLBACK_2026-11-03.md`
- **Tamanho:** 4.201 bytes (conferido com o download; sha256 `7f49d429b292ae27…`)
- **Insumos declarados:** checkout fast-forward `b3bd9a3` → `33d592e`; índices reconstruídos (`out/recon/il2cpp`), hashes já documentados do binário e metadata; ferramentas `tools/recon_il2cpp.py`, `tools/recon_navigation.py`, `tools/recon_callback_probe.py`; LLVM objdump do NDK do Unity 6000.6.6f1.
- **O que afirma (escopo T024 — callback / delegate):**
  - Nova evidência estática sobre `<LoadScene>b__0`, token `0x0600570f`, VA `0x2073488`, offset `0x206f488`. Janela delimitada pelo próximo método metadata em `0x207378c`.
  - **73 testes existentes passaram; depois, os 2 testes novos do callback passaram**, incluindo rejeição de índice adulterado para o callee local. São verificações **estáticas, não execução do original**.
  - `0x20734f8`: chamada confirmada a `System.String.op_Inequality`; segundo argumento vem do literal **Home**, recuperado pelo GOT `0x41b0f60` e metadata usage.
  - Caminho local: `this+0x18` (`considerMultiplayer` na declaração Cpp2IL) com CBZ; lê `this+0x10` (`sceneName`) e chama `GameSceneManager.LoadSceneImplement` em `0x2073590`, retornando em `0x20735a8`.
  - Há outro guard em um campo estático **ainda sem identidade semântica fechada**; `MPManager.IsHostAndOnlyPlayer` chamado em `0x2073570`.
  - Caminho multiplayer: chamadas confirmadas a `Guid.NewGuid`, `Guid.ToString`, `MPManager.IsHost`, construtor de `MPData_SceneChangeRequest`, `GetActiveSceneId`, `SendWaitForPlayerForSceneChangeRequest` ou `TrySendEvent`, `DestroyAllGameObjectsInLoadedScenes`, `GetPlayerUID` e `ClearPlayerFromScenes`.
  - Em `0x2073654..0x207365c` e `0x20736c4..0x20736cc`, o código usa `mp_nextSceneId` (`this+0x20`) se não nulo, senão `sceneName`. String vazia não equivale a nulo nesse teste.
  - A fila permaneceu na revisão 16 (3 done, 444 pending); **nenhuma tarefa foi promovida** por esta investigação.
- **Limites explícitos:**
  - "Isso reduz a lacuna do callback; **não fecha genéricos de IsSceneAvailable, destino virtual do fade, efeitos dos helpers, exceções, subscritores ou ciclo completo de loading**."
  - O limite da janela "não comprova corpo/CFG completo".
  - Não houve envio de eventos multiplayer, alteração do cliente nem **revisão independente deste lote**.
  - Aparelho: cliente `com.c1c3ru.avatarworldoffline` abre e mostra a Home, mas "a captura não valida o checkout atualizado: ainda falta ligar fonte, build e assinatura ao APK do aparelho".
  - Próximo passo declarado: integrar este callback ao contrato guardado de navegação, fechar o guard estático e a ligação do delegate, depois investigar os callees genéricos/dispatch virtual pendentes.

---

## 4. RECON_STAGE_DELEGATE_INVOKE.md

- **Caminho no repo:** `docs/RECON_STAGE_DELEGATE_INVOKE.md`
- **Tamanho:** 5.494 bytes (conferido com o download; sha256 `0af6bab0cb2ce6e7…`)
- **Insumos declarados:** `tools/recon_stage_dispatch.py` (relatório em `reports/recon/stage_dispatch.json`); testes `test_recon_stage_dispatch.py` (8 testes); mesmos SHAs native/metadata do par já fixado em `recon_navigation.py` (`b63661fa…`/`1ea14cf5…`).
- **O que afirma (escopo T024 — delegates / invokers / dispatch indireto):**
  - **Candidato estático, não validado em runtime.** Fecha o unknown `T025/complete_body_and_cfg` ("3 Stage1-3 delegate targets … inferred from position, not decoded from a vtable or delegate target") até o ponto estaticamente alcançável.
  - Os três `BLR x9` em `0x2072b70` / `0x2072ba0` / `0x2072bd0` agora têm as instruções anteriores e o mecanismo de despacho **totalmente decodificados**. Para Stage*N* ∈ {1,2,3}, com offset de campo `0x0`/`0x8`/`0x10`:
    - `ldr x0, [x23]` (recarrega o ponteiro cacheado do GameSceneManager)
    - `ldr x8, [x0, #0xb8]` (ponteiro dos campos estáticos)
    - `ldr x8, [x8, #offset]` (campo do evento `OnBeforeSceneLoadStage{N}Action` → objeto delegate ou null)
    - `cbz x8, <resume>` (evento vazio → pula a chamada)
    - `ldr x9, [x8, #0x18]`; `ldr x0, [x8, #0x40]`; `ldr x1, [x8, #0x28]`; `blr x9`
  - Provado estaticamente (4 pontos): (1) o guard de null reproduz exatamente "invocar só se o evento tiver assinante" — delegate C# vazio é `null`; (2) o despacho é sempre indireto através de um campo da instância do delegate (offset `+0x18`), nunca um branch direto a um handler fixo; (3) os dois primeiros argumentos inteiros da ABI AArch64 (`x0`, `x1`) vêm de outros dois campos fixos do mesmo objeto delegate (`+0x40`, `+0x28`); (4) os três estágios usam a **mesma sequência de 4 instruções**, e essa sequência exata ocorre **467 vezes** nos segmentos executáveis de todo o `.so` — em classes não relacionadas (`UnityEngine.UIElements.Panel`, `UnityEngine.UIElements.DragAndDropUtility`, `WebSocketSharp.WebSocket.releaseServerResources`, closures `<>c__DisplayClass*`). Evidência corroborante forte de que é o idioma genérico do IL2CPP para invocar diretamente um delegate de 0 argumentos/retorno void quando a instância já está em mãos.
  - **Por que isso NÃO é "o alvo do handler":** o `x9` carregado não é o endereço de `BackgroundPlanetSoundHandler.OnBeforeSceneLoadStage1` nem de qualquer handler nomeado — é lido do offset `+0x18` do **objeto delegate em si**, resolvido em runtime quando o delegate foi construído (pelos `add_OnBeforeSceneLoadStage*Action` já documentados). Byte estático nenhum em `LoadScene` pode revelar esse valor. O mesmo código precisa funcionar tanto para zero quanto para N assinantes (Stage2 tem dois: `PersistentDataManager` e `LevelManager`).
- **Limites explícitos:**
  - Rotular `+0x18` como `invoke_impl`, `+0x40` como `m_target` e `+0x28` como `method` segue a forma pública conhecida do ABI `Il2CppDelegate`, mas **não foi confirmado** contra o header exato desta build de IL2CPP/Unity — só os offsets, registradores e papéis de argumento são fatos binários verificados.
  - Qual(is) handler(s) de fato executam através desse `blr`, e em que ordem para os dois assinantes do Stage2, é propriedade do objeto delegate construído pelos `add_*` — não algo que estes três pontos de chamada fixem por si.
  - **Reflexão, delegates reconstruídos dinamicamente ou qualquer coisa fora do padrão Action single/multicast já descrito não são descartados.**
  - **Nenhuma observação em runtime/aparelho foi feita.** Nenhum alvo REA ativo, nenhuma execução do jogo, nenhuma alteração de fila.

---

## 5. RECON_SCENE_SUBSCRIBERS.md

- **Caminho no repo:** `docs/RECON_SCENE_SUBSCRIBERS.md`
- **Tamanho:** 9.400 bytes (conferido com o download; sha256 `adea833605d6f8b1…`)
- **Insumos declarados:** native SHA-256 `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728`; metadata SHA-256 `1ea14cf5829d5c31e5e967b1608b5701020ab0d24bd4ab69d9f1e2b243467bc6`; índice reutilizado `out/recon/il2cpp/metadata_methods.jsonl`; produtor `tools/recon_scene_subscribers.py`; relatório `reports/recon/scene_subscribers.json`; LLVM objdump do NDK do Unity. **9 testes passaram**, sem skipped, em 9,798 s.
- **O que afirma (escopo T024 — registro de eventos / assinantes):**
  - **5 ligações positivas entre registro e handler** verificadas nos bytes do par IL2CPP conhecido. Quatro ligam componentes aos estágios de `GameSceneManager`; a quinta confirma que seu construtor estático registra `OnActiveSceneChanged` no evento Unity `SceneManager.activeSceneChanged`.
  - Tabela (registrador → evento → handler/token/VA → instrução de registro):
    - `BackgroundPlanetSoundHandler.Awake` (`0x060055ff`) → Stage1 → `OnBeforeSceneLoadStage1` (`0x06005601`, VA `0x2069448`); registro em `0x2069294`: `BL 0x20692dc`
    - `PersistentDataManager.Awake` (`0x06006e3e`) → Stage2 → `OnBeforeSceneLoadStage2` (`0x06006e44`, VA `0x21e09b0`); registro em `0x21e0734`: `B 0x2071fec`
    - `LevelManager.Awake` (`0x0600848e`) → Stage2 → `OnBeforeSceneLoadStage2` (`0x0600849c`, VA `0x2313e64`); registro em `0x2310d64`: `BL 0x2071fec`
    - `LevelManager.Awake` (`0x0600848e`) → Stage3 → `OnBeforeSceneLoadStage3` (`0x0600849d`, VA `0x2313e70`); registro em `0x2310d8c`: `BL 0x20721a4`
    - `GameSceneManager..cctor` (`0x060056fa`) → Unity `activeSceneChanged` → `OnActiveSceneChanged` (`0x060056fc`, VA `0x2072644`); registro em `0x2072568`: `B 0x3cdc02c`
  - Destinos dos registros conferidos contra metadata e tabela codegen: Stage1 add `add_OnBeforeSceneLoadStage1Action` (`0x060056f0`, VA `0x20692dc`); Stage2 add (`0x060056f2`, VA `0x2071fec`); Stage3 add (`0x060056f4`, VA `0x20721a4`); Unity add `SceneManager.add_activeSceneChanged` (imagem `UnityEngine.CoreModule.dll`, `0x060009c6`, VA `0x3cdc02c`).
  - Identificação do handler por GOT/usage codificado MethodDef (5 slots GOT: `0x41c8240`, `0x41d2938`, `0x41d9aa8`, `0x41d9ab0`, `0x41c85a8`; MethodDefs 22016, 28227, 33947, 33948, 22267).
  - Os 4 registros de estágio constroem `System.Action` pelo VA `0x32cd13c`, confirmado como `.ctor`, token `0x06000379`, imagem `mscorlib.dll`. O registro Unity usa o helper `0x305a558`; **sua identidade metadata genérica não foi recuperada**.
  - **Resultado permitido:** sob execução normal que alcance esses pontos, o delegate construído com o MethodDef indicado é passado ao add identificado.
  - Busca delimitada: scan dos encodings `B`/`BL` nos segmentos LOAD executáveis encontrou **13 candidatos diretos** para os três adds de estágio: 8 Stage1, 3 Stage2, 2 Stage3. **4 desses 13** tiveram o encadeamento registro→handler validado nesta rodada; os **9 demais** são pistas sem expansão aqui.
  - **Continuação — remoção:** a rodada seguinte confirmou **4 pares estáticos `Awake` → `OnDestroy`**, com o mesmo alvo `this` e MethodDef, para os quatro registros de estágio (detalhes em `RECON_SCENE_LIFETIME_2026-11-07.md`).
  - **Continuação — os 9 candidatos restantes:** em 2026-11-08, o follow-up filho T025 expandiu os 9: com os 4 edges Stage anteriores, os **13 candidatos B/BL têm edges positivos estáticos**. Os 9 novos sites cobrem `LevelDigHoleArea`, `LevelSpawnOnLevelPostInit`, `LevelSlideSwitcherHandler`, `LevelLockerSpawnOnPostInit`, `AvatarSpeechUIMenu`, `LevelKillArea`, `LevelScreenshotManager`, `LevelNewAvatarManager` e `LevelMakerSwitcher`. Testes de expansão (3), dispatch (4) e remoção (5) passaram nesta retomada.
- **Limites explícitos:**
  - **Ainda não observado:** inscrição efetiva no aparelho, posterior execução do handler, efeitos internos, duração da inscrição ou desinscrição.
  - A busca **não enumera chamadas indiretas, delegates criados em outro lugar, reflexão, carregamento dinâmico ou todos os assinantes. Não autoriza concluir ausência de outros registros.**
  - A ordem Stage1→Stage2→Stage3 já apontada no contrato do emissor **não estabelece a ordem de execução entre múltiplas instâncias/assinantes de um mesmo evento**.
  - Não foi feita análise nova dos `OnDestroy` para provar os pares remove nesta primeira rodada (a continuação acima cobre isso estaticamente); "execução Unity, remoção efetiva e lifetime do registro estático Unity seguem abertos".
  - Quatro janelas inspecionadas (três Awakes e o `.cctor`): limites no próximo início metadata e hashes no relatório; "isso não prova corpo inteiro, CFG completo, regiões não contíguas ou exceções. Os efeitos dos próprios handlers também ficam fora do recorte."
  - Os 13 são apenas os candidatos diretos `B/BL` do scan: "não provam grafo global completo, execução, ordem de invocation lists, lifetime ou efeitos dos callbacks. Indiretos, reflection, carregamento dinâmico, exceções e corpos completos seguem abertos."
  - O follow-up associa provisoriamente os três dispatches em `LoadScene` aos campos Stage1/2/3 pelos offsets `0`, `8` e `0x10`; a checagem `stage_dispatch_review.json` registra que o TypeInfo observado aponta ao tipo nested `<>c__DisplayClass28_0`, então **a identidade da base estática precisa de reconciliação antes de tratar o vínculo como incondicional**.
  - Esta rodada não executou o jogo, não usou o alvo REA ativo, não alterou cliente/fila e não promoveu tarefa a concluída.

---

## 6. RECON_DISCOVERY_CHILDREN.md

- **Caminho no repo:** `docs/RECON_DISCOVERY_CHILDREN.md`
- **Tamanho:** 9.734 bytes (conferido com o download; sha256 `1db3dff63cb5532f…`)
- **Insumos declarados:** 8 entradas lidas e vinculadas por SHA-256 no manifesto `reports/recon/discovery_children.json`: `reports/recon/baseline.json`; `reports/recon/dump_coverage.json`; `out/navigation-map/scenes.json`; `reports/recon/il2cpp_bootstrap.json`; `out/recon/il2cpp/assembly_csharp_methods.jsonl`; `assets/base.apk`; `out/recon/il2cpp/libil2cpp.so`; `out/recon/il2cpp/global-metadata.dat`. Par IL2CPP: native `b63661fa…`, metadata `1ea14cf5…`. Gerador `tools/recon_children.py`; testes `test_recon_children.py` (**17 testes passaram**).
- **O que afirma (relevante ao T024 — estrutura da fila / dependências; o documento em si não é sobre dispatch):**
  - Expansão inicial de T010 do plano mestre: **387 filhos de planejamento** gerados, todos `pending`, maturidade herdada `partial`, sem dono/lease/evidência/revisão:
    - T020: 126 (uma correção de decodificação por classe MB com erro)
    - T015: 254 (uma varredura por ocorrência de cena em BuildSettings)
    - T021: 1 (revisão estreita da identidade do par native/metadata)
    - T022: 1 (revisão estreita dos cinco joins token/owner/endereço do piloto)
    - T025: 5 (recuperação de corpo/contrato dos cinco métodos de navegação)
  - Conserva as **126 classes e os 2.813 objetos com erro declarado** (maiores: SkeletonAnimation 226, várias classes de telefone 225 cada, LevelSimpleToggleableSpine 208). O número original de falhas é preservado como limite inicial do recorte; o worker não pode apagar falhas do denominador.
  - Pré-requisitos estreitos do piloto IL2CPP (cadeia): T001 (baseline) → T021/PAIR → T022/PILOT_INDEX → cinco filhos T025/METHOD. O filho de índice cobre **somente cinco tokens/owners/RIDs/relocations/endereços**; sua revisão não conclui T021/T022 inteiros e não certifica semântica.
  - Cinco métodos escolhidos (token / VA de link já mapeado): `Game.Home.HomePlayButton.LoadPlayScene` (`0x060054ef` / `0x2057fa8`); `PWC.GameSceneManager.GetCurrentWorldSceneName` (`0x06005708` / `0x2073238`); `PWC.GameSceneManager.LoadScene` (`0x060056fe` / `0x20728d4`); `PWC.GameSceneManager.LoadSceneImplement` (`0x060056ff` / `0x2072cc8`); `PWC.World.Buildings.WorldBuilding.ClickOnLevel` (`0x06006081` / `0x2108e90`).
  - O índice de **36.421 métodos** é lido por streaming, mas somente esses cinco produzem tarefas de recuperação nesta expansão.
  - Importação real verificada **somente em cópia temporária da fila**: 447 tarefas totais, 387 filhos, todos `pending`, referências e grafo aceitos (38,632 s).
- **Limites explícitos:**
  - "Ela transforma evidência e lacunas em pacotes de trabalho distribuíveis; **não executa os 387 pacotes, não recupera automaticamente sua lógica e não altera a fila viva**."
  - "O fato de existirem dumps, ponteiros ou nomes de cenas não os torna `done`, `ready` nem semanticamente equivalentes."
  - "Isso vincula as tarefas aos bytes certos; **não substitui a revisão das registrations, genéricos, corpos, CFG ou comportamento**."
  - "Os estados originais de corpo/semântica desconhecidos permanecem na especificação. Janelas de assembly já disponíveis podem ser reaproveitadas após verificar input/perfil; tamanho da janela e próximo ponteiro **não provam extensão completa do corpo. Chamadas indiretas, exceções, estado e efeitos relevantes ainda precisam de análise**."
  - "Gerar ou importar tarefas não executa a varredura nem recupera a lógica. Os marcos V/L/C permanecem abertos."
  - **Nada neste documento prova qualquer fato sobre vtables, delegates, reflexão ou callbacks** — é um manifesto de planejamento; a única menção de escopo relevante é que a revisão de registrations/genéricos/corpos/CFG/comportamento ainda é devida.

---

## 7. RECON_IL2CPP_USAGE_TABLE_2026-11-24.md

- **Caminho no repo:** `docs/RECON_IL2CPP_USAGE_TABLE_2026-11-24.md`
- **Tamanho:** 6.643 bytes (conferido com o download; sha256 `0cec2fe7a1e5c478…`)
- **Insumos declarados:** `libil2cpp.so` sha256 `b63661fa60c2…`; ferramenta `tools/recon_usage_table.py` (reproduz tudo) e `tools/recon_usage_impact.py`; continuação do T025 (despacho indireto de `HomePlayButton.LoadPlayScene` em `0x2058174`).
- **O que afirma (escopo T024 — metadata usage / RGCTX / interfaces não resolvidas):**
  - Mecanismo de resolução de referência de metadata (lido, `0x1b561d0`): código carrega `ldr xN, [slot_da_.got]` e obtém endereço **A** na `.data`; antes de usar chama `InitializeRuntimeMetadata(A)` (`0x1b886e8` → `0x1bc8270` → `0x1b561d0`), que lê `*A`: **bit0 == 0** = ponteiro já resolvido; **bit0 == 1** = token, `tag = (v >> 29) & 7`, `indice = (v >> 1) & 0x0FFFFFFF`. Tags vistas no binário: 1 = tipo/classe, 3 = método (MethodDef), 4 = campo (via `fieldRefs`), 5 = string literal, 6 = MethodRef (genérico). Depois da resolução, o runtime grava o ponteiro em `*A`.
  - **O achado:** das **66.844** entradas da `.data` apontadas pela `.got`: 6.946 tag 1, 14.344 tag 3, 646 tag 4, 22.095 tag 5, 16.417 tag 6, 4 tag 7, 2 zero, e **6.390 que não são token**. Essas 6.390 formam **um único bloco contíguo**: `0x42e55f8`..`0x42f1da0`. Não é zero nem token de 32 bits: 64 bits cheios, todas as metades baixas distintas, metades altas com só **1.407** valores distintos (cada um repetido de 3 a 7 vezes), bit0=1 em 48% das entradas; `zlib` comprime a 0,58 (aleatório puro daria ~1,0) e as 16 bytes consecutivos nunca se repetem. Há estrutura, mas não é um token de IL2CPP e não decodifica pela regra acima. XOR/soma/rotação simples entre as duas metades não produz tokens (taxa ~37%, igual ao acaso).
  - Os dois slots do despacho do `HomePlayButton` (`0x41c7a98` → `0x42eb4d8` e `0x41aeea8` → `0x42f08b0`) caem nesse bloco: **por isso a interface alvo e o campo do singleton não decodificam**. Idem o slot da própria classe `HolidayGameModeButton` (`0x42f1a68`) e outros "type"/"method" sem anotação em vários `.asm` desta série.
  - Layout da tabela: os alvos da `.got` na `.data` formam **uma região contígua única** (`0x42e55f8`..`0x4367ec0`, 66.842 entradas), agrupada por tipo de uso, nesta ordem: `[6.390 não-token]` → `[6.946 tag 1]` → `[tag 6 e tag 3 em trechos alternados]` → `[tag 4, 646]` → `[22.095 tag 5, strings]`. O bloco é o **primeiro grupo da tabela**.
  - Inferência pelo uso (só 3 usos vistos): os slots do bloco são tratados como `Il2CppClass*` (classe do próprio tipo, classe de array de `LevelWorldType` via `SzArrayNew(classe, 4)`, interface procurada na tabela de offsets de interface do `HomePlayButton`). Sugere que o grupo guarda referências de classe que precisam de montagem em tempo de execução (tipo próprio, arrays, instâncias genéricas). **Não confirmado: só vi 3 usos.**
  - **Quantos métodos usam o bloco (medido, `tools/recon_usage_impact.py`):** de 35.831 métodos de Assembly-CSharp com endereço: **9.364 (26,1%)** têm pelo menos um uso do bloco; **3.089 de 4.715 tipos** têm algum método afetado. Entre os tipos citados: `HomePlayButton` (6 métodos), `HolidayGameModeButton` (7), `ClothesDropUtils` (5), `GameSceneManager` (22), `WorldBuilding` (13); `ClothesDropDataMap` não tem nenhum. Em quase todo método afetado só a **referência de classe/instância** fica sem nome; o corpo continua legível.
  - Versão conferida em 2026-11-24: original **Unity 2022.3.70f1** (string na `libil2cpp.so`) e **`global-metadata.dat` versão 31** (o cliente reimplementado usa Unity 6000.6.6f1; não tem relação com o original). O despachante `0x1b561d0` bate com o esquema de tokens do IL2CPP 2022.3; tabela de saltos das tags em `0xec3eec` (tag 1 → classe; tag 2 → `registration->types[idx]`; tags 3 e 6 → mesmo tratador `0x1b56430`; tag 4 → `FieldInfo` via `fieldRefs`; tag 5 → string literal com cache; tag 7 → tratador próprio `0x1b562f8`, 4 entradas). **Portanto a versão não explica o bloco: a decodificação está correta e as 6.390 entradas continuam sem ser token.**
  - Nenhuma das 24 funções de `.init_array` referencia esse bloco (olhei só as primeiras ~600 bytes de cada), então não achei um decodificador dentro da `libil2cpp.so`.
- **Limites explícitos:**
  - "**O que NAO sei:** Se o bloco é **cifrado/ofuscado** (por exemplo por proteção do app, como o PairIP já documentado) e reescrito antes do uso, ou se é outra estrutura. Os dados só mostram que não é token."
  - "Quantos métodos usam entradas do bloco. Não varri os 36 mil métodos." (parcialmente superado pela medição posterior no mesmo doc: 9.364/35.831 — ver nota de medição abaixo.)
  - "Não tentei quebrar a transformação: sem texto claro conhecido para esse bloco não há como validar uma hipótese."
  - "Métodos cujo corpo depende dessas entradas (classe do próprio tipo, interfaces, campos estáticos) ficam com tipos/classes **não resolvidos** estaticamente; só os de tag 1/3/4/5/6 fora do bloco resolvem. O despacho do `HomePlayButton` continua **inferido** (slot 0 de uma interface de dicionário), agora com a causa documentada. Resolver exige olhar o runtime (dump de memória após a inicialização) ou achar a rotina que escreve o bloco."
  - **Nota de medição:** a primeira execução contou o dobro (71.662 / 18.728) por ler `assembly_csharp_methods.jsonl` e `metadata_methods.jsonl`, que repetem os métodos; os números acima são os valores **sem repetição por endereço**, obtidos deduplicando o JSON. O script já foi corrigido, mas **não foi reexecutado por inteiro** (a varredura leva ~25 min); só testei a versão corrigida com `--limit 300`.

---

## 8. RECON_COROUTINES.md — só callbacks/dispatch e a fronteira T024/T026

- **Caminho no repo:** `docs/RECON_COROUTINES.md`
- **Tamanho:** 8.909 bytes (conferido com o download; sha256 `763bf4e8a7c53206…`)
- **Insumos declarados:** `tools/recon_coroutines.py` → `out/recon/tasks/T032/coroutines.jsonl`; `tools/recon_method_extents.py` → `out/recon/method-extents.jsonl`; `tools/recon_image_methods.py`; `tools/recon_waits.py` → `out/recon/tasks/T032/waits.jsonl`; `tools/recon_t026_inventory.py` e `tools/recon_t026_flow_census.py` → `reports/recon/t026_inventory.json` e `reports/recon/t026_flow_census.json`; contratos em `RECON_T026_NEXT_FRAME.md` e `RECON_T026_INVENTORY_AND_FLOW_2026-11-08.md`.
- **O que afirma (só o recorte pedido — callbacks/dispatch e fronteira T024/T026):**
  - **Limite de visibilidade de callbacks:** "Corrotinas iniciadas por **reflexão, por delegate ou por `StartCoroutine` indireto não aparecem como chamadores**." (Ou seja: o inventário de corrotinas não cobre o grafo de callbacks do T024.)
  - **Continuação T026 — ciclo e hook do loading (2026-11-07):** recuperadas a tabela de estados e as entradas/saídas de `ExecuteNextFrameCoroutine`, incluindo Dispose/Current/Reset e **callback nulo**, e identificadas **duas chamadas add/remove do hook `sceneLoaded` sob resolução virtual condicional**. Contrato, limites e 16 testes focados em `RECON_T026_NEXT_FRAME.md`.
  - **Contagens de eventos/closures (fronteira direta com o T024):** "Foram também inventariadas **458 declarações de eventos** e **1.147 candidatas a closure**; **nenhuma dessas contagens prova assinantes, efeitos ou cobertura global de callbacks**."
  - **Contrato adicional (fronteira T026):** `ExecuteOnConditionCoroutine`, os wrappers `StartCoroutine`/`StopCoroutine` e os limites de scheduling estão em `RECON_T026_INVENTORY_AND_FLOW_2026-11-08.md`.
  - Contexto numérico do inventário T026 (para situar a fronteira, não é escopo T024): 437 entradas do filtro histórico por nomes (268 donos; 380 enumeradores e 57 async); mais 12 tipos levam o inventário direto a **449**; leitura de interfaces nos metadados identificou **449 tipos: 387 IEnumerator e 62 IAsyncStateMachine**; a afirmação histórica de que as 437 eram todas enumeradores estava incorreta. Censo de MoveNext: **445 janelas** com fluxo limitado e 4 MethodDefs sem ponteiro nativo; **411.168 bytes inspecionados e 86.204 instruções alcançáveis** sob hipóteses explícitas; **nenhum dos 449 foi aceito semanticamente**. Escopo restante de corrotinas por decisão do usuário (2026-11-05): gameplay 138 + mundo/home/loja 31 = 169, mais multiplayer e SDK apenas se uma tarefa futura as exigir; 80 de QA/automação (`PWC.QA.*`, `RTA*`) e demos de lobby excluídas da reimplementação (os dados não foram apagados).
  - **T025 (extensões de método, contexto de fronteira):** 35.825 de 35.830 extensões (99,986%) consistentes (ret 9.947, b 8.814, bl-noreturn 16.802, br 267); 5 restantes sem validação. Leitura correta: **heurística de consistência, não prova de extensão por método**.
  - **T026 (durações de `WaitForSeconds`):** 146 corrotinas criam `WaitForSeconds`/`WaitForSecondsRealtime`, num total de 230 esperas; 166 têm duração constante (72%): `fmov` imediato 109, `.rodata` 53, `mov`+`fmov` 2, zero 2; 64 dinâmicas. Durações mais comuns: 1,0 s (43), 0,5 s (23), 0,3 s (21), 2,0 s (8), 0,1 s (7), 3,0 s (7), 0,25 s (7), 0,4 s (6), 1,5 s (5), 0,02 s (4), 5,0 s (4), 0,6 s (4).
- **Limites explícitos (recorte):**
  - "A palavra 'Provado' nas contagens históricas **não deve ser estendida à semântica de todas as máquinas**. O scan usa nomes de tipos e chamadas diretas num índice limitado; ausência de AsyncTaskMethodBuilder nesse scan não comprova ausência de async."
  - "Isso continua um **censo estrutural/parcial; não conclui T026 nem prova cobertura semântica do jogo**."
  - "O censo de MoveNext gerou janelas e grafos locais para 445 máquinas; quatro ponteiros nulos continuam sem bytes inventados. … Isso **não constitui 445 contratos semânticos ou corpos completos**."
  - Contagem de "chamadas de espera" é **indício** por nome de chamada direta, não prova de quando/quanto espera; não foram decodificados os estados (`<>1__state`) nem a ordem de `yield`.
  - Só cobre `WaitForSeconds`/`WaitForSecondsRealtime`; não extrai `WaitUntil`, `WaitForEndOfFrame`, `yield return null`, tweens nem corrotinas aninhadas, nem a ordem dos `yield`.
  - "Os limites de T025 continuam válidos."

---

## Síntese final — o que o conjunto dos 8 documentos PROVA e o que NÃO prova sobre o escopo do T024

**O que PROVA (evidência estática verificada, par `b63661fa…` / `1ea14cf5…`, metadata v31, Unity 2022.3.70f1):**

1. **Generic sharing / MethodRef (doc 1):** a cadeia GOT → `.data` → `methodSpecs` (97.827) → `genericInsts` (9.494) decodifica MethodRefs; **5 call sites genéricos provados** em `DestroyCurrentItems`/`DestroyLevelItem` (GetComponent/GetComponentsInChildren/TryGetComponent ×2/GetComponentInParent), com 4 typeDefs provados; a correção `GetComponentInParent<ICATarget>` está provada nesse método.
2. **Vtables (doc 2):** a fórmula de slot e a codificação `vtableMethods` v31 estão validadas; **3 slots virtuais provados** de `LevelItem` (96, 97, 61; vtable_count 103), com vizinhança coerente (slots 0–3 = `System.Object`, 60/62/98).
3. **Delegate invoke (doc 4):** o mecanismo de despacho indireto dos 3 estágios de `LoadScene` está **totalmente decodificado** (guard null `cbz`, alvo em `+0x18`, args em `+0x40`/`+0x28`, `blr x9`); a sequência de 4 instruções ocorre **467 vezes** no `.so`, ou seja, é o idioma genérico IL2CPP de invoke de delegate — não algo específico dos 3 eventos.
4. **Registro de eventos (doc 5):** **5 ligações registro→handler positivas** (4 Stage1/2/3 + 1 Unity `activeSceneChanged`), com GOT/MethodDef/tokens/VAs conferidos; o scan delimitado de `B`/`BL` dá **13 candidatos diretos** (8+3+2), todos com edges positivos estáticos após o follow-up (9 novos sites nomeados); **4 pares estáticos `Awake` → `OnDestroy`** confirmados na continuação.
5. **Callback de LoadScene (doc 3):** o `<LoadScene>b__0` está delimitado e parcialmente decodificado (literal `Home`, guard `considerMultiplayer`, caminho local via `LoadSceneImplement`, caminho multiplayer com chamadas nomeadas), com 2 testes novos de probe passando.
6. **Limite estrutural do metadata usage (doc 7):** a regra de resolução de tokens IL2CPP 2022.3 está validada contra o despachante `0x1b561d0`; **6.390 de 66.844 entradas** da tabela de usos são um bloco não-token contíguo que **não decodifica**; **9.364 de 35.831 métodos (26,1%)** e **3.089 de 4.715 tipos** são afetados — o que explica por que o despacho de `HomePlayButton` e interfaces associadas ficam inferidos.
7. **Fronteira T024/T026 (doc 8):** existem **458 declarações de eventos** e **1.147 candidatas a closure** inventariadas; o hook `sceneLoaded` tem 2 chamadas add/remove sob resolução virtual condicional; corrotinas iniciadas por reflexão/delegate/`StartCoroutine` indireto **não aparecem** como chamadores no inventário.

**O que NÃO prova (ausente / desconhecido / explicitamente aberto):**

- **Nada sobre o conjunto global:** nenhum documento enumera todas as vtables, todas as interfaces, todos os genéricos, todos os delegates ou todos os assinantes. Os números provados são locais: 5 call sites genéricos, 3 slots de 1 vtable, 5 ligações de registro, 13 candidatos de 1 scan, 3 dispatches de 1 método.
- **Nenhum alvo de handler em runtime:** o `blr x9` do delegate (doc 4) e os handlers registrados (doc 5) não têm execução observada — inscrição efetiva, ordem de invocation lists (Stage2 tem 2 assinantes), execução, efeitos, duração e desinscrição efetiva são **desconhecidos**; a identidade da base estática do dispatch (`<>c__DisplayClass28_0`) precisa de reconciliação.
- **Reflexão e dispatch dinâmico:** explicitamente **não descartados** (docs 4 e 5); o helper Unity `0x305a558` tem identidade metadata genérica **não recuperada** (doc 5); delegates reconstruídos dinamicamente fora do padrão Action single/multicast não são cobertos (doc 4).
- **O bloco de 6.390 entradas (doc 7):** não se sabe se é cifrado/ofuscado ou outra estrutura; nenhum decodificador foi achado nas 24 funções de `.init_array` (só ~600 bytes iniciais de cada); quantos métodos usam o bloco fora da heurística `adrp`+`ldr` direta é desconhecido; a inferência "são `Il2CppClass*`" baseia-se em **só 3 usos** e não está confirmada; a medição de impacto (9.364) foi feita com script corrigido mas **não reexecutada por inteiro** (só `--limit 300`).
- **Genéricos/dispatch do callback de LoadScene (doc 3):** genéricos de `IsSceneAvailable`, destino virtual do fade, efeitos dos helpers, exceções, subscritores e ciclo completo de loading **não fechados**; guard estático sem identidade semântica; sem revisão independente do lote.
- **Eventos/closures (doc 8):** as contagens 458 e 1.147 **não provam assinantes, efeitos ou cobertura global de callbacks**; nenhum dos 449 tipos de máquina de estado foi aceito semanticamente; o censo T026 é estrutural/parcial.
- **Validação dinâmica:** em todos os docs, **nenhuma observação em runtime/aparelho** valida os achados (docs 3, 4 e 5 declaram isso explicitamente); a revisão independente do lote do callback (doc 3) e a validação dinâmica dos genéricos/vtables (doc 1) estão **pendentes**.
- **Doc 6** não prova nenhum fato de dispatch: é planejamento (387 filhos `pending`); a revisão de registrations, genéricos, corpos, CFG e comportamento continua devida, e os marcos V/L/C permanecem abertos.

**Consequência prática para a reconciliação do T024:** o material herdado fecha, com prova estática, o mecanismo de invoke de delegates, 5 registros de eventos de cena (+ 9 sites), 3 slots de vtable de 1 classe e 5 instanciações genéricas de 2 métodos — e documenta com precisão por que uma fatia grande (bloco de 6.390 entradas; 26,1% dos métodos) **não pode** ser resolvida estaticamente. Tudo o mais no escopo do T024 (grafo global de assinantes, ordem de invocation, reflexão, dispatch virtual fora de `LevelItem`, genéricos fora de `DestroyLevelItem`) permanece **desconhecido e precisa de trabalho novo** (runtime dump pós-inicialização e/ou varredura sistemática), não de re-leitura destes 8 documentos.
