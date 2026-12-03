# T042 — mapa de assets e dossiês por cena

Este diretório mantém o inventário estático e a reconciliação de cenas da T042. O mapa anterior está em `world-vehicles-accessories-pets.json`; o índice lossless do `ResourceManager` está em `resource-container-index.json.gz`.

## BuildSettings e filhos de cena

`scene-child-index.json` registra os **254 caminhos únicos** de `BuildSettings` do APK e cria um identificador estável `T042/SCENE/...` para cada caminho. A classificação atual usa somente diretório e nome, para separar raízes do mundo, níveis de town/UGC, makers, loja, editor e fluxos auxiliares. Ela não declara gameplay verificado nem substitui o contrato da cena.

- 253/254 índices têm um pacote candidato com nome `level<build_index>`; a associação índice→arquivo continua inferida.
- 158 nomes de cena coincidem exatamente com grupos `level/sceneitems`; 4 associações adicionais só aparecem após remover pontuação, portanto seguem como candidatos. Ainda restam 96 paths sem grupo exato e 18 grupos sem path de nome exato.
- 224 paths coincidem por nome com registros estáticos de `LevelSceneInfo`; eles referenciam 18.421 linhas de prefab default e 8.537 GUIDs distintos. O `PrefabGuidPaths` resolve 18.419 linhas/8.535 GUIDs para caminhos de recursos por igualdade exata de GUID; 2 linhas continuam sem caminho. Uma checagem independente em `PDPrefab` também encontra esses mesmos 8.535 GUIDs, em 16.441 instâncias serializadas. O índice conserva as ligações por cena e um crosswalk agregado, sem afirmar que esses registros cobrem toda dependência da cena.
- Um registro de `LevelSceneInfo` adicional (`DogPark_L165`) coincide só após normalizar o prefixo `Level_`; outro (`Tractor`) não tem path BuildSettings correspondente. Os 30 paths sem `LevelSceneInfo` incluem fluxos de inicialização, mapa, makers, loja e editor.
- O split `assets/split_UnityDataAssetPack.apk` contém o UnityFS `datapack.unity3d` (Unity 2022.3.70f1) com 253 entradas `levelN`. Os 253 payloads associados por índice candidato foram extraídos e inventariados em `scene-contracts/levelN/`; `PreStart`/`level0` é o único caminho BuildSettings sem entrada no datapack. Os contratos registram GameObjects, transforms, componentes, classes MonoBehaviour resolvidas, referências externas declaradas e hashes da fonte. A associação path/index ao payload permanece explicitamente inferida.
- O cache `scene_roots.json` fornece inventários de raízes para 252 payloads, totalizando 18.246 raízes; os 252 inventários conferem exatamente com os payloads extraídos por IDs de GameObject/Transform e nome. Os nomes, IDs e tamanhos de subárvore ficam em `scene-contracts/levelN/cached-roots.jsonl`.
- `world-vehicle-pet-root-name-candidates.json` reúne 180 nomes-raiz que contêm tokens completos de carro/veículo/cão/gato/cavalo/pet em arquivos `levelN`. Cada linha é somente candidata lexical: pode ser placa, prop, brinquedo ou outro objeto e não prova identidade ativa, entitlement, cena vinculada ou uso em runtime.
- `world-vehicle-pet-serialized-crosswalk.jsonl.gz` segue esses 180 candidatos por file + GameObject path ID e resolve o subtree por Transform IDs. Em 128 raízes há `PDPrefab` no próprio GameObject com GUID e resource path exatos. As ocorrências por path incluem 12 caminhos com tokens de carro/veículo, 31 de gato, 39 de cão, 46 de pet e nenhum de cavalo; são referências estáticas a assets e podem ser toy/prop/food/decor. O nome continua sendo apenas descoberta do candidato; nem o GUID/path nem o join provam uso ativo, entitlement ou associação BuildSettings-index.
- `world-vehicle-direct-path-review.json` revisa os 12 acertos diretos de token carro/veículo: 8 caminhos `Toy_Car_*` e 4 `Toddler_Car_*`, todos em cenas de daycare/lojas de bebê ou infantis. Os roots trazem handlers de toy-car/contextual animation; os toddler cars incluem handlers de skateboard/toddler-car. Isso favorece interpretação como itens/props e interações de criança, mas não fecha se algum é veículo dirigível. Nenhum dos 12 é promovido a asset confirmado de veículo do mundo ou a evidência de entitlement. Reproduzir com `python3 out/recon/tasks/T042/review_world_vehicle_direct_path_hits.py`.
- `world-pet-direct-path-review.json` separa 116 referências diretas cujos caminhos contêm tokens pet/cat/dog/horse: 90 itens/insumos da PetShop, 24 recursos cross-scene de comida/placas/craft e 2 plushies; nenhuma dessas referências aponta para `Level/Animals`. A identificação de animais vem de outra cadeia exata: 6 instâncias serializadas `PDPrefab → GUID → Level/Animals → preset → breed nativo` (4 cats, 2 dogs), todas sem flag de inventário mapeada e no ramo estático `dictionary_miss_returns_true`. Isso não prova resultado do gate em runtime. Reproduzir com `python3 out/recon/tasks/T042/review_world_pet_direct_path_hits.py`.
- Todos os 254 filhos continuam com `scene_acceptance_status: not_evaluated`: os 253 payloads não resolvem referências externas, semântica dos campos de comportamento, spawn/defaults completos, acesso ou uso em runtime; `level0` não foi encontrado no datapack. As listas de objetos e referências são inventários estáticos, não aceitação funcional.
- Em `scene-child-index.json`, 253 filhos agora têm `child_status: static_payload_inventory_complete_acceptance_pending`; `PreStart`/`level0` está marcado como `serialized_payload_unavailable`.

