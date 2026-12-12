# Pets e veículos no slot de avatar: levantamento e plano

Data: 2026-11-06 (veículos atualizado em 2026-12-11/12). Estado: **pets simples, cão, gato, cavalo e vaca implementados** (sem validação de render); roupas de pet (cão, gato, cavalo) implementadas; **veículos: editor do carro implementado com as 4 carrocerias (CM01-CM04) e persistência** (rodas, amuleto, teto, adesivo, adesivo grande e banco - pintura/body_base ainda sem efeito visual, ver gap registrado abaixo), a partir de uma fonte mais completa obtida depois - ver "Atualização 2026-12-11 (2)" e os fechamentos abaixo.

## Implementado: pets simples
- Espécies com variantes prontas (skin completo): coelho 4, hamster 4, pássaro 9, galinha 3, tartaruga 2, lagarto 4, cobra 2, peixe 4 (32 variantes; as `Party_Hat_Skin_*` ficaram de fora).
- Dados: `tools/avatar_pet_build.py` (skin -> região -> página -> textura única por nome+dimensões) gera `Resources/AvatarSpine/Pets/<Espécie>/{Spine.atlas.txt,Spine.skel.bytes,pet.json}` e `PetCatalogData.cs`; checagem cruzada: 0 problemas.
- Cliente: `PetAppearance`/`SavedPet` em `PlayerState.Pets` (3 slots), `PetGpuRuntime` (skin composto default + variante, animação `General/Chilling`), `PetEditorScreen` (espécie + variante), aba de pets da tela de slots.
- Não validado em aparelho/Editor; escala (1,3 no editor, 0,8 nos slots) e posição foram estimadas.

## Implementado: cão e gato (em camadas)
- `tools/avatar_pet_layers_build.py` monta `pet.json` em camadas: cão 18 raças / 72 padrões / 84 sobrancelhas / 9 conjuntos de olhos / 11 bocas; gato 8 raças / 32 padrões / 22 olhos / 10 bocas. Paletas próprias (`AWSpineColorsList` Dog_Body/Patterns/Eyes/Eyebrows, Cat_Body/Patterns/Eyes) em `pet-palettes.json`.
- Papéis de cor (hipótese, não conferida em tela): corpo/padrão/sobrancelha = cor de exibição multiplicada na textura; olhos: `Colors[0]` na base e `Colors[1]` no gradiente do cão; contornos e pupilas sem tinta.
- Editor: abas Raça, Padrão, Cor, Cor padrão, Sobrancelha, Cor sobr., Olhos, Cor olhos, Boca, com grade rolável (rótulos numéricos, sem miniaturas).
- Cavalo (mesmo builder): 2 raças, 10 padrões, 10 sobrancelhas, 13 conjuntos de olhos, 11 bocas, 20 crinas (cabelo da frente + de trás) e 20 caudas, com paletas `Horse_Body/Patterns/Eyes/Eyebrows/Hair/Tail`. Vaca: espécie simples (1 variante, `Cow_Pet`).
- Roupas (paths SUT `dog/*`, `cat/*`, `horse/*`, mesma regra estrita de textura): abas Chapéu, Roupa, Sapatos e Acessório. Cão 68 chapéus / 83 roupas / 14 sapatos / 48 acessórios; gato 59 / 67 / 4 / 31; cavalo: Chapéu = rédea (14) e Roupa = sela (13). Itens `_color`/`_p` ficam de fora. Sem tinta.
- Tamanho/posição: `PetGpuRuntime.Sizes` guarda a caixa da pose inicial medida de cada esqueleto (centro, base, largura, altura); cada animal é escalado a uma altura-alvo (editor 4,2; slots 2,3 unidades) e apoiado na base. A medida usa só a pose inicial (skin padrão + corpo), então é aproximada.

## Pets
- Esqueletos `Pet_{Dog,Cat,Rabbit,Hamster,Bird,Chicken,Fish,Lizard,Snake,Turtle}_Spine` + `Pet_Horse`/`Cow_Pet` em `out/assets/TextAsset`. Cães e gatos têm roupas SUT (`sutsystem/skins/{dog,cat,horse}`: 844/782/368 refs); os demais não têm roupas.
- Cão (437 skins) e gato (268) são compostos por camadas: `Breed_A..R/{Body/Body_Base_Color, Body/Body_Outline, Eyebrows/*, Pattern/Pattern_N_Color}`, `Eyes_{Outline,Base,Gradient,Pupils}/*`, `Mouth/*`, `Templates/*` (roupas). Raça, padrão, sobrancelha e cor do corpo são skins independentes com cores próprias (ver `AvatarSpineSkinsColoringConfigs_*`).
- Espécies simples (coelho: `Rabbit_A_1`, `Rabbit_B_1`…) são só skins prontas = variantes.
- Reuso: `tools/avatar_kind_build.py` (resolução skin -> região -> página -> textura), `AvatarGpuRuntime` por tipo, `AvatarKind`. Falta: categorias de editor próprias (espécie, raça, padrão, cor do corpo/padrão, olhos, boca, roupa), tintas por camada (corpo = cor base, padrão = cor própria) e ícones de menu.

