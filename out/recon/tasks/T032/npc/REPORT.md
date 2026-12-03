# T032 — posição e autonomia de NPC, revisão estática 2026-11-17

Evidência local estática do par IL2CPP original (hashes em `manifest.json`). Não é execução no aparelho nem Evidence de um servidor REA. Reproduzir a coleta: `tools/venv/bin/python out/recon/tasks/T032/npc/extract.py` (capstone 5.0.9). Os arquivos `*.asm.txt` preservam endereços e instruções. Anotações de strings derivadas de registradores reaproveitados devem ser ignoradas; as conclusões abaixo usam apenas campos, branches e alvos confirmados. Limites das janelas seguem o próximo método conhecido e não garantem corpo completo.

## 1. Posição inicial: mapa de cena não equivale a NPC no mundo

`census.json`: todos os 229 `PWC.Level.LevelSceneAvatarMap` estão em `resources.assets`; contêm 1.170 registros, 1.157 IDs distintos e **1.170 `isOnPhone=true`**. Campos por registro: `id`, `position{x,y}`, `sceneGuid`, `isOnPhone`. Logo não se pode apresentar essas posições como personagens já colocados na cena ou como evidência de autonomia. São posições/dados de uma configuração de avatares, todos marcados no telefone no corpus observado. O consumo operacional foi aprofundado no complemento abaixo: a posição é usada como ownerPosition na recuperação de roupas excluídas do editor, enquanto a flag filtra IDs padrão do telefone.

O índice de chamadas diretas encontra `TryGetAvatars` em `LevelManager.GetAllLevelDefaultAvatarsID` e `RestoreMakerExcludedSkinClothingIfNeeded`; `TryGetAvatar` em `LevelAvatarExtensionMethods.<AvatarAwake>g__TryOverrideGuidCreation|3_0`. Não há base para o antigo raciocínio de que esses registros por si provam NPCs de interiores. `direct-callers.json` registra PCs e a limitação da atribuição ao método anterior.

## 2. Fundo: animação acionada, sem navegação recuperada

Há 9 `BackgroundCharacterSpineManager` (level135:5, level195:3, resources.assets:1) e 5 `BackgroundToddlerSpineManager` (todos resources.assets). Isso conta componentes serializados, não instâncias simultaneamente ativas.

`BackgroundCharacterSpineManager.Start` (`0x1e01664`) chama `EnsureSpine`, `AvatarSpineSkinsManagerBase.Init(_backgroundCharacterID)`, aplica pares categoria/skin adicionais se as listas forem não nulas, de mesmo comprimento e não vazias, depois armazena `SkeletonAnimation.AnimationName` em `_defaultIdleAnimation`. Toddler (`0x1e01840`) faz a mesma inicialização básica e salva o nome em `+0xc8`, sem listas adicionais.

Ambos `SetAnimation` (`0x1e017c8` / `0x1e01888`) fazem `AnimationState.SetAnimation(trackIndex:0, newAnimation, loop:false)` e `AddAnimation(trackIndex:0, defaultIdleAnimation, loop:true, delay:0)`. As identidades Spine foram confirmadas por join estrutural em `external-methods.json`, não inferidas pelos nomes dos assets. Nenhum desses quatro corpos escreve Transform.position, agenda tween ou sorteia destino. Os tipos declaram apenas Start/SetAnimation/ctor; isso delimita a ausência de algoritmo próprio de navegação nesses managers, sem excluir animações Spine, scripts externos, UnityEvents ou movimento de ancestral da hierarquia.

## 3. Caller: convocação é reposicionamento instantâneo ou spawn

`LevelCharacterCaller.CallCharacter` (`0x22af074`), campos do stub e predicado em `0x22afcb8`:

