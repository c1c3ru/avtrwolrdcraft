# Plano de ação — paridade por cenário (original 1.230 × nosso cliente), em loop + TDD — 2026-11-30

Método: skill `engenharia-de-loop` (objetivo e critério de sucesso verificáveis, ciclo ReAct de uma mudança por vez, estado em arquivo, teto de 5 tentativas com escalação) combinada com TDD (teste vermelho → mínimo para ficar verde → refatorar).
Este documento é o **plano**; nada aqui foi implementado ainda.

## 0. O que entendi do pedido (confirmado em 2026-11-30)
Cada cenário do original tem: **avatares** (NPCs), um **celular**, um **seletor de diálogos/comportamento dos avatares**, **itens/objetos interativos** (tocar, arrastar, soltar) e um **tema musical**. Mapeei assim no código original:
| Você disse | No original (`cpp2il`) |
|---|---|
| celular | `PWC.LevelPhone.*` (41 entradas: `Phone`, `PhoneApplications`, `ContactsContent`, `DeliveryApp`, `AchievementsApp`...) |
| seletor de diálogos | `PWC.AvatarSpeech.*` (`AvatarSpeechUIMenu`, `...UICategoryItem`, `...UITextItem`, `...UITextBubble`, `...UIToggleMenuButton`, `...DataLoader`, `...AvatarHandler`) |
| seletor de comportamento | `PWC.LevelContextualAnimation.LevelContextualAnimationMenu` + o sistema de animações contextuais (`Game.Level.ContextualAnimation`, 735 entradas) |
| itens interativos | `PWC.Level.LevelItem` e os handlers de drag/tap/drop/CA |
| tema musical | `PazuCore.BackgroundMusic`/`BackgroundMusicConfig`, toque por **nome** via `GameSoundPlayer`, e itens musicais (`LevelMusicRecordPlayer`, `LevelMusicalInstrument`) |
Se "seletor de diálogos/comportamento" for uma coisa só na sua cabeça (um menu único), diga: muda a Fase 1.

## 1. Ponto de partida (medido; fonte entre parênteses)
- Cenários: 254 cenas no BuildSettings; 65 prédios no mapa (59 com cena); **58 interiores já exportados** para o cliente, 57 com NPCs (`tools/parity_report.py`, 2026-11-23).
- **Celular e menu de comportamento são universais**: `Phone` e `LevelContextualAnimationMenu` aparecem em **225 de 225** cenas de nível (um por cena) nos dumps de MonoBehaviour. Logo é um componente compartilhado, não por cenário.
- **Itens**: nos 58 interiores exportados o original tem **2.925** `LevelItem`; o cliente expõe **2.159** como arrastáveis (**73,8%**). Maiores lacunas: padaria 352 × 238, loja de móveis 264 × 130, supermercado 239 × 183, farmácia 160 × 140, pet shop 158 × 125, cabana 135 × 90.
  - **Recontado em 2026-12-03 contra os dados atuais** (`reports/parity/scenarios/*.json` + `reports/parity/scenario_state.json`): o original agora soma **2.837** (não 2.925 - 88 de diferença, quase toda concentrada na padaria, que caiu de 352 pra **326** itens; os outros 57 interiores mudaram pouco ou nada - farmácia e loja de móveis batem exato com os números acima). "Arrastável" continua **2.159** por coincidência (a padaria perdeu quase só itens que já contavam como ausentes, então a subtração deu o mesmo resultado) - mas a porcentagem certa hoje é **76,1%** (2.159/2.837), não 73,8%. "Ausentes" caiu de ~766 pra **678** (não é erro de leitura; é o `scenario_state.json` vivo, já usado em toda a classificação de D4 de `LOOP_STATE.md`). Maiores lacunas agora: loja de móveis 264×130 (134, igual), padaria 326×238 (88, era ~114), supermercado 236×183 (53), casa de família 123×77 (46), cabana 134×90 (44) - as 4 últimas da lista antiga (farmácia/pet shop/cabana) continuam quase as mesmas.
- **Cliente hoje**: não tem celular nem seletor de fala (nenhum código sobre `Phone`/`Speech` no `Scripts/`); animações contextuais parciais (`CACatalog`, `ContextualAnimationRules`, `CharacterDragController`); **o `InteriorRuntime` não toca áudio** (sem `AudioSource`/`BackgroundMusic`/`GameSoundLibrary`), embora `Resources/Sound` já tenha 174 músicas, 80 ambiências e 2.399 SFX.
- **Áudio no original**: som é tocado por nome (`GameSoundPlayer`, 5.496 instâncias); a regra de **música por cena não foi decodificada** (`RECON_AUDIO_ANIMATION_COVERAGE.md`). O mapa cena→música provavelmente está em `GameExtraSettings.backgroundMusics` (um `SerializableDictionary`, dos 30 casos `nullref` do T020): **hipótese**, não verificada. A técnica de leitura manual desses dicionários já funcionou (`tools/recon_deeplink_map.py`).
- Testes: 391 métodos EditMode (23/11) e 25 PlayMode.

