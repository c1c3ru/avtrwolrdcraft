# NPCs dos interiores (recon estático)

Gerado por `tools/recon_interior_npcs.py`. **Avatares**: lista `LevelSceneAvatarMap` da cena (id + posição, mesmo sistema de coordenadas dos sprites exportados). **Script**: `LevelAvatarOneTimeSpawner`. **Pets**: `LevelAnimalIDHandler`. **Fundo**: `BackgroundCharacterSpineManager`. A **aparência** de cada id não está nos dados locais (provavelmente vem do servidor/prefab), então hoje só dá para posicionar um personagem genérico em cada ponto.

Total: **389** avatares em 52 de 57 interiores.

| Interior | LevelType | Avatares | isOnPhone | Script | Pets | Fundo |
|---|---|---:|---:|---:|---:|---:|
| airport_street_t1z4 | AirportStreet_L66 | 8 | 8 | 1 | 0 | 0 |
| airport_t1s6 | Airport_F1_L35 | 12 | 12 | 0 | 0 | 0 |
| airportmetro_t1s6 | AirportMetroStation_L64 | 9 | 9 | 1 | 0 | 0 |
| bakery_build_t1s3 | Bakery_L20 | 8 | 8 | 0 | 0 | 0 |
| ballet | BalletStudio_L19 | 5 | 5 | 0 | 0 | 0 |
| bank_t1s4 | Bank_L148 | 8 | 8 | 0 | 0 | 0 |
| barbershop_t1s2 | MiniBarbershop_Z1B5L1 | 7 | 7 | 0 | 0 | 0 |
| basketball_t1s2 | MiniBasketball_L1 | 5 | 5 | 0 | 0 | 0 |
| branding_kawaii_build_t1s3 | KawaiiShopBrand_L27 | 8 | 8 | 0 | 2 | 0 |
| branding_skater_t1s3 | SkaterShopBrand_L28 | 6 | 6 | 0 | 0 | 0 |
| cabin | Cabin_Z2B5L1 | 2 | 2 | 0 | 0 | 0 |
| campsite_z2b1 | Campsite_Z2B1L1 | 5 | 5 | 0 | 0 | 0 |
| countryclubstreet_l187 | CountryClubStreet_L187 | 9 | 9 | 0 | 0 | 0 |
| courthouse_t1s4 | CourtHouse_L147 | 12 | 12 | 0 | 0 | 5 |
| daycare_t1z2 | DaycareEntrance_L23 | 6 | 6 | 0 | 0 | 0 |
| dentist | DentistOffice_L208 | 8 | 8 | 0 | 0 | 0 |
| family_house_t1s1 | GirlsLivingRoom_Z1B1L1 | 3 | 3 | 0 | 2 | 0 |
| fancyrestaurant_t1z3 | ItalianRestaurant_L98 | 10 | 10 | 0 | 0 | 0 |
| fashion_shop_t1s4 | Fashionshop_L2 | 4 | 4 | 0 | 0 | 0 |
| fire_station_t1s4 | FireStation_F0_L154 | 6 | 6 | 0 | 0 | 0 |
| furniture_store_build_t1s5 | FurnitureStoreShowRoom_F1_L46 | 7 | 7 | 0 | 0 | 0 |
| garage | Garage_L232 | 8 | 8 | 0 | 0 | 0 |
| hats_shop_t1s4 | Hatshop_L7 | 2 | 2 | 0 | 0 | 0 |
| hiphop_build_t1s3 | HipHopStudio_L18 | 5 | 5 | 0 | 0 | 0 |
| hospital_t1s4 | Hospital_F1_L157 | 8 | 8 | 1 | 0 | 0 |
| hotdog_shop_t1s4 | Hotdog_L4 | 7 | 7 | 1 | 0 | 0 |
| ice_cream_t1s4 | Icecreamshop_L16 | 7 | 7 | 0 | 0 | 0 |
| jellybean_street | JellyBeanAvenue_L210 | 11 | 11 | 0 | 0 | 0 |
| kawaii_shop_t1s4 | Kawaiishop_L5 | 5 | 5 | 0 | 0 | 0 |
| lake_z2b2 | Lake_Z2B2L1 | 2 | 2 | 0 | 0 | 0 |
| luxury_build_t1s1 | LuxuryHouse_F1_L43 | 0 | 0 | 0 | 0 | 0 |
| mall_t1s4 | Mall_F1_L8 | 9 | 9 | 0 | 0 | 0 |
| metro_build_t1z3 | MetroStation_L58 | 12 | 12 | 0 | 0 | 0 |
| mkr_kawaii_house_t1s1 | KawaiiHouse_F1_L32 | 0 | 0 | 0 | 0 | 0 |
| mkr_modern_t1s1 | ModernHouse_F1_L30 | 0 | 0 | 0 | 0 | 0 |
| municipalstreet_t1s4 | MunicipalStreet_L141 | 14 | 14 | 2 | 0 | 0 |
| natural_chich_t1s1 | NaturalChicHM_F1_L99 | 0 | 0 | 0 | 0 | 0 |
| office_build_t1s3 | StorageUnit_L125 | 0 | 0 | 0 | 0 | 0 |
| pet_store_t1s3 | PetShop_L21 | 7 | 7 | 0 | 0 | 0 |
| pharmacy_t1s2 | DoctorOffice_L17 | 8 | 8 | 0 | 0 | 0 |
| pizza_shop_t1s4 | Pizza_L3 | 12 | 12 | 0 | 0 | 0 |
| police_station_t1s4 | PoliceStation_L145 | 6 | 6 | 0 | 0 | 0 |
| post_office_t1s4 | PostOffice_L146 | 9 | 9 | 0 | 0 | 0 |
| res_street_t1s1 | Street_Main_L41 | 14 | 14 | 7 | 0 | 0 |
| school_street_t1s2 | SchoolStreet_L39 | 12 | 12 | 4 | 0 | 0 |
| school_t1s2 | SchoolHallway_L12 | 10 | 10 | 1 | 0 | 0 |
| shoes_shop_t1s4 | Shoeshop_L6 | 5 | 5 | 1 | 0 | 0 |
| shopboulevard_l59 | ShopBoulevard_L59 | 7 | 7 | 1 | 0 | 0 |
| sports_clothes_t1s2 | ShoeShopBrand_L26 | 7 | 7 | 0 | 0 | 0 |
| supermarket_z1b4 | Supermarket_Z1B4L1 | 7 | 7 | 0 | 0 | 0 |
| talentshow_z2b4 | TalentShow_Z2B4L1 | 7 | 7 | 0 | 0 | 0 |
| toddler_baby_skater_t1z3 | SkaterToddlerAndBabyShop_L49 | 10 | 10 | 1 | 0 | 0 |
| toddlerbaby_t1s3 | ToddlerBabyShop_L45 | 9 | 9 | 0 | 0 | 0 |
| toystore | ToyStore_L209 | 9 | 9 | 0 | 0 | 0 |
| trainstation | TrainStation_Z1B2 | 6 | 6 | 0 | 0 | 0 |
| treetop_z2b3 | Treetop_Z2B3L1 | 1 | 1 | 0 | 0 | 0 |
| yoga_build_t1s3 | MiniYogaStudio_Z1B2L1 | 5 | 5 | 0 | 0 | 0 |

