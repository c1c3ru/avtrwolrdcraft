# Regra canônica de classificação para PWC.LightSystem.* (T015/SCENE)

Decidido em 2026-12-05 após reconciliar uma inconsistência encontrada no lote paralelo 005-009.
Baseado na leitura de `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/LightSystem/*.cs`.

## Managers/objetos reais (sempre `gameplay_logic`, nunca afetados por esta regra)
`PWC.LightSystem.LightManager`, `PWC.LightSystem.LightArea`, `PWC.LightSystem.LightSource`
(implementa `IHasPersistentData`/`IRequirePDSceneObject` — é um objeto real colocável, não decoração),
`PWC.LightSystem.NightLightsManager`.

## Componentes de resposta visual à luz ("Lit*", subclasses de `LitBase`)
`LitSpriteRenderer`, `LitParticleSystem`, `LitSpine`, `LitSpineAllMaterials`,
`LitSpineByTimeOfDayRenderer`, `LitSpriteByTimeOfDayRenderer`, `LitTextMesh`,
`LitDynamicLightRefresher`, `LitRendererByTimeOfDay`, `LitRenderer`.

Todas essas classes só modulam a cor/intensidade de um renderer já existente (sprite, partícula,
rig Spine, texto) em resposta à luz ambiente/dinâmica calculada por `LightManager`/`LightArea`. Não
definem comportamento de jogo por si mesmas.

**Regra de prioridade (sempre aplicar nesta ordem):**
1. Se o GameObject carrega um script de feature real (`PWC.Level.*`, `Game.Level.*`,
   `PWC.AvatarSpine.*`, `PWC.GameObjectLink`, `PWC.GameSoundPlayer`,
   `PWC.PersistentData.LevelSecretSolveBroadcaster`, ou qualquer prefixo de UI de feature já
   catalogado como `GAMEPLAY_UI_PREFIXES`) → classifique por ESSE script (`gameplay_logic` ou
   `gameplay_ui`). A presença de um script `Lit*` junto é decoração incidental, não a natureza
   definidora do objeto, e NUNCA deve sobrepor essa classificação.
2. Só se NÃO houver nenhum script de feature (o objeto carrega só `Lit*`, mais no máximo
   `CShapes.CShape`/componentes de rig Spine/marcadores `PDSceneObject`/`PDPrefab`/`PDNewSceneItem`)
   → classifique como `auxiliary_data` (bate com a própria redação da taxonomia do projeto:
   "auxiliary_data: lighting/nav/occlusion").

## Erro encontrado e corrigido (lote 005-009, 2026-12-05)
- Tarefas 006 e 009 aplicavam a checagem de `Lit*` ANTES da checagem de feature script, fazendo
  386 objetos com mobília/itens realmente interativos (`LevelDrinkableItemHandler`,
  `LevelCraftableItemHandler`, `LevelCashRegister`, etc.) caírem incorretamente em
  `auxiliary_data`.
- Tarefas 005/007/008 classificavam alguns objetos "Lit* puro" (sem nenhum script de feature) como
  `gameplay_logic` em vez de `auxiliary_data`.
- Corrigido retroativamente nos 5 arquivos `objects.jsonl`/`result.json`/`scene-contract.json` já
  commitados (ver nota de reconciliação em cada `result.json`).

**Para tarefas futuras da família "Level" (cenas reais e povoadas): aplique esta regra desde o
início, em vez de decidir a prioridade Lit*-vs-feature caso a caso.**