## 2. Critério de sucesso (global, verificável)
Um cenário está **verde** quando as 6 dimensões abaixo passam seus testes **e** a conferência visual no aparelho não aponta divergência aberta:
| # | Dimensão | O teste compara |
|---|---|---|
| D1 | Avatares | NPCs do contrato (look, posição, animação inicial) × cena do cliente |
| D2 | Celular | abre, apps presentes e navegação × contrato do `Phone` |
| D3 | Diálogos e comportamento | seletor de fala (categorias, textos, balão) e menu de comportamento (animações disponíveis por avatar/item) × contrato |
| D4 | Itens | cada `LevelItem` do contrato existe e responde ao gesto certo (tocar/arrastar/soltar/animar) |
| D5 | Música e som | tema da cena, ambiência e sons de item tocam com o **nome** esperado |
| D6 | Fluxo | entrada/saída da cena e retorno ao mapa |
Meta do programa (decidido): os 58 interiores verdes; depois os 196 restantes (nem todos são prédios) entram como backlog priorizado.

## 3. O "Contrato de Cenário" (a fonte da verdade dos testes)
Um JSON por cenário em `reports/parity/scenarios/<chave>.json`, **gerado do original** (estático) por exportadores, nunca escrito à mão. Cada campo leva um `status`: `sourced` (lido do dado), `inferred` (deduzido do código), `unknown` (não decodificado).
Campos: `avatars[]`, `phone{apps[]}`, `speech{categories[]}`, `behavior{animations[]}`, `items[]{id, tipo, handlers, posicao}`, `music{theme, ambience, itemSounds[]}`, `transitions[]`.
Reaproveita o que já existe: `tools/export_interior.py`, `interior_npcs.json`, `recon_contextual_links.py`, `tools/recon_contract.py` (vocabulário `sourced|estimated|invented`). **Regra**: um campo `unknown` **não vira teste verde nem vermelho**; vira pendência de recon explícita.

## 4. Pirâmide de testes (TDD)
- **L1 Dados** (EditMode, rápido): contrato × arquivos do cliente (contagens, nomes, ids). Falha hoje, por exemplo: `cabin` espera 135 itens interativos, cliente 90.
- **L2 Comportamento** (EditMode/PlayMode): regras decodificadas (drag/drop, seleção de animação, máquina de estados do seletor, navegação do celular) como vetores de teste (`contracts/*.contract.json`).
- **L3 Execução** (PlayMode): carrega o cenário e afirma avatares presentes, item responde ao toque, `AudioSource` tocando o clip esperado, celular abre.
- **L4 Visual/aparelho (automatico, feito por mim com capturas)**: `adb` captura o original (1.230, aparelho do usuario) e o nosso cliente **no mesmo aparelho** (build de teste, branch `dev-test-build`: outro pacote, instala ao lado) para cada cenario; um script compara as duas imagens e grava a metrica por cenario em `reports/parity/visual/`.
  Metrica proposta: alinhar por resolucao fixa, **mascarar o que muda sozinho** (avatares em movimento, ceu/hora do dia, relogio, balao de dica), e calcular SSIM por regiao + diferenca de pixels, mais um hash perceptual do quadro inteiro. O **limiar e calibrado no piloto** (original x original em dois momentos mede o ruido natural; nao chuto um numero antes).
  Regras de seguranca: so toques numa lista branca de alvos; **nunca** loja, compra, "Reset Mode", conta ou multiplayer; nada que altere o save. Uma captura e um estado de uma conta num dia: limite declarado em cada relatorio.
  **Como chegar a cada cenario sem eu navegar por toques (hipotese a verificar na Fase 0)**: o original tem o mapa de 149 deep links -> cena (`reports/recon/deeplink_map_1.230.json`) e o manifesto declara um filtro `VIEW`/`BROWSABLE`, mas **o esquema/host nao foi identificado** (uma busca simples de strings no manifesto nao o mostrou) e nao sei se o app abre a cena a partir de um link externo. Se funcionar, a captura vira reproduzivel; se nao, uso toques com lista branca.