1. Busca `LevelCharacter` existente cujo `Id (+0x3c8)` seja `_config.id (+0x18)`.
2. Ponto é `_callPoint.position` se o objeto Unity existe; caso contrário `this.transform.position` (`0x22af1bc–0x22af1e0`).
3. Se existe e `shouldCallOnlyIfOutOfCameraView` é true, consulta **Renderer.isVisible** (`0x22af230`). Isso é visibilidade do renderer Unity, não um teste geométrico recuperado da câmera principal.
4. Se visível, não o reposiciona. Se `LockedCAHandler` for nulo e `animationNameOnInCameraView` não for vazia, toca `Animator.PlayAnimationAndReturnToProperIdle(name,false,false)`. Se sentado, antes toca `Track_Animations/Forced_To_Sit` na faixa 2 em loop. Se bloqueado por CA ou nome vazio, retorna.
5. Se não existe, chama `LevelUtils.SpawnAvatar(id, point, …)` em `0x22af334` e aceita somente Character. Se existe e precisa ser convocado, chama virtual de classe `+0x508` com `true` e então **Transform.set_position(point.x, point.y, 0)** (`0x22af398`). O join de vtable do recorte irmão `callbacks` resolve esse slot 61 como `LevelCharacter.DetachFromParentIfExists` (method_definition_index 31448).
6. Se `_isBasicDrop`, chama `PerformBasicDrop(false,true)`; aplica `_config.isCharacterFlipped`, efeito de aparecimento, itens da configuração e animação de chegada se não vazia (`Animator.SetAnimation`, loop da flag). Salva o nome de chegada em Character `+0x420`.

Não há interpolação de caminhada entre o ponto anterior e o callPoint nesse método. Animar chegada não deve ser implementado como autonomia. Censo: 31 callers (level62:1, level70:11, level141:3, resources.assets:16), 21 configs e 11 `LevelButlerCaller` em level62/70. O botão de butler desabilita sua flag de interação, toca som e inicia SwitchSprite; a corrotina chama CallCharacter (`PC 0x1e812e8`).

## 4. Movimento automático contextual existe, mas é de área

`LevelAirportWalkwayDropAreaHandler` tem 1 instância serializada, level67. `SyncMovement` (`0x1e3c7f8`) decide direção comparando AnimationName com `Moving_Left`, cancela tween anterior se houver ou registra clique para cancelamento, chama `LeanTween.moveLocalX(gameObject, direction * 17, 1)` e em seguida `setSpeed(1)`, instala completion e registra ID por LevelItem. `CancelMovement` (`0x1e3cbc8`) cancela ID, remove registro e remove callback de clique.

Portanto existe transporte automático acionado por área para **LevelItem**, sem demonstrar NPC que escolhe destino. `setSpeed(1)` é parte essencial; o argumento inicial duration=1 não permite afirmar que toda travessia dura 1 segundo. Não se generaliza esse mecanismo para todos os personagens/animais.

## Estado do checklist

- Respondido: classificação de fundo versus avatar/caller e limites das posições do mapa; contratos Start/SetAnimation dos managers; decisão de posição/visibilidade/convocação do caller; distinção de transporte por área.
- Parcial: busca de autonomia global. Os managers examinados não implementam navegação própria; não foi provada a ausência de autonomia em todo o jogo.
- Não executado: runtime no original/aparelho e paridade de cópia. Nenhum resultado estático deve promover essa validação a concluída.


## Complemento: consumidores de position / isOnPhone / sceneGuid

Corpos adicionados a este diretório, com endereços originais:

- `LevelManager.GetAllLevelDefaultAvatarsID` (`0x2314150`) obtém nome da cena ativa, chama `TryGetAvatars` e percorre os registros. `0x23142ac` lê `AvatarData.isOnPhone (+0x28)`; se false, continua para o próximo; se true, lê ID em `+0x10` e adiciona à lista retornada. Portanto a flag tem consumo concreto na lista de IDs padrão disponibilizada pelo manager.
- `LevelManager.RestoreMakerExcludedSkinClothingIfNeeded` (`0x2312694`) obtém o mapa da cena, percorre seus registros, carrega AvatarSpineData pelo ID e restringe o primeiro fluxo a SpineType Character=1. Consulta `TryGetMakerExcludedSkinsForCharacter` e as roupas excluídas; para cada skin elegível, **`0x2312bfc` lê `ldp s9,s8,[x25,#0x14]`**, os dois floats de `AvatarData.position`. Passa-os a `LevelClothingUtils.SpawnClothingItem` em `0x2312c2c`. O fluxo marca o item retornado como roupa recuperada. Assim, neste consumidor, a posição é o `ownerPosition` fornecido ao spawn de roupa restaurada, não trajetória nem spawn de NPC. O utilitário declara `GetPositionForSpawnedClothingItem`, portanto este recorte não afirma que a posição final da roupa seja idêntica ao ownerPosition.
- `LevelAvatarExtensionMethods.<AvatarAwake>g__TryOverrideGuidCreation|3_0` (`0x2290940`) tenta obter ILevelAvatar no PDSceneObject, requer ID positivo, chama `TryGetAvatar` em `0x2290a34`. Se o registro tem `sceneGuid (+0x20)` não vazio, devolve esse GUID. Senão usa `LevelUtils.CreateSceneGuidForAvatar(id)`. Esse consumidor não lê position/isOnPhone.
- `LevelManager.Init` chama `LevelSceneAvatarMap.LoadDataIfNeeded` (`0x231199c`). Inicializar a tabela não representa instanciar todos os personagens nela.