## Aparência e `isOnPhone` (engenharia reversa)

- **Aparência: achada.** `out/assets/TextAsset/PremadeCharactersJson_*.txt` (+ ~58 TextAssets por cena com o mesmo formato `AvatarSpineDatas`) traz, por `ID`, `SkinsData` (`CategoryType`, `SkinName` como `Shirt_Special/243`, `Hair_Front/99_Color`, `ColorA/ColorB`), `SizeType`, `SpineType` e `Config.isDisplayInPhone`. 1.324 ids únicos; **381 dos 384 ids de NPC** cobertos (sem aparências divergentes entre arquivos). Os 3 faltantes (900005, 900009, 900017) são pets (`LevelAnimalIDHandler`).
- **`LevelSceneAvatarMap` = avatares padrão da cena.** Só `LevelManager.GetAllLevelDefaultAvatarsID` e `RestoreMakerExcludedSkinClothingIfNeeded` o leem (callers diretos, `tools/recon_callers.py`); `GetAllLevelDefaultAvatarsID` é chamado por `ContactsContent.EnsureLevelDefaults` (app Contatos do telefone). Logo, são os personagens que a cena cria por padrão, e os ids alimentam a lista de contatos.
- **`isOnPhone` (mapa de cena): resolvido por disassembly.** `LevelManager.GetAllLevelDefaultAvatarsID` (0x2314150, `libil2cpp.so`) percorre os avatares do `LevelSceneAvatarMap` da cena e, para cada um, faz `ldrb w9,[avatar,#0x28]` (campo `isOnPhone`); se zero, pula; se não, adiciona `avatar.id` (+0x10) à lista de ids. Quem consome a lista é `ContactsContent.EnsureLevelDefaults` (app Contatos do telefone). **Logo `isOnPhone` = "este avatar padrão da cena aparece como contato no telefone"**, não é pose nem estado de chamada; os 389 valem 1 (todos são contatos). Os avatares existem na cena de qualquer forma (`TryGetAvatar` é usado em `AvatarAwake` para dar a eles o GUID da cena). `Config.isDisplayInPhone` (premade) é outro flag, true em 37 de 1.324.
- **Implementado:** `tools/build_npc_looks.py` converte `SkinName` -> ids (`Shirt_Special/243` -> `shirt_special_243`; cabelo da frente fica `Hair_Front/N_Color`), cores RGB -> índice mais próximo nas paletas oficiais, e grava `Resources/Interiors/<chave>/<chave>_npcs.json` (367 NPCs adultos/crianças `SpineType 1` em 52 interiores). Itens usados só por NPCs entram no manifesto (PNG) mas não nas listas do editor (`avatar_catalog_build.py --hidden-items`). O cliente (`InteriorRuntime.SpawnNpcs` + `AvatarGpuRuntime.CaptureLook`) renderiza cada NPC uma vez com o esqueleto do avatar e o coloca como sprite parado. Fora do look: rosto/bochechas, meias, bolsas, pulseiras, piercing e barba (sem categoria no cliente); bebês, pets e personagens de fundo ficam para depois.