## 5. O loop (engenharia de loop)
**Estado**: `reports/parity/scenario_state.json` — por (cenário, dimensão): `red|green|unknown`, `attempts`, `last_failure`, `evidence`. Resumo narrativo em `LOOP_STATE.md`.
**Um ciclo = um (cenário, dimensão)**, na ordem:
1. *Pensar*: escolher o vermelho de menor custo/maior ganho; reler a última falha.
2. *Testar primeiro*: escrever o teste que falha (vermelho) contra o contrato.
3. *Agir*: o mínimo para ficar verde.
4. *Observar*: rodar EditMode e PlayMode (`tools/unity_locked.sh`, um Unity por vez; ~4–5 min).
5. *Decidir*: verde → refatorar, atualizar o estado, commitar; vermelho → registrar o porquê e **mudar a abordagem** (não repetir o mesmo).
**Guardrails**: no máximo **5 tentativas** por (cenário, dimensão); depois **para e escala** com (1) o que tentou, (2) o erro exato, (3) duas hipóteses de ajuda. Um erro por ciclo, nunca três. Commit só dos arquivos do ciclo (nunca `-a`; `ProjectSettings.asset` fora). Um PR por lote de cenários, não um por teste.
**Condição de parada global**: todos os cenários do lote verdes **e** suítes completas verdes **e** sem divergência visual aberta.

## 6. Fases (ordenadas por alavancagem)
- **Fase 0 — Fundação (1–2 ciclos)**: esquema do contrato; exportador para **1 cenário piloto**; harness L1 que lê contratos; `scenario_state.json`; relatório `tools/parity_scenarios.py` (como o `parity_report.py`, por cenário × dimensão). **Piloto sugerido: `cabin`** (nível 15; 135 itens no original × 90 no cliente; tem NPCs; tamanho médio).
- **Fase 1 — Universais (maior alavancagem: valem para as 225 cenas)**: celular (casco + apps `Contacts`/`Delivery`/`Achievements` conforme decisão da seção 9), seletor de fala, menu de comportamento. Implementados **uma vez**, com testes sobre o contrato do componente; cada cenário só fornece dados.
- **Fase 2 — Música e som**: decodificar cena→música (começando por `GameExtraSettings.backgroundMusics` com a leitura manual de `SerializableDictionary`), `GameSoundPlayer` por nome (volume, loop, distância, mute), ligar tema, ambiência e sons de item aos interiores.
- **Fase 3 — Itens**: fechar 2.925 × 2.159 (recontado em 2026-12-03: **2.837 × 2.159, 678 ausentes** - ver nota na seção 1) classificando os ausentes (não arrastáveis por design, ocultos, handlers não decodificados) e implementando os tipos de interação que faltam; ordem por tamanho da lacuna (móveis, padaria, supermercado, ...).
- **Fase 4 — Avatares e comportamento por cenário**: idle/animações dos NPCs e animações contextuais por item. **Escopo medido de novo em 2026-12-01 (era subestimado em "735 entradas de CA"):** 3.150 configurações de animação em 974 handlers (já no cliente via `CACatalog`/`ca-catalog.json`, sem nenhuma cena ligada ainda — confirmado zero uso em `InteriorRuntime`); **26.810 instâncias de posicionamento** desses handlers espalhadas em 291 cenas do jogo, incluindo **os 58 interiores atuais inteiros, não só alguns** (de 8 a 164 instâncias cada, nenhuma exportada ainda pro `tools/data/scene_items.json`); e **114 reações de NPC** (71 assets `LevelCAReactionsData`, T035) que fazem um avatar próximo reagir à animação de outro — camada separada, zero implementação no cliente ainda. Ver `LOOP_STATE.md` 2026-12-01 ("Correção de escopo: animação contextual...") pra detalhe por interior.
- **Fase 5 — Aparelho e regressão**: captura lado a lado dos 58, apontamentos, e congelar o que ficou verde como regressão. Depois os 196 restantes.

## 7. Entregáveis por lote (os "apontamentos")
Para cada cenário: linha na tabela cenário × dimensão (verde/vermelho/desconhecido), lista de divergências com evidência (captura, contrato, teste), e **o que não pôde ser verificado** e por quê. Nada de "paridade" sem o teste que a prova.

## 8. Riscos e limites (honestos)
1. **Decodificação incompleta**: 30 classes `nullref` e 20 de tipo removido do T020 seguem fora; parte dos handlers pode estar nelas. Cada campo nessa situação fica `unknown`.
2. **Escopo do celular**: apps com compra/servidor (`Delivery`, conta) são online ou IAP: seguem fora (`NOT_REPRODUCED.md`) ou viram versão offline com moedas dos desafios (decisão sua, como no Passe de Avatar).
3. **Sem leitura de memória do original** (sem root/PairIP): expectativas vêm do dado estático + observação visual.
4. **Custo**: cada rodada de Unity é lenta e exclusiva (RAM); o loop agrupa testes e roda a suíte completa só no fim do ciclo.
5. **Divergência intencional**: há decisões nossas que já diferem do original (reset, idioma da interface, passe offline). O contrato precisa de um campo `intentionalDeviation` para não virar "bug".
6. Outras sessões editam este repositório ao mesmo tempo: o loop usa branch própria e commit com lista explícita de arquivos.