Os consumidores diretos dos getters foram enumerados por BL/B em segmentos executáveis (`direct-callers.json`). Não exclui obtenção dos dados por reflexão, serialização ou chamadas indiretas; as afirmações operacionais acima ficam limitadas aos corpos enumerados.

## Complemento: universo exato da busca por autonomia

`scan_autonomy.py` → `autonomy-name-scan.json`: varre **36.421 linhas de métodos de Assembly-CSharp, 4.810 tipos declarantes distintos**, no índice estrutural hashado. Busca marcadores NPC/Npc e AI seguido de maiúscula ou fim de nome, inclusive dentro de nomes CamelCase e os conceitos Autonom, Wander, Patrol, NavMesh, Pathfind, BehaviourTree/BehaviorTree/DecisionTree. Resultado: **1 candidato lexical**, `PazuCore.PazuCloud.PazuCloudDuplicatedDeviceTracker.GetAID`, referente a identificação do dispositivo e fora do subsistema de personagens; **0 nomes NPC/autonomia explícita**. Esse falso positivo permanece no resultado bruto. Busca adicional de movimento/follow/random-position/destination/waypoint/steering em tipos/métodos relacionados a Character/Toddler/Baby/Animal/Cat/Dog/Horse/Avatar/Pet devolve **320 candidatos** e preserva a lista; é deliberadamente ampla e inclui falsos positivos de `Remove` e corrotinas `MoveNext`.

A busca ampla de outros tipos encontra sistemas contextuais como `LevelAirportWalkwayDropAreaHandler`, `LevelCameraFollowSking`, `LevelSpineObjectSymmetricMovement`, `LevelMovingFish`, `LevelRoomba` e `AFCItweenMoveToRandomPosition`, além de UI e QA. Nome não prova semântica: apenas walkway e os managers/caller descritos neste relatório tiveram corpos examinados nesta rodada. O resultado sustenta um **negativo de nomes explícitos no universo fornecido**, não ausência global de IA/autonomia. Código com nomes genéricos, animações, handlers de área e UnityEvents pode expressar comportamento automático sem esses marcadores. Não inventar wander/patrol para NPC com base no mapa de posições.


## Complemento: movimento automático sem classificar como NPC

`adjacent-movers.json` e `adjacent/` preservam 13 janelas selecionadas e os hashes das classes/serializações. `ui-movers.json` junta os 30 componentes genéricos ao GameObject/Transform em `resources.assets`. `validate_adjacent.py` regenera essa hierarquia e verifica os hashes, os owners e as rotas de callback.