## Veículos
- O carro do avatar é um `AvatarSpine` de `SpineType` 17 (Car) com categorias (`GarageL232_Cars`): corpo (`CM03`, 3 cores), vidro (`Window_Tint_*`), banco (`Seat_*`), calotas (`Hub_Caps_*`), amuleto (`Car_Charm_*`), elementos de teto (`Roof_Elements_*`) e adesivos (`Sticker_Full_*`), mais paletas `Car_Body/Car_Seat/Car_Window_Tint` e os itens de loja `CarMakerOneSlot/FiveSlots` (slots de carro: o slot bloqueado do cliente leva à loja por isso).
- **O esqueleto, o atlas e as texturas desse carro não estão no APK extraído**: nenhum TextAsset/Texture2D contém `Hub_Caps`/`CM03`; só existem 22 ícones de UI (`CM_Icon_*`) e as configurações. Os `Car_*.skel` encontrados são carros de cenário (outros esqueletos). O conteúdo do car maker provavelmente chega por download (pacotes P232/P235/P246/P240, build 228) e não faz parte do que foi extraído.
- Sem essa arte não dá para renderizar nem editar o veículo. Próximo passo possível: obter o pacote/asset bundle do carro (ou o dump do jogo com os downloads) e só então repetir o pipeline (esqueleto -> skins -> paletas).

### Atualização 2026-12-11: onde o carro-maker está, e por que ainda não dá pra extrair aqui

Reexaminando a pedido do usuário: `out/recon/tasks/T042/resource-container-index.json.gz` (índice de
154.446 entradas do `ResourceManager`, construído numa sessão anterior) **lista, sim**, as peças do
car-maker como caminhos reais em `file: "resources.assets"`:
`carsmaker/parts/hub_caps/hub_caps_01`, `carsmaker/parts/car_charm/car_charm_01`,
`carsmaker/parts/sticker_f/sticker_f_01`, `avatarmaker/thumbs/car/car_charm`, etc. (143 entradas no
total, path_ids confirmados, ex. `car_charm_01` → path_id 70545/179463 em `resources.assets`).
Isso contradiz a frase acima ("nenhum TextAsset/Texture2D contém Hub_Caps/CM03") — a referência
existe no índice; o que não foi confirmado antes é se o **payload binário** (pixels) daquele
`resources.assets` específico está disponível para extrair de novo.

Tentei reextrair agora e **não dá**, por um motivo concreto e verificável: o único `.apk` presente
neste ambiente (`apk/base.apk`, 29 MB) tem, dentro de `assets/bin/Data/data.unity3d`, só **5642
objetos** — exclusivamente `MonoScript` (código), `Shader` e managers globais (PlayerSettings,
InputManager etc.). Não tem nenhum `Texture2D`/`Sprite`/`TextAsset`. Confirmado carregando esse
`data.unity3d` com UnityPy e checando os path_ids do índice (70545, 179463, 721608, 721610, 721614,
721615) — todos ausentes. Ou seja, o `resources.assets` grande (que já tinha os pets, o avatar e o
Home extraídos, e que gerou o índice acima) **não é o mesmo arquivo que está dentro de
`apk/base.apk` hoje**; veio de outra fonte numa sessão anterior (talvez um pull de aparelho real, ou
a pasta do Google Drive citada no guia de evidência de gameplay) que não está disponível agora.

**Para avançar de verdade**: precisa da fonte mais completa — ou o APK/split completo instalado
(com os pacotes de conteúdo, não só o split base), ou um `adb pull` do app rodando num aparelho
real, ou o `resources.assets` já extraído em sessão anterior (se ainda existir em algum backup; não
está em `out/assets/` neste ambiente, que está vazio porque é ignorado pelo Git). Sem isso, qualquer
"carro do avatar" aqui seria um carro de cenário reaproveitado (aproximação, não reconstrução) —
ver pergunta feita ao usuário antes desta atualização.

### Atualização 2026-12-11 (2): fonte completa obtida, carro-maker confirmado extraível

O usuário baixou do Google Drive o split de conteúdo que faltava (`apk/split_UnityDataAssetPack.apk`,
~1,5 GB, dentro de `apk/apk-20261211T141920Z-1-001.zip`). Dentro dele, `assets/bin/Data/datapack.unity3d`
é um bundle UnityFS que contém o `resources.assets` **completo** (327 MB + 1,28 GB de `.resS`), com
1.203.027 objetos — bem maior que o `data.unity3d` do `base.apk` (que só tinha 5642 objetos de
bootstrap). Extraído com `tools/unityfs_extract.py` para uma pasta de trabalho isolada e carregado
com UnityPy.