## 9. Decisões tomadas (2026-11-30)
1. **Plano e publicação**: aprovados; mergear por conta própria quando os testes passarem, avisando o que entrou.
2. **Interpretação**: confirmada. São **dois sistemas**: seletor de diálogos (`PWC.AvatarSpeech`) e seletor de comportamento (`LevelContextualAnimationMenu` + animações contextuais).
3. **Celular**: **só os apps que podem rodar offline**. Entram o casco do celular e os apps cujo conteúdo é local (o `AchievementsApp` e os contatos, se o conteúdo for local); **ficam fora** os que dependem de servidor, conta ou compra (por exemplo o `DeliveryApp`, a confirmar na Fase 1 lendo o que ele busca).
   Cada app recebe uma linha no contrato com `offline: sim|não|desconhecido`; `desconhecido` não vira teste.
4. **Piloto**: `cabin` (nível 15).
5. **Visual**: **automático, feito por mim** com capturas pelo aparelho, como antes (ver L4); limiar calibrado no piloto.

## 10. Backlog — renderizar NPCs Toddler/Baby de cena (aberto em 2026-12-01)
Usuário confirmou (2026-12-01): esses NPCs são parte importante, não um "nice to have" — atividade real a fazer, parte da Fase 4.

**Estado:** dado pronto e comitado (`merge_kind_npcs.py`, `avatar_kind_look.py`); 15 NPCs (Baby/Toddler, 7 interiores) têm `kind` + look real de Hair/Mouth/Eyebrows em `<chave>_npcs.json`. **Render ainda não existe** — o cliente lê o JSON mas não desenha esses NPCs.

**Atualização 2026-12-04 — itens 1-3 feitos** (branch `par-npc-kinds`): `CaptureLook` sem o guard de adulto; `AvatarGpuRuntime.ConfigureAsNpcCapture(kind)` (esqueleto do kind, estado só em memória, sem save); `InteriorRuntime` lê `kind` (`NpcKinds.TryParse`/`KindsNeeded`, `Core/Avatar/NpcKinds.cs`), cria um capturador por kind só quando a cena precisa, espera no máximo 30 s e o destrói depois da captura. `"Cat"` e kinds desconhecidos são pulados (não viram adulto). Testes reais no Unity 6000.6.6f1: EditMode `NpcKindsTests` 4/4 (inclui contagem dos 15 nos 7 interiores); PlayMode `InteriorNpcPlayTests` 2/2 (`ToddlerAndBabyNpcsAreCapturedWithTheirOwnSkeleton`: 15 capturas não nulas; o teste antigo dos adultos continua passando). **Falta o item 4 no aparelho** (conferência visual), deferido para o lote único de validação em APK.

**O que falta (precisa de Unity pra verificar, por isso ainda não feito):**
1. `AvatarGpuRuntime.CaptureLook` (linha ~304) tem um guard explícito `_kind != AvatarKind.Adult: return null` — tirar esse guard (é decisão de produto registrada em comentário, não limitação técnica: o resto da classe já é genérico por `AvatarKinds.ResourceFolder(_kind)`, usado no editor pra Toddler/Baby).
2. `InteriorRuntime` hoje usa **um** `AvatarGpuRuntime` (`_avatar`, kind do jogador) pra capturar o sprite de **todo** NPC da cena. Precisa de um segundo (e terceiro, se a cena tiver os dois) `AvatarGpuRuntime`, carregado com `AvatarKind.Toddler`/`Baby`, só quando a cena tiver NPC desse kind — carregar esqueleto/atlas dos 2 kinds em toda cena seria desperdício.
3. `SpawnNpcs()`/`ToAppearance()` precisam ler o campo `"kind"` do JSON (hoje ignorado, `NpcEntry` não declara esse campo) e escolher o `AvatarGpuRuntime` certo por NPC.
4. Rodar EditMode + conferir no aparelho que os 7 interiores (`daycare_t1z2`, `toddlerbaby_t1s3`, `toddler_baby_skater_t1z3`, `res_street_t1s1`, `school_street_t1s2`, `shopboulevard_l59`, `metro_build_t1z3`) mostram os NPCs sem quebrar os adultos já existentes.

