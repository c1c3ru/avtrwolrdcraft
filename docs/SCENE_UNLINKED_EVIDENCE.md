# #223: evidência para os 7 nomes sem caminho e os 32 índices sem vínculo

Continua o [cruzamento de cenas](SCENE_INVENTORY_CROSSWALK.md) do PR #222.
Base: `bd70f8e56a5dcfeab611a0a8038c3ccb44d7bfa1`.

O [relatório](../reports/parity/scene-unlinked-evidence.json) lê as duas
lacunas do crosswalk e cruza cada item com fontes versionadas independentes:
os enums Cpp2IL `LevelType`, `WorldBuildingType`, `SceneType` e
`LevelWorldType`, as constantes `PazuCore.Constants.ScenesNames`, a tabela de
deep links da 1.230, a lista de prédios do mapa sem cena e os caminhos de
BuildSettings (T042). Coincidência de nome é evidência estática: não prova
que a cena carrega, que foi distribuída, que é DLC ou que é alcançável.

## Os 7 LevelType sem caminho

O valor de cada nome no enum `LevelType` confere com o do crosswalk.

| LevelType | Nome | Leitura | Outras evidências |
| ---: | --- | --- | --- |
| 127 | `AptHM_F2_L131` | andares irmãos têm cena; este não | deep link `apthmf2`; F0, F1, F3, F4 e duas lojas AptHM em BuildSettings |
| 130 | `Dock_L134` | sem cena nem prédio no mapa | deep link `dock`; `BeachDock_L94` é outro nome e outro número |
| 161 | `ConvenienceStore_L167` | prédio em obras no mapa, sem cena | deep link `conveniencestore`; `UGC_Convenience_Store_UC_T1` |
| 188 | `GalxeHMLuniRoom_F2_L182` | uma letra de diferença de uma cena com o mesmo sufixo | `GalxeHMLumiRoom_F2_L182` (LevelType 184, build 175) |
| 240 | `BurgerRestaurant_L239` | prédio em obras no mapa, sem cena | `WorldBuildingType` 124; `Burger_Restaurant_UC_T1` |
| 241 | `GasStation_L235` | prédio em obras no mapa, sem cena | `WorldBuildingType` 125; `Gas_Station_UC_T1` |
| 242 | `CarWash_L238` | prédio em obras no mapa, sem cena | `WorldBuildingType` 126; `Car_Wash_UC_T1` |

Os quatro prédios em obras ficam à parte, como pede a #223. O vínculo com o
prédio do mapa é por nome normalizado (sem `UGC_`, sem o sufixo `_UC_…`,
sem separadores), não por referência serializada. Os dois prédios
`FG_Cinema_UC_*` não têm LevelType correspondente entre os sete.

`GalxeHMLuniRoom` e `GalxeHMLumiRoom` compartilham `_F2_L182` e diferem em uma
letra. O relatório não os trata como o mesmo nível: são dois valores do enum
(188 e 184) e só o 184 tem cena. A análise T025
(`out/recon/tasks/T025/DEVICE/deeplink_to_scene.json`) já listava os mesmos
sete nomes como ausentes de BuildSettings; este recorte acrescenta as
evidências de mapa, irmãos e sufixo para cada um.

## Os 32 índices sem vínculo

- **24 nomeados no código:** o nome do arquivo de cena é igual a um membro
  de `SceneType` (Home, World, AvatarMakerLobby, AvatarMaker, CarMaker, Store,
  StoreAvatarPass, StoreBundle, StarsPass, BWYWMenu, AWCloud), de
  `LevelWorldType` (World, Vacation, StarDustCity, Countryside, SnowyMountain,
  College) ou a um valor de `ScenesNames` (Start, CompanySplash, Home, FTUE,
  Library, Languages, ForParents, MyGames, GDPR).
- **8 só em BuildSettings:** `PreStart` (índice 0) e os sete do editor
  (246–252). Nenhuma das fontes acima nomeia essas cenas.
- **No sentido contrário:** `SceneType.Level`/`Street` e `ScenesNames`
  `Feed`, `PostPurchase`, `ShortCompanySplash` e `SoftPaywall` não têm arquivo
  de mesmo nome em BuildSettings. `Level` corresponde às cenas `Level_*`.

Nada disso muda o crosswalk, a fila, o cliente Unity ou alguma rota. A #223
segue aberta: validação em aparelho, os lotes de ambientes e os minijogos
continuam pendentes.

## Reprodução

```sh
python tools/reconcile_scene_unlinked_evidence.py --check
PYTHONPATH=tools python -m unittest test_reconcile_scene_unlinked_evidence
python tools/reconcile_scene_inventory.py --check
```