Confirmado: as 265 entradas do índice de recursos sob `carsmaker/` e `avatarmaker/thumbs/car/`
**todas resolvem** para objetos reais (nenhuma ausente) — 121 `Texture2D` + 121 `Sprite` (par
textura/sprite de cada peça) + 10 `SpriteAtlas` (body_base, breed, car_charm, hood_ornament,
hub_caps, roof_elements, seat, sticker_b, sticker_f, sticker_full) + 7 `GameObject`/4 `Mesh`
(`carsmaker/breeds/cm01..04`, a carroceria em 3D) + 1 `TextAsset`
(`cardefaultcategorycolors`) + 1 `MonoBehaviour`. Isso cobre body_base, car_charm, hub_caps,
hood_ornament, roof_elements, seat (base/center/handle_b/handle_f/headrest), sticker_f, com
variantes por pacote DLC (`_p232` Jeep, `_p235` RV, `_p246` Family Car).

Pendente (próxima sessão): extrair os PNGs para `Resources/CarsMaker/`, montar o catálogo (nomes,
pivots, categorias, flags de pacote) e então implementar o editor de carro em C#. A pasta de
trabalho com o `resources.assets` extraído é temporária (fora do repo); refazer a extração a partir
de `apk/apk-20261211T141920Z-1-001.zip` → `apk/split_UnityDataAssetPack.apk` →
`assets/bin/Data/datapack.unity3d` com `tools/unityfs_extract.py --extract resources.assets
resources.assets.resS --out <pasta>`.

### Fechamento 2026-12-12: editor de carro CM01 implementado

Com o `resources.assets` completo (atualização anterior), o carro se revelou uma árvore de
`SpriteRenderer`s 2D (não o esqueleto Spine `SpineType 17` suposto no levantamento original, nem
malha 3D) - mesmo estilo de composição por peças já usado nas roupas do avatar. Implementado em
PR #195 (branch `worktree-gameplay-evidence-basquete-erase`):

- `tools/export_carmaker_sprites.py`: extrai a carroceria CM01 em repouso (porta fechada, farol
  apagado, porta-malas fechado - 59 nós com posição/ordem de desenho corretas) + as categorias
  trocáveis (`hub_caps`, `car_charm`, `roof_elements`, `sticker_f`, `sticker_full`, `seat_*`,
  `body_base`) para `Resources/CarsMaker/` com `catalog.json`.
- `Core/Economy/CarMakerState.cs` (seleção pura, testada; depende só de `PlayerState`, sem
  UnityEngine - `Core` tem `noEngineReferences`) + `Runtime/CarMakerCatalog.cs` (carrega
  `Resources/CarsMaker/catalog.json` via `JsonUtility`) + `CarGpuRuntime.cs` (desenha a carroceria)
  + `CarEditorScreen.cs` (preview ao vivo + 6 abas: pintura/rodas/amuleto/teto/adesivo/adesivo
  grande, com miniaturas reais; itens de pacote DLC `_p232/_p235/_p246` aparecem com cadeado, como
  no vídeo 3 da evidência, e não são aplicáveis - posse de pacote não é simulada, ver
  `NOT_REPRODUCED.md`).
- `AvatarSlotsScreen.cs`: o slot de veículo desbloqueado (CarSlot2) agora abre esse editor.
- **Atualização 2026-12-12**: persistência em `PlayerState.CarSelection`/`SaveStore` implementada
  (`CarMakerState.FromPlayerState`/`SaveTo`, mesmo padrão de `PetEditorScreen`: edita uma cópia,
  Concluir grava e salva em disco, Voltar descarta). Save antigo sem o campo cai nos padrões do
  carro em repouso - compatível sem migração.

Pendente (na época): carrocerias CM02-04; tela própria para os bancos (`seat_*` fica fixo no
padrão desta rodada).

### Fechamento 2026-12-12 (3): carrocerias CM02-04 + correção de rodas/pintura não-editáveis