- **`Game.Level.LevelMovingFish`**: quatro componentes serializados (dois em `level26`, dois em `level59`), todos com `_fish` referenciando um GameObject. `MoveFish` chama `LeanTween.moveLocalY` e `LeanTween.moveLocalX`, aplica `setLoopPingPong`, e agenda `FlipFish`; a rotina de flip altera sinal de escala local e volta a se agendar. `Awake` constrói um delegate para `MoveFish` e o passa junto ao `LevelManager.OnPostInitAction`; o alvo do método genérico de inscrição não foi resolvido, então a semântica da inscrição é inferida pelo evento/argumentos. É movimento autônomo de sprite/objeto aquático; a classe deriva de `MonoBehaviour`, não de `LevelAnimal` nem de `ILevelAvatar`. Não prova NPC humano/pet.
- **`AFCItweenMoveToRandomPosition`**: 30 componentes serializados em `resources.assets`. `Start` captura `transform.localPosition` e chama `MoveTo`; `GetNewPosition` chama `UnityEngine.Random.Range` duas vezes nos intervalos posição atual ± ranges; `MoveTo` chama `iTween.MoveTo`. Os 30 UnityEvents serializados têm um call-state ativo dirigido ao mesmo component e método `MoveTo`, fechando um ciclo aleatório quando o tween emite o evento de chegada. A extração da hierarquia agora mostra que todos os owners são `RectTransform`s nomeados como balloons (`GreenBallon`, `PinkBallon`, `YellowBallon`, `BlueBallon`, `ballon1..5`, `ballonPazu`) sob seis raízes `Fallback_*` de `StandalonePurchaseView`, `FTUEView` e `TimeLimitView`, portrait/landscape. O conjunto é movimento automático de ornamento da UI, não evidência de movimento de NPC/autonomia.
- **`LevelRoomba`**: três componentes; `OnPointerClickInternal` alterna estado e chama `Animate`, ou seja, o movimento analisado é interação do item. `LevelSpineObjectSymmetricMovement` não tem instâncias no corpus extraído; o nome da classe não prova uso.

Conclusão refinada: há movimento automático de sprites de peixe em cenas e tween de balloons em fallback UI, além do tween contextual do walkway para `LevelItem`. Nenhum desses achados liga um controlador autônomo à lista de `LevelSceneAvatarMap` ou a uma entidade `ILevelAvatar`; a locomoção autônoma de NPC permanece não demonstrada neste corpus.

## Complemento: crosswalk estático de avatares em cenas

`extract_scene_avatars.py` cruza os 253 `objects.jsonl` de T042 com a matriz de herança/interface das espécies, transform local, `PDSceneObject.scene_guid`, `PDPrefab`/GUID e hierarquia de GameObjects. O resultado hashado está em `scene-avatar-crosswalk.json`; `validate.py` confere os hashes das fontes e os invariantes deste join.

O recorte encontra 30 componentes Character/Animal serializados:

| Classe declarada | Instâncias | Leitura estática |
|---|---:|---|
| `PWC.Level.LevelCharacter` | 4 | Todos no payload `level16`, cada um com GameObject, componente, GUID e posição local próprios, além de `LevelCACharacterHandler` e `LevelCATalkingCharacterHandler`. `_sceneCharacterId` (100070–100073) e `PDSceneObject.scene_guid` fazem join exato com quatro registros do mapa `Level_Hotdog_L4`; todos têm `isOnPhone=1`, mas as posições do mapa diferem das Transform local serializadas. O vínculo do payload `level16` com build index 16 / `Level_Hotdog_L4` permanece inferido por T042. |
| `Game.Level.LevelCat` | 4 | `ILevelAvatar` direto; prefabs `Level/Animals/LevelCat_A_1..A_4` em `level5`, `level35` e `level40`. |
| `Game.Level.LevelDog` | 2 | `ILevelAvatar` direto; prefabs `Level/Animals/LevelDog_A_1` e `_B_1` em `level35`. |
| Outros descendentes diretos de `LevelAnimal` | 20 | 3 Tech (Cat/Dog/Robot), 3 Bird, 4 Fish, 5 Hamster, 4 Rabbit e 1 Snake; a matriz não declara esses tipos como implementadores diretos de `ILevelAvatar`. |

As linhas preservam `active_self=true` como dado serializado e posição em coordenadas locais. Isso não prova que o payload foi carregado, que o objeto esteve ativo em runtime, que localPosition seja a posição mundial, nem que qualquer componente escolha destinos ou ande autonomamente. Para os quatro Characters, o mapa de cena é uma tabela relacionada por ID/GUID, mas suas coordenadas não são a Transform local desses objetos e o consumidor já provado as usa como ownerPosition de roupa restaurada. A classificação é completa para os 253 payloads presentes no T042, não para prefabs externos não materializados, cenas ausentes ou objetos criados em runtime.
