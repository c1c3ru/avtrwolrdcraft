# Nova evidência de gameplay (2026-12-11): doc + vídeos do jogo original

## Fonte

Adicionados pelo usuário em `assets/exemplo_jogo_original/` (pasta ignorada pelo Git, fora do
escopo deste commit):

- `Como funciona o Avatar World (1).pdf` — guia de 19 páginas, descrevendo tela por tela 3 vídeos
  gravados do jogo original rodando no celular (`Screenrecorder-2026-12-07-22-58-35-406.mp4` 1m28s,
  `Screenrecorder-2026-12-07-22-47-13-226.mp4` 11min, `Screenrecorder-2026-12-07-23-19-31-421.mp4`
  7m35s), além das regras já conhecidas da engenharia reversa (contratos `docs/RECON_*`).
- Os 3 `.mp4` em si (um deles duplicado: `WhatsApp Video 2026-12-11 at 10.03.12.mp4` e
  `...(1).mp4` têm o mesmo sha256/md5).

## O que o documento confirma que já estava correto

- Tela de carregamento amarela com degradê, avatar abraçando o gato e relógio com ponteiros
  girando: já implementado em `Runtime/LoadingScreen.cs`, corresponde ao vídeo.
- Fluxo Play → mundo salvo/mapa → loading → cena `Level_###`: já implementado em
  `Runtime/HomeActions.cs` / navegação existente.

## O que foi implementado agora a partir da evidência

1. **Quadra de basquete (Level_163) — pontuação e segredo.** O guia documenta a tabela da cena:
   "Acertar o arremesso vale 2 pontos" e "Fazer 3 cestas (6 pontos) revela o segredo da quadra";
   também cita o "modo de reinício" genérico das cenas (bola e placar voltam ao começo).
   - Antes: cada cesta valia 1 ponto (`_score++`), sem segredo e sem botão de reinício.
   - Agora: `Core/World/BasketballCourtState.cs` (lógica pura, testável) concentra a regra —
     2 pontos por cesta, flag `SecretRevealed` após a 3ª cesta, `Reset()`. `Runtime/
     BasketballCourtRuntime.cs` usa esse estado, mostra a mensagem `court.secret` por alguns
     segundos ao revelar o segredo, e ganhou um botão "Reiniciar quadra" (`court.reset`) que
     devolve a bola e o placar ao início sem sair da cena.
   - O "segredo" em si (o que o original realmente revela) não está documentado na evidência
     além de "revela o segredo da quadra" — a implementação mostra apenas uma mensagem; não há
     efeito visual novo inventado além disso.
   - Testes novos (puros, sem Unity): `Tests/EditMode/BasketballCourtStateTests.cs`.

2. **Diálogo "ERASE" ao apagar avatar/pet.** O guia descreve, no terceiro vídeo: "ao apagar, abre
   um diálogo rosa com o título 'ERASE', uma lixeira e um triângulo de aviso. Cancelar ou
   confirmar: um 'X' vermelho cancela e um '✓' verde confirma apagar o personagem."
   - Antes: `Runtime/AvatarSlotsScreen.cs` apagava na hora ao tocar numa entrada do seletor,
     sem segunda confirmação.
   - Agora: tocar numa entrada abre `ShowEraseConfirm` — cartão rosa, título "ERASE", ícone de
     lixeira (`Slots/delete`, já extraído), um aviso (glifo "⚠", sem arte própria extraída para
     o triângulo do original) e os botões "✕" (cancela) / "✓" (confirma). Só a confirmação chama
     a exclusão já existente em `PlayerState.DeleteHumanSlot` / `RemovePet`.
   - Sem teste novo: é só fluxo de UI (MonoBehaviour); a lógica de exclusão em si já tinha
     cobertura em `Tests/EditMode/AvatarSlotsTests.cs`, inalterada.

## O que a evidência mostra mas continua fora de escopo (decisão já registrada)

Confirma, não contradiz, as exclusões de `NOT_REPRODUCED.md`:

- Popup "Jogar junto" (HOST/JOIN) — depende de backend/matchmaking online (item 1).
- "Porta de idade" (ano de nascimento) e popup de conteúdo sazonal (ativação remota) — ligados a
  conta/configuração remota, não a gameplay local.
- Loja de gemas em R$ (pacotes 200–8500, preços reais) — dinheiro real / IAP (item 3).

## Lacunas que a evidência tornou mais concretas (não implementadas nesta rodada, para ciclos futuros)

- Editor de avatar em tela cheia com categorias só por ícone, undo/redo e aplicação imediata —
  hoje `AvatarEditorScreen.cs` é uma aproximação (miniaturas, não ícones); não mexido aqui.
- Editor de carro com cores/adesivos — **implementado em 2026-12-12** (`CarEditorScreen.cs`/
  `CarGpuRuntime.cs`/`CarMakerCatalog.cs`, PR #195), depois que o usuário baixou do Google Drive o
  split de conteúdo que faltava e a arte real do car-maker (carroceria CM01 + hub_caps/car_charm/
  roof_elements/sticker_f/sticker_full) pôde ser extraída de `resources.assets`; ver
  `docs/AVATAR_PETS_VEHICLES_PLAN.md` para o histórico completo da investigação. Editor de corpo/
  bebê com grade de silhuetas continua sem implementação.
- Interior em "modo de mobília" (mobiliar cômodos por categoria) — `InteriorRuntime.cs` existe,
  mas sem esse modo de edição.
- Tema sazonal do mapa (neve/Natal) — **implementado em 2026-12-12**. `HolidayMode.cs` ganhou
  `SnowXmasWeather = 7` e `ActiveHolidayWeather(mes)` (outubro → Halloween, novembro a janeiro →
  Natal/neve, aproximação local do que o original decide por config remota - não reproduzida); o
  botão de feriado agora aplica o clima certo conforme a data real. `tools/export_sky.py` exporta
  o gradiente de céu do clima 7 reusando a config de `snow` (confirmado no próprio
  `PWC.BackgroundSky` do original: só existem campos `_clear/_rain/_snow/_halloween`, nenhum
  `_xmas` - o jogo de fato não tem um céu próprio para o Natal, só reusa o de neve).
  `WorldMapRuntime.cs` trata `SnowXmas` igual a `Snow` para partículas/cor de fundo. Nenhuma
  decoração específica de Natal foi encontrada nos 6 mapas extraídos (nenhum `weathers:[7]` em
  `Resources/WorldSlice/*.json`) - só o céu/partículas mudam, igual ao Halloween hoje.

Cada um dos restantes é um ciclo de implementação à parte (escopo maior, alguns sem arte extraída).