## Reconciliação dos 7 avatares sem look (#203)

A [reconciliação](../out/recon/npc_look_coverage_gaps.json) cruza
`out/recon/interior_npcs.json` (389 avatares, 57 interiores do catálogo) contra
os `<chave>_npcs.json` já commitados e encontra **7 sem look renderizado**
(382/389 cobertos):

- `900005` (family_house_t1s1) e `900009` (branding_kawaii_build_t1s3) - pets,
  confirmado pela própria lista `pets` do interior.
- `100762` (airportmetro_t1s6) - `scriptSpawn`, confirmado pela própria lista
  `scriptSpawns` do interior.
- `900017` (airport_t1s6) - achado novo: este parágrafo já dizia que é pet
  (convenção de faixa de id 9xxxxx), mas a lista `pets` do PRÓPRIO interior
  `airport_t1s6` está vazia - inconsistência na extração de
  `tools/recon_interior_npcs.py`, não um pet não documentado.
- `101234` (jellybean_street), `101249` e `101250` (toystore) - sem nenhuma
  razão conhecida nos dados já commitados. Candidatos a Baby/Toddler que
  `tools/merge_kind_npcs.py` ainda não processou para esses dois interiores,
  mas confirmar o `SpineType` real exige `out/assets/TextAsset/*.txt`
  (`AvatarSpineDatas`), ausente neste checkout - não é um palpite.