Reproduzir a lista e a reconciliação de nomes:

```sh
tools/venv/bin/python out/recon/tasks/T042/build_scene_child_index.py
tools/venv/bin/python out/recon/tasks/T042/recon_world_entitlements.py
tools/venv/bin/python out/recon/tasks/T042/build_all_scene_contracts.py
tools/venv/bin/python out/recon/tasks/T042/build_pet_entitlement_scene_crosswalk.py
tools/venv/bin/python out/recon/tasks/T042/build_car_entitlement_asset_crosswalk.py
```

## Entitlement e fluxo de CarMaker/PetMaker

`vehicle-pet-entitlement-runtime/report.json` guarda 27 associações nativas breed/flag e trechos ARM64 dos 22 métodos usados para reconstituir posse, seleção, salvamento e transição. O código e a tabela de expansão ligam `CM01 → FamilyCarP246`, `CM02 → RvCarVehicleP235` e `CM04 → JeepCarBreedP232`; os três grupos de flags coincidem com os das 73 linhas de carro no crosswalk serializado. Para pets, o inicializador cobre 6 breeds Cat, 16 Dog e 2 Horse; o relatório também lista Cat/Dog A/B sem flag e o ramo permissivo do gate.

O relatório desse fluxo, a tabela native breed/flag e os corpos ARM64 selecionados ficam em `vehicle-pet-entitlement-runtime/`.

## Vínculos serializados de prefab, pet e veículo

`serialized-scene-prefab-crosswalk.jsonl.gz` junta 8.050 componentes `PDPrefab` de cenas por arquivo + path ID ao GUID, ao caminho exato em `PrefabGuidPaths` e aos componentes `PDSceneObject` referenciados. As 14.817 referências `_sceneObjects` foram resolvidas por path ID e ligadas ao `sceneGuid` e ao GameObject; no total, 45.335 componentes `PDSceneObject` foram associados às instâncias da cena. Os flags numéricos de `PrefabGuidPaths` são metadados de recurso, não flags de entitlement.

`pet-entitlement-scene-crosswalk.json` contém 6 instâncias Cat/Dog com cadeia serializada completa: `PDPrefab → GUID → caminho Level/Animals → preset por nome exato → breed nativo`. São 4 Cat e 2 Dog, todas Breed_A/B sem flag nativa mapeada; o ramo `CanUseBreed` para chave ausente retorna `true` no código estático. Isso comprova a associação nos dados empacotados e a semântica do ramo de código, mas não comprova que uma tela ou gate real aceitou a seleção.

`car-entitlement-asset-crosswalk.json` liga as 5 entradas `LevelCarAppearance` aos `CarView` por path ID. Três aparências têm skin suffixes `P232`, `P235` ou `P246`; esses IDs coincidem com `JeepCarBreedP232`, `RvCarVehicleP235` e `FamilyCarP246` no inicializador nativo e com o conjunto de flags do crosswalk de expansão. A associação de skin ao produto permanece uma junção estática por sufixo, ainda sem clique de seleção/posse observado.

## Estado e limites

O runtime do app continua sem observação. O AVD T042_lowmem chegou a ADB `device`, mas o system_server entrou em ciclos de Watchdog durante o primeiro boot; a instalação dos splits falhou com `Broken pipe`. A cópia temporária dos APKs base/arm64 teve hashes conferidos no guest, e o asset pack foi transferido, mas o app não foi instalado nem aberto. Um AVD Google APIs alternativo chegou a PackageManager/Settings/Connectivity e recebeu os splits offline (hashes base/arm64 conferidos), mas saiu com código 137 durante dexopt antes de `sys.boot_completed=1`; `/dev/kvm` não está disponível. Faltam os gates CarMaker/PetMaker, persistência após reinício e uso no mundo. A associação BuildSettings-index continua inferida e a aceitação dos 254 filhos segue pendente.


Atualização de runtime: consultar `runtime-access-report.json`; AVD instalado não significa runtime observado.

## Component acceptance ledger

`component-acceptance-ledger.jsonl.gz` records exact serialized component instances (GameObject path ID + component path ID), source hashes and a per-instance blocker. `component-acceptance-summary.json` reports 253 payload candidates, the missing `PreStart/level0` payload, 399,395 custom script instances and 1,622 script types. A managed type dump is type/schema evidence, not a behavior contract; all functional acceptance remains pending.

Runtime input package: `assets/base.apk`, `assets/split_config.arm64_v8a.apk` and `assets/split_UnityDataAssetPack.apk`. The exact hashes are pinned in `child-planning-specs.json`. The T042_lowmem guest reached ADB `device`, but system_server repeatedly died under Watchdog during first boot; installation failed with `Broken pipe`. The exact APK set was staged on the offline guest (base/arm64 hashes verified; Unity pack transfer completed), but the app was not installed or launched. A Google APIs one-vCPU guest reached PackageManager/Settings/Connectivity and staged the splits offline, but exited with code 137 during dexopt before `sys.boot_completed=1`. `runtime-access-report.json` records the attempts and observations.
