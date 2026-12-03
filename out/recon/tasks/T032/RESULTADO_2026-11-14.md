# T032 — resultado verificado do recorte estático

## Escopo e conclusão

Este pacote responde ao recorte solicitado: dispatch de callbacks, posição/autonomia de NPC e movimento entre famílias. A análise estática está fechada para os corpos e dados enumerados abaixo. **A tarefa canônica T032 permanece pendente**: T018/T025/T026/T027/T031 não estão concluídas, o dispositivo observado tem versão 1.228 (o binário analisado é 1.227) e não houve execução em versão correspondente.

Alvo analisado: `com.pazugames.avatarworld` 1.227 / 228; `libil2cpp.so` SHA-256 `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728`; metadata SHA-256 `1ea14cf5829d5c31e5e967b1608b5701020ab0d24bd4ab69d9f1e2b243467bc6`. Evidência: arquivos Unity extraídos, Cpp2IL e disassembly ARM64 version-pinned. O REA reconheceu o ELF, mas `analyze_function` expirou esperando o bridge Hopper (120 s, provider não iniciado); não foi usado como evidência. Sem execução do jogo.

## Resultado por requisito

### Dispatch de callbacks

[callbacks/REPORT.md](callbacks/REPORT.md) resolve os 21 dispatches virtuais, 9 chamadas `ILevelAvatar`, 2 chamadas `IHasPersistentData` e as três closures de `OnStepContact`. O callback do `LevelCharacterCaller` seleciona personagem comparando `LevelCharacter.ID` com `LevelCharacterCallerConfig.id`; o slot virtual `LevelCharacter +0x508` é `DetachFromParentIfExists(true)`. O relatório também resolve os dispatches de áreas no spawn/soltura e separa os delegates estáticos do Baby: assinaturas/argumentos estão identificados, mas o singleton tem metadata usage não canônico e seu tipo nominal não foi atribuído. Ordem/cardinalidade de listeners permanece desconhecida em runtime.

### Posição e autonomia NPC

[npc/REPORT.md](npc/REPORT.md) distingue mapa de telefone de NPC posicionado: 229 `LevelSceneAvatarMap`, 1.170 entradas, todas com `isOnPhone=true`; os consumidores provados usam isso para IDs padrão do telefone e recuperação de roupas, não para spawn/trajetória de NPC. O novo crosswalk estático [scene-avatar-crosswalk.json](npc/scene-avatar-crosswalk.json) cobre os 253 payloads T042: 4 `LevelCharacter`, 4 `LevelCat` e 2 `LevelDog` serializados como `ILevelAvatar`, além de 20 descendentes animais/tech sem essa interface direta. Os quatro Characters estão no payload `level16`; as associações `levelN`→BuildSettings permanecem inferidas. Caller pode reaproveitar personagem e teletransportar para `_callPoint.position` com `Transform.set_position`, ou criar via `SpawnAvatar`; branch de visibilidade e animações estão descritos. Os managers de fundo enfileiram animação solicitada e idle, mas não escrevem posição. A análise adicional encontrou quatro `LevelMovingFish` com tweens locais e 30 movers aleatórios serializados; o join de hierarquia classifica os 30 como balloons `RectTransform` sob raízes `Fallback_*` de UI, não como NPCs. O walkway move `LevelItem` por tween. Busca lexical cobre 36.421 métodos, sem nome explícito de IA/NPC relevante; é uma busca negativa limitada, não prova de ausência global. Detalhes e limites em [npc/REPORT.md](npc/REPORT.md).

### Movimento entre famílias

[families/REPORT.md](families/REPORT.md) descreve Character, Toddler, Baby e as 17 espécies derivadas de `LevelAnimal`. Character e Toddler têm ciclos de movimento próprios; Toddler anda em pé e engatinha em outras posturas; Baby e techs mantêm movimento base sem entrar no animator de Character; animais comuns usam `Track_Animations/Forced_To_Walk`, com corrida bloqueada. A matriz [animal-matrix.json](families/animal-matrix.json) separa os 17 tipos: apenas Cat, Dog e Horse implementam `ILevelAvatar` diretamente; Fish, Cow, Chicken, Horse e os cinco techs desativam nado; os cinco techs também desativam caminhada. O overlay de caminhada travada exige track 1 e limpeza separada; não é coberto por mera troca de literal.

O cruzamento de entrada do arraste com os overrides de Character, Toddler, Baby e Animal está em [families/input-bridge.md](families/input-bridge.md). No caminho aceito de `OnBeginDrag`, o slot virtual 21 inicia `StartSyncPosition`; a coroutine obtém a posição, aplica os hooks de drag, grava `Transform.position` e então despacha `OnSyncPosition`. `OverrideSyncPositionAction` pode desviar a escrita normal. Foi localizado também o subscriber-base de `LevelItem.OverrideDragPositionAciton`: registra delegate virtual no `Awake` e remove no `OnDestroy`; receivers concretos não foram recuperados. Os joins e checks do recorte também estão em [callbacks/dispatch.json](callbacks/dispatch.json), [families/capabilities.json](families/capabilities.json), [families/delegates.json](families/delegates.json), [npc/census.json](npc/census.json) e nos manifests dos três diretórios.

## Verificação e gates

A auditoria estática atual passou **69/69 checks**. O validador de NPC passou **42 checks**, incluindo hashes dos 253 payloads, os 30 joins tipados, as quatro instâncias `LevelCharacter` com seus handlers CA e a separação de tipos sem `ILevelAvatar`; a classificação de família cobre 17 descendentes diretos e bytes de 17 corpos de capability. O validador de movers adjacentes passou **31/31**, incluindo os 30 balloons. A auditoria mantém `runtime_acceptance`, `implementation_acceptance` e `parent_acceptance` false até validação compatível e desbloqueio dos pré-requisitos.

Pendências: validar em runtime com hash/version 1.227; a checagem REA atual encontrou o emulador sem pacote do jogo ([runtime-access-2026-11-14.json](runtime-access-2026-11-14.json)); confirmar cardinalidade/ordem dinâmica e cancellation de listeners; resolver o tipo nominal não canônico do delegate Baby; expandir busca para scripts/receivers fora dos caminhos examinados; integrar correções de locomoção no trabalho T049 com overlay track 1 e routing Baby/tech; concluir os cinco pré-requisitos da fila antes de promover T032 a `done`.

## Decomposição para o próximo claim

[child-planning-specs.json](child-planning-specs.json) transforma os unknowns em três subtarefas com entradas hashadas, `allowed_paths`, outputs e aceite próprios: mapear listeners/overrides restantes do ciclo de posição; completar o crosswalk de instâncias/autonomia NPC; e validar callbacks em runtime 1.227 com device lock exclusivo e sem instalar/mutar o aparelho. São planos pendentes, não claims; a fila canônica e seus cinco pré-requisitos permanecem inalterados. O handoff para T049 aponta a matriz, o relatório por família e a ponte de arraste, sem editar arquivos compartilhados do cliente.