**Fora de escopo por ora (decisão explícita, não esquecimento):**
- `airport_t1s6`/`airportmetro_t1s6` (NPC tipo **Cat**, SpineType 3): precisa de `PetGpuRuntime` ligado a NPC de cena, mecanismo diferente, nada construído ainda.
- 4 ids sem fonte local (`101234`, `101249`, `101250`, `900017` em `jellybean_street`/`toystore`/`airport_t1s6`): não estão nos 896 presets de `PremadeCharactersJson_109356.txt`; sem dado pra resolver.
- Roupa (Shirt/Bottom/Shoes/Accessory) de Toddler/Baby: a fonte (`out/recon/tasks/T034/other-skins.json`) não foi investigada; os 15 NPCs vão aparecer só com cabelo/boca/sobrancelha, sem roupa.

Detalhes completos da investigação: `LOOP_STATE.md`, entrada de 2026-12-01 "NPCs: add real Toddler/Baby look data".

## 11. Backlog — ligar animação contextual (CA) às cenas (fechado por ora em 2026-12-01)
Investigação iniciada a pedido do usuário (ver seção 6, Fase 4). Sem desmontar `libil2cpp.so` (duas tentativas sofreram OOM nesta máquina), cheguei ao limite do que casamento de nome resolve.

**Estado real, medido nos 58 interiores atuais:**
- **443 de 3.801 instâncias de CA com resolução real** (334 por referência direta ao catálogo `LevelCAItemHandlerData` via T035, `status sourced`; 109 por casar o nome da classe com uma pasta real de animação do esqueleto certo, `status inferred`) — exportado em `<chave>_ca.json` (`handlers`/`inferredFolders`), mecanismo de catálogo em `Core/Avatar/SceneCAInstances.cs`, UI em `Runtime/SceneInteractionsScreen.cs` (piloto informativo, não liga a animação de verdade ainda — ver limite abaixo).
- Essa contagem só tentou resolver duas famílias (`ItemHandler`/`WithData`, via T035, e `DropAreaHandler`, por nome) — outras famílias CA que existem nos mesmos interiores (`SitAreaHandler`, `SleepAreaHandler`, `GrassAreaHandler` e afins, ~138 classes "outras" no levantamento de escopo) ainda nem foram tentadas.
- **13 classes "`DropAreaHandler`" não são handler de CA nenhum** (herdam `MonoBehaviour` puro: destruir objeto, impedir segurar item, etc.) — identificadas e excluídas, não contam como pendência.
- **28 handlers "hardcoded" (`DropAreaHandler`) continuam sem pasta resolvida**, mesmo depois de rodar os **14 esqueletos Spine reais** (adulto + Toddler/Baby/Cat/Dog/pássaro/peixe/hamster/lagarto/tartaruga/coelho/cobra/cavalo/vaca/galinha via `tools/skel_dump`, ~2.700 animações reais no total) com casamento exato E relaxado (1 palavra). Achado: pelo menos uma delas (`PointUpTalkingDropAreaHandler`) nomeia uma **animação**, não uma **pasta** — o próprio modelo "nome da classe = nome da pasta" não vale pra toda a família. Lista completa dos 28 e das pistas não confirmadas: `LOOP_STATE.md`, entradas de 2026-12-01 sobre CA.

**Atualização 2026-12-04 — item 1 feito pelos bytes (capstone, sem Ghidra/OOM):** `tools/recon_ca_droparea_bytes.py`
leu `GetFolderName()`/`GetSpineType()`/`GetAnimations()`/`.ctor` (configs `LevelCAConfig`) das classes:
**os 28 resolvidos** (pasta + SpineType + configs, toda animação conferida no esqueleto real), mais 8 dos
10 "candidatos relaxando" e os 19 antes `inferred` (5 desses estavam errados por nome, ex. `YogaMat` é
`Yoga_Exercises`). `<chave>_ca.json` ganhou `sourcedFolders`; nos 58 interiores: **334 (T035) + 1.004
(bytes) = 1.338 instâncias `sourced`**, `inferredFolders` vazio. Não promovidos: `PetInABox`/`DogInABox`
(SpineType decidido em runtime pelo animal). Evidência: `out/recon/ca_dropareas/bytes_evidence.json`;
detalhes em `LOOP_STATE.md` (2026-12-04). `GetHandlerName()` não é sobrescrito por nenhuma dessas classes
(herda de `LevelCAHandlerBase`), então não entrou.

**O que falta (pra ligar a animação de verdade, não só mostrar a lista):**
1. ~~Desmontar `GetFolderName()`/`GetHandlerName()`/`GetSpineType()` das 28 classes~~ — feito em 2026-12-04 (acima).
2. `SceneInteractionsScreen` hoje só informa; ligar de verdade precisa reconciliar `AvatarGpuRuntime` (usado no `InteriorRuntime`) com `CharacterDragController`/`PlayContextualAnimation` (de quem o mecanismo depende) - mesma pendência já registrada pra Fase 1.
3. Posição exata de cada instância na cena ainda não está disponível (precisaria do datapack original extraído de novo).