**Correção (#218):** o parágrafo anterior desta seção dizia que
`office_build_t1s3_1` ficava "sem pasta correspondente... nunca ligada ao
`InteriorCatalog.cs`". Isso estava **errado** - a chave existe na linha 51 de
`InteriorCatalog.cs` (`{ 61, "office_build_t1s3_1" }, // Office_Build_T1S3
(1) -> level59`) e a pasta `Resources/Interiors/office_build_t1s3_1/` tem
geometria, itens, CA e música reais. O erro veio de checar só a existência
de `<chave>_npcs.json` (ausente) sem checar o catálogo inteiro. A
[auditoria de completude](../out/recon/interior_catalog_completeness.json)
(`tools/audit_interior_catalog_completeness.py`) confirma: dos 58
interiores do catálogo, só este tem um arquivo padrão faltando - exatamente
o `_npcs.json`. Pela ordem dos commits (`git log`), `out/recon/
interior_npcs.json` foi regenerado em 2026-12-01 (`ca0de9d46`, depois de
`tools/build_npc_looks.py` ter rodado pela última vez em 2026-11-09,
`625416765`, confirmado ancestral) - ou seja, esta chave entrou no catálogo
**depois** da última vez que o NPCs foi gerado, não é cena órfã nem
duplicada.


## Reconciliação corrigida pelo catálogo e por cena (#203)

O relatório anterior (389 registros, 382 cobertos, 7 sem entrada) excluía
incorretamente `office_build_t1s3_1` por usar a presença de `_npcs.json`
como universo de cenas. O catálogo C# declara 58 chaves; 57 têm manifesto
de NPCs e a fonte está disponível para as 58. A chave 61 (`level59`) tem
seis registros de avatar (100391, 100392, 100394, 100395, 100396, 100397)
sem manifesto. Nenhuma aparência foi inferida nem criada.

A auditoria agora usa `InteriorCatalog.cs` (mesmo parser da #218) e verifica
a identidade conjunta (chave da cena, ID). Um ID presente em outra cena não
supre a falta local. No snapshot atual não há falso positivo adicional por
ID global; a mudança de denominador é inteiramente dos seis registros da
cena sem manifesto. Os registros, não IDs distintos, são a unidade da
métrica (há um registro repetido da mesma identidade na fonte histórica).

Resultado: **382/395 registros com entrada de look; 13 sem entrada** (6
`missingNpcManifest`, 2 pets já identificados, 1 scriptSpawn, 4 desconhecidos).
O campo antigo que chamava a cena de órfã foi substituído por três listas
distintas: `source_keys_outside_catalog`, `catalog_keys_without_npc_manifest`
e `catalog_keys_without_source_data`. A primeira e a terceira estão vazias;
a segunda contém apenas `office_build_t1s3_1`.

Os sete casos históricos permanecem, inclusive o gato 900017 do aeroporto
sem identificação conclusiva. A contagem é presença de entrada em manifesto,
não prova de renderização, posição, acessório, animação ou disponibilidade no
Android. A regeneração das aparências ainda exige os TextAssets autorizados.
A suíte com os manifestos versionados passou de sete para nove testes;
controles novos exercitam ID repetido entre cenas e catálogo sem manifesto
ou fonte. Não houve modificação dos dados de look.

### Auditoria de coordenadas por registro (#203, 01/01/2027)

A cobertura por (cena, ID) não testa multiplicidade ou coordenadas.
`tools/audit_npc_positions.py` compara os registros da fonte
`out/recon/interior_npcs.json` e dos manifestos versionados por
multiconjunto (cena, ID, x, y), sem arredondamento adicional ou deduplicação.
O relatório apresenta registros exclusivos de cada lado, inclusive
ausência de manifesto, IDs repetidos e registros na origem (0, 0).

Snapshot base `21ded50d73490158ae1442e6ac7703b703f5fab1`:

| Evidência | Registros |
|---|---:|
| Fonte (58 cenas) | 395 |
| Cliente (57 manifestos) | 382 |
| Correspondência exata de cena, ID e coordenada | 382 |
| Só na fonte | 13 |
| Só no cliente | 0 |
| Coordenada (0, 0) na fonte / cliente | 48 / 44 |

Na pizzaria `pizza_shop_t1s4`, ID 100085 aparece duas vezes, em
(-19.11, -4.72) e (0, 0), em ambos os arquivos. Contá-lo uma vez
perderia um registro. Os quatro registros na origem ausentes no cliente
são 100394–100397 no escritório sem manifesto; eles integram as 13
lacunas já registradas no relatório de cobertura, não uma nova extração.
`InteriorRuntime.SpawnNpcs` instancia uma captura por entrada válida,
com posição `(x, y, 0)`; não foi executado. Como explica T032
([contrato](RECON_T032_PROGRESS.md)), o SceneAvatarMap **não** é
inventário de NPCs efetivamente presentes. Portanto, não é possível
inferir se as posições nulas são placeholders ou se o NPC repetido
deve aparecer duas vezes; não deduplicar nem inventar posições.

Reprodução sem gravação de dados:

```sh
python3 -B tools/audit_npc_positions.py
PYTHONPATH=tools python3 -B -m unittest test_classify_npc_look_coverage test_audit_npc_positions
```

RED: quatro falhas contra o esqueleto da nova análise; GREEN: quatro
novas verificações e nove anteriores (13/13). O CI de NPCs passa a
executar ambas as suítes. Nenhum manifesto, visual ou código de spawn
foi modificado. O aceite Unity/Android (NPC 100004, kids, posição real,
animação inicial, memória e persistência) permanece pendente.