`tools/export_carmaker_sprites.py` generalizado: em vez de uma `SHELL_NODES` manual só do CM01,
agora anda a árvore de `Transform` de cada carroceria (`carsmaker/breeds/cm01..cm04` →
`ScaleParent`, path_ids fixos neste `resources.assets`) programaticamente (`walk_breed` +
`build_shell`), exportando o shell das 4 (63/73/49/60 nós) e as +118 sprites novas (258 no total)
que CM02-04 usam e CM01 não usava. `catalog.json` trocou `"shell": [...]` (uma lista, só CM01) por
`"breeds": [{"id": "cm01", "shell": [...]}, ...]` (uma por carroceria); `CarMakerCatalog.ShellFor
(breed)` substitui o antigo `Shell`. `CarMakerState` ganhou a categoria `"breed"` (padrão `"cm01"`,
sem precisar de campo novo em `PlayerState` - é só mais uma entrada na mesma lista
`CarSelection`) e `CarEditorScreen` ganhou uma faixa de 4 ícones para trocar de carroceria (só CM01
tem ícone próprio extraído - `carsmaker/breedicons/cm01` - as outras usam o ícone genérico
`UI_Icon_Car_Preview` do mesmo container, com o número sobreposto).

Nessa generalização, dois nós que já existiam no CM01 e tinham sprite fixo (`Tire_*/Hub_Caps`)
passaram a ganhar `"category": "hub_caps"` - **corrige um bug real do fechamento anterior**: a aba
"Rodas" já existia na tela e nos dados desde a 1ª versão, mas como nenhum nó do shell carregava
essa categoria, tocar numa roda diferente não tinha efeito visual algum (`CarGpuRuntime` só
registra como editável o que tem `category` no shell). Hoje as 4 carrocerias já saem com essa
correção.

**Gap descoberto, não corrigido (fora do escopo desta rodada)**: a categoria `body_base`
("Pintura") não tem *nenhum* nó renderizador em lugar algum do `resources.assets` - busquei toda
referência a `Body_Base_01` (Sprite) em todo `SpriteRenderer` do bundle e não achei nenhuma. Os 4
itens (`body_base_01` + 3 variantes de pacote) existem de fato como assets reais do jogo
(`carsmaker/parts/body_base/*`), mas como/onde eles aparecem no carro não pôde ser determinado
estaticamente (o script de controle do car-maker é um `MonoBehaviour` customizado cujo typetree
não é legível neste build IL2CPP - mesma limitação já documentada na extração do CM01). A aba
"Pintura" continua na tela, mas tocar nela hoje não muda nada visualmente - não inventei uma
posição para não arriscar reproduzir um efeito errado; fica como gap registrado para quando houver
mais evidência (ex. um vídeo específico mostrando a pintura mudando).

### Fechamento 2026-12-12 (4): aba de banco (seat_center)

Evidência que confirma o escopo: `avatarmaker/thumbs/car/*` tem **um** ícone de aba por categoria
real do editor (`body_base`, `breed`, `car_charm`, `hood_ornament`, `hub_caps`, `roof_elements`,
`seat`, `sticker_b`, `sticker_f`, `sticker_full`) - ou seja, "banco" é mesmo **uma** aba no
original, não cinco. As 5 sub-partes extraídas do banco (`seat_base`: 1 item, `seat_center`: 18,
`seat_headrest`: 3, `seat_handle_f`: 2, `seat_handle_b`: 1) são muito assimétricas em variedade;
`seat_center` concentra praticamente toda ela (estofado/padrão do banco), as outras 4 têm só 1-3
variantes cada (prováveis peças quase fixas). Decisão: a aba "Banco" nova expõe só `seat_center`;
as outras 4 sub-partes continuam fixas no padrão (`CarMakerState.DefaultSelection` já as fixava
desde o fechamento de persistência, nenhuma mudança nelas).

Mesma correção de bug do hub_caps: os nós `Seat_0X/ScaleParent/Center` tinham sprite fixo
(`Seat_Center_01`) mas nenhuma `category` no shell - `build_shell` (tools/export_carmaker_sprites.py)
passou a marcar qualquer nó chamado `"Center"` sob um `Seat_` como `category: "seat_center"`.
Contagem de nós editáveis por carroceria subiu de 6 para 12 (cm01, 6 bancos), 8 (cm02, 2 bancos),
10 (cm03/cm04, 4 bancos cada) - nenhum nó novo, só a marcação que faltava. `CarEditorScreen` ganhou
a 7ª aba (`car.cat.seat` = "Banco"), não-opcional (sempre tem um item selecionado, como rodas).

As outras 3 abas evidenciadas pelos thumbs mas ainda não implementadas (`hood_ornament`,
`sticker_b`, e `breed` como aba própria em vez de faixa de ícones) ficam fora desta rodada - não
pedidas e sem dados extraídos ainda para as duas primeiras.

## Recomendação
1. Validar o render de criança/bebê e de pets num Editor/aparelho.
2. Roupas e acessórios de pet (cão, gato, cavalo) via paths SUT.
3. Veículos: editor do carro com as 4 carrocerias, persistência e a aba de banco implementados
   (ver fechamentos acima); falta resolver o gap da aba "Pintura" (body_base) e, se houver
   evidência/demanda, as abas `hood_ornament`/`sticker_b`.