Detalhes completos: `LOOP_STATE.md`, entradas de 2026-12-01 sobre animação contextual (6 entradas, da descoberta do T035 até os 14 esqueletos).

## 12. Backlog — D5 (música de fundo por cena), aberto em 2026-12-02
Investigação iniciada a pedido do usuário (D2/D3/D5). `GameExtraSettings.backgroundMusics` (a fonte
"óbvia" pelo nome) está **confirmada vazia** nesta build (parsing manual byte a byte, não suposição -
ver `LOOP_STATE.md`). Na 1ª rodada (2026-12-02) a trilha foi casada por nome do prédio com
`PazuCore.AudioClipPaths` (`tools/scene_music_match.py`, 17/58); substituído em 2026-12-04 pela fonte real abaixo.

**Estado (atualizado 2026-12-04):** a fonte real da trilha de cada interior é a **caixa de som da
própria cena** (`PWC.Level.LevelToggleableAudio` e família, campo `_soundName`), não zona/distrito nem
nome do prédio. Confirmado na desmontagem: `OnLevelPostInit`→`SyncSound` (0x22b7cb0) toca
`_soundName` sozinho ao entrar só se `_isOn=1`; "é música" = caminho com prefixo `"Sound/Music/"`
(`PWCUtils.IsSoundNameMusic`). `tools/scene_speaker_music.py` + `tools/export_scene_music.py`
(31 testes) regeneraram os 58 `<chave>_music.json` com `source`/`level`/`autoplay`:
- **44 `level_speaker`** (trilha única; 14 tocam ao entrar, 30 só quando o jogador liga a caixa);
- **1 `level_speaker_cycle`** (`pharmacy_t1s2`, cicla `Doctor_Office_Loop_1/_2`, `track: null`);
- **13 `null`** com motivo provado: a cena não tem caixa com trilha `Sound/Music/` (casas só com
  som de clima, acampamento/yoga/basquete com loops `Sound/SFX/`, hip-hop só disco, escritório level102).
- Os 17 matches antigos por nome batem 17/17 com a caixa; `Daycare`/`Barbershop` deixaram de ser
  ambíguos (a cena usa `Daycare_Loop` e `Barbershop_Loop`). O fallback por nome continua no código,
  mas não foi usado em nenhum dos 58.

**O que falta:**
1. ~~Investigar zona/distrito~~ - resolvido pela caixa da cena (acima). Aberto só: se a música do
   mapa (`WorldManager._BGMusicName`) continua tocando dentro das 13 cenas sem caixa de música.
2. ~~`Daycare`/`Barbershop` com 2 variantes~~ - resolvido pela cena. Decisão de produto restante:
   o que fazer com `autoplay: false` (caixa desligada por padrão) e com o ciclo da farmácia.
3. Tocar a música de verdade no cliente (`InteriorRuntime` ainda não lê `<chave>_music.json` nem
   toca nada) - nada construído no lado Unity ainda, pendência igual às outras seções deste plano.
4. D2 (celular) e D3 (fala/comportamento) ainda não investigados nesta rodada.

Detalhes completos: `LOOP_STATE.md`, entradas de 2026-12-02 "D5 (música)" e 2026-12-04 "D5 (música): a trilha de cada interior vem da caixa de som".

**Atualização 2026-12-04 — item 3 feito para as caixas ligadas** (branch `par-music-play`): `InteriorRuntime` lê `<chave>_music.json` e, quando `autoplay` é verdadeiro (caixa `_isOn=1` no original, 14 interiores), toca `Sound/Music/<track>` via `BackgroundMusic`; ao sair do interior volta a trilha anterior. Caixa desligada (30) e farmácia (ciclo) não mudam a música — tocar ao ligar a caixa precisa saber qual sprite é a caixa (próxima rodada). Testes reais no Unity: EditMode `SceneMusicTests` 3/3 (os 14 têm `.ogg` em `Resources/Sound/Music`), PlayMode `InteriorMusicPlayTests` 2/2.

**Atualização 2026-12-11 — contrato do `GameSoundPlayer` (volume, loop, distância, mute) lido dos bytes**
(`tools/recon_game_sound_player_bytes.py`, 16 testes; saída `out/recon/game_sound_player/contract.json`):
- Volume por distância só no eixo X: `fator = 1 − powf(|câmera.x − som.x| · _distanceFactor / _screenExtent · 0,6; 4)`
  (`dx == 0` vira `1e-4`); `_screenExtent = aspecto · 10,24 · 0,5` (Awake). Volume aplicado =
  `clamp(fator, 0, 1) · _baseVolume`, recalculado a cada movimento da câmera (`CameraMovementClampper`);
  com `_ignoreDistance` o volume é o valor direto. `_distanceFactor` padrão 1,0.
- `Play(nome, loop=false, volume=1)`: nome vazio ou clipe ausente → log de erro e retorna 0; senão
  `loop`/`clip`, mute global, `Play()`, `SetVolume(clamp01)`, retorna a duração do clipe.
- Mute: por instância (`SetMute`) e global em todo `Play` (`PWCUtils.SyncMuteStateForSound`): clipe de
  música (`Sound/Music/`) segue `AWGameSettings.IsMusicMute`, o resto segue `IsSFXMute`.
- Persistência: restaura só loops (`isPlayingLoop`), com `volume` e `pitch` salvos, se `!_ignorePD`.
- Não decodificado: argumentos extras de `SoundManager.GetAudioClip` e os textos das mensagens de erro.
  Nada mudou no cliente Unity ainda (o `BackgroundMusic`/`UiSound` atuais não aplicam distância).

## 13. Backlog — D3 (seletor de fala), aberto em 2026-12-02
Investigação do seletor de fala (`PWC.AvatarSpeech`, issue #101). O catálogo estático existe como
texto legível já extraído (`assets/spine_textasset/TextAsset/AvatarSpeech_Character_109775.txt`,
só a variante Character/Adult, 37KB) - parser novo (`tools/parse_avatar_speech.py`, 6 testes) lê
category→subcategory→lista de frases exatamente como `AvatarSpeechDataLoader.Data` espera.

**Estado:** `out/recon/avatar_speech/character.json` - **274 frases reais, 4 idiomas (en/id/pt/es),
8 categorias de emoção** (`Statement`: Greeting/General/Happy/Loving/Angry/Sad/Tired/Confused) +
`Navigation` (General + 75 frases de `Locations`, cada uma referenciando um prédio real do mapa,
ex. "Let's visit the Natural Chic House"). As 8 animações usadas (`Track_Emojis_Talking/*`)
**confirmadas existentes no inventário real de Spine** (`out/avatar-spine-inventory.json`, 0 faltando).
`Meta` (Recent/Favorites/Search) e `Item`/`Scene` ficam vazios de propósito - preenchidos em runtime
por código (`AvatarSpeechUIMenu.TryGetCustomTextItems`), não por este catálogo estático.

**O que falta:**
1. `AvatarSpeechUIMenu`/`AvatarSpeechUICategoryItem`/`AvatarSpeechUITextItem`/`AvatarSpeechUITextBubble`
   não implementados no cliente - nada construído ainda, precisa de Unity.
2. "Recent"/"Favorites"/"Search" (Meta) precisam de um `UserData` persistido por avatar
   (`AW_AvatarSpeech_UserData_<id>`) - mecanismo de save, não de dado.
3. Variantes Toddler/Baby/pet do catálogo (`AvatarSpeech_<Kind>_*.txt`) não existem no checkout
   principal - só a de Character/Adult foi encontrada; não investigado se elas simplesmente não
   existem no jogo original ou se não foram extraídas ainda.

Detalhes completos: `LOOP_STATE.md`, entrada de 2026-12-02 "D3 (fala)".

## 14. Backlog — D2 (celular), aberto em 2026-12-02
Classificação dos 8 apps reais de `PWC.LevelPhone.ApplicationType` quanto a funcionar offline
(issue #100), por evidência real de código, não suposição: `out/recon/phone_apps_classification.json`.

| App | Offline? | Por quê |
| --- | --- | --- |
| Contacts | sim | mostra avatares da própria cena, já confirmado 100% local (D1) |
| Apps | sim | é o próprio grid/launcher de apps, navegação pura |
| Vehicles | parcial | só os veículos com `requiresPurchase=false` (os demais exigem pacote de IAP real) |
| Achievements | parcial | só `"Achievements/BuildHunts"` (local) - `SeverDependentHunts` tem dependência de servidor explícita no código (`SERVER_HUNT_DATA_KEY`, `EnsureServerHuntsLoaded`) |
| Delivery | não | fluxo de pedido/produto, decisão já registrada |
| StoreWidget | não | loja/moeda real, decisão já registrada |
| Camera | desconhecido | grava vídeo local, sem evidência de upload, mas método stripado - precisa teste no aparelho |
| BWYW | desconhecido | tarefas diárias com temporizador, pode depender de hora de servidor, não confirmado |

**O que falta:**
1. Implementar o componente `Phone`/`PhoneApplications` compartilhado no cliente - nada construído
   ainda nesta rodada (existe um `PhoneScreen.cs` inicial numa branch separada e não mesclada,
   `parity-fase1-phone-dialogue-behavior`, aguardando o usuário verificar a compilação Unity).
2. Implementar de verdade só os apps "sim" e a parte grátis dos "parcial" (Contacts, Apps, Vehicles
   grátis, Achievements/BuildHunts).
3. Testar no aparelho se Camera/BWYW realmente funcionam sem rede antes de decidir o escopo deles.
4. Validar isolamento de save por cenário (ainda não tentado).

Detalhes completos: `LOOP_STATE.md`, entrada de 2026-12-02 "D2 (celular)".

## 15. Backlog — D4, classificar os 678 itens "missing" (issue #104, aberto em 2026-12-02)
Fato confirmado por código (`tools/export_scene_items.py`): todo item "missing" já estava **ativo**
na hierarquia original - não é `GameObject.active=false`. `tools/classify_missing_items.py` (6
testes) separa por nome: **259/678 (38%) são duplicados numerados** (`Nome (1)`..`(N)`, posições
quase idênticas, sem sprite individual - padrão clutter tipo talheres numa gaveta) e **419/678
(62%) são instâncias únicas**, várias com sprite próprio já extraído mas sem uso (ex.
`Torch_Z2B5L1__Off.png`, sufixo de estado).

**O que falta:**
1. Achar o exportador exato de `<chave>.json` (renderers) do cliente e confirmar se ele checa
   `SpriteRenderer.m_Enabled` - sem isso, "oculto/condicional" continua hipótese, não fato.
2. Classificar os 419 itens únicos individualmente (essa rodada só separou por padrão de nome, não
   confirmou causa de cada um).
3. Implementar handlers reais pros itens que forem confirmados "deveria arrastar" (nenhum feito).

Detalhes completos: `LOOP_STATE.md`, entrada de 2026-12-02 "D4 (classificação missing)".

**Atualização 2026-12-04 - itens 1 e 2 FECHADOS (causa comprovada, contada por duas vias):**
1. Exportador exato achado: `tools/export_interior.py` encadeia `tools/export_world_map.py --level`
   (um row por `SpriteRenderer`; descarta em `:190-208` sprite não exportado, `m_Enabled` falso
   (`:193`), hierarquia inativa - `m_IsActive` de todos os ancestrais (`:91-99`, `:197`) -, badge,
   `Fashion_Drop`/`Iris` e qualquer nome com "night" (`:206`); **alfa/cor não filtra**, só copia
   (`:209`); máscara/sorting layer não são lidos) -> `tools/build_interior_slice.py` (clima fora de
   Clear/Rain/Snow `:52-53`, PNG ausente `:59`) -> `<chave>.json`. O arrastável vem de
   `tools/mark_interior_items.py`, que **só marca o renderer do PRÓPRIO GameObject do LevelItem**
   (`:6`, `:39`).
2. Resultado item a item (`out/recon/missing_items_cause.json`, via 1 = JSONs do pipeline;
   `out/recon/missing_items_cause_unitypy.json`, via 2 = binário da cena via UnityPy, lista de missing
   recomputada por `grade_items`; as duas concordam 678/678):
   - **662 `child_sprite_not_marked`**: o GameObject do LevelItem não tem `SpriteRenderer` próprio; o
     sprite mora num filho (`Sprite`, `OrientedGameObject`, `Front`/`Back`...) que **já é desenhado** no
     cliente, só não é marcado como arrastável.
   - **15 `spine_only_not_marked`**: item desenhado só por Spine (tesouras, fita métrica, pêndulo,
     `Lamp_16`); o esqueleto já está em `<chave>.json["animations"]["spines"]`, sem marca de item.
   - **1 `own_sprite_dropped_by_night_filter`**: `Night_Cream_L17` (farmácia) - falso positivo da
     heurística "night" de `export_world_map.py:206`.
   - Zero renderer desabilitado/alfa 0/ancestral inativo como causa; zero `LevelItem.m_Enabled=0`.
     91 itens têm filhos de estado alternativo ocultos (`__Open`, `Hanged`, `__Powder`...), mas todos
     também têm um filho visível - não é a causa. Contraprova: os **2.159** itens não-missing têm
     todos `SpriteRenderer` próprio (2.159 + 678 = 2.837 = soma dos contratos; explica o "2.159
     arrastáveis" do plano mestre).
   - Dos 419 "single": 408 filho / 10 Spine / 1 night. **A hipótese "oculto/condicional" está
     REFUTADA**: é limitação do nosso `mark_interior_items.py`, não estado do original.
3. **Continua aberto (próxima rodada):** os **678** ficam confirmados "deveria arrastar" (LevelItem
   habilitado, ativo e visível no original). Correção sugerida: em `mark_interior_items.py`, marcar o
   grupo de renderers dos descendentes do LevelItem (e o Spine), e tirar "night" do filtro de nome
   para itens; precisa de handler no cliente que arraste um GRUPO de renderers. Nada disso feito.
