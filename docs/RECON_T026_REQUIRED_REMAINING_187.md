# T026: as 2 últimas máquinas obrigatórias pendentes (#187)

Dois filhos pendentes da T026 com disposição obrigatória não estavam em
nenhum conjunto medido antes:

| Tarefa | Máquina | Disposição | Antes |
|---|---|---|---|
| T026/STATE_MACHINE/02000698 | `LevelWeatherInteractionHandler.<OnWeatherChangeCoroutine>d__13` | required_additional_game_candidate | aceite parcial, bloqueado por U1: as duas tabelas de salto de 9 bytes não tinham sido lidas |
| T026/STATE_MACHINE/020014a6 | `LevelSkateboardItemHandlerBase.<Slide>d__69` | required_historical_169 | nunca medida (sem pasta) |

Ferramenta: `tools/recon_t026_conditional_paths.py --set required_remaining`
(caminhada com arestas de exceção, como no conjunto `scope_required`, e três
leituras novas, ligadas só neste conjunto; os conjuntos anteriores não mudam,
`--check` limpo):

1. **Switch limitado:** um `br` que segue o padrão do compilador
   (`cmp wI, #N; b.hi`, tabela em .rodata lida por `ldrb`/`ldrh`, base por
   `adr`) é seguido para cada alvo distinto das entradas 0..N, e a tabela fica
   no resultado, entrada por entrada.
2. **Zero depois de CBZ/CBNZ:** no lado em que o registro testado é zero, a
   caminhada passa a saber que ele é 0 (tirou um retorno "aberto" do clima).
3. **Chamadas virtuais:** cada `blr` que é chamada de vtable em `<>4__this` ou
   num campo dele é nomeada pelo slot `(off - 0x138) / 16` do tipo declarado,
   no censo de vtable T024 (PR #293). A classe real pode sobrescrever.

## Clima (02000698)

Sem nenhum corte: 7 desfechos, 0 desvios sem alvo, U7 resolvido.

- Estado 0: dispara o evento de **fim** do tipo em `weatherType` (campo da
  máquina, o parâmetro de `OnWeatherChangeCoroutine`), cria
  `WaitForSeconds(2.5)`, grava estado 1 e devolve true.
- Estado 1: grava −1, lê `WeatherManager` estático no deslocamento 0
  (`CurrentWeatherType` no DiffableCs; a classe vem do uso de metadados em
  0x41ad410, que decodifica como TypeInfo de `Game.World.WeatherManager`),
  dispara o evento de **início** desse tipo e devolve false.
- Outros estados: devolvem false sem efeito. Os 2 "throw" são a checagem de
  nulo de `<>4__this`.

| Valor | Estado 0 (fim, `weatherType`) | Estado 1 (início, `CurrentWeatherType`) |
|---|---|---|
| 0 Clear | `_onClearEndEvent` | `_onClearStartEvent` |
| 1 Rain | `_onRainEndEvent` | `_onRainStartEvent` |
| 2–5 (não existem no enum) | nenhum | nenhum |
| 6 Snow | `_onSnowEndEvent` | `_onSnowStartEvent` |
| 7 Snow_Xmas | `_onSnowEndEvent` | `_onSnowStartEvent` |
| 8 Halloween | `_onHalloweenEndEvent` | **`_onHalloweenEndEvent`** |

Achado: no estado 1 a entrada do Halloween carrega o deslocamento 0x58
(`_onHalloweenEndEvent`), não 0x50 (`_onHalloweenStartEvent`); nenhuma
instrução da janela lê 0x50. É o que os bytes do jogo fazem. Uma
reimplementação fiel dispara o evento de fim nas duas pontas do Halloween;
cabe à revisão decidir se registra isso como comportamento a reproduzir.

## Skate (020014a6)

Sem corte, sem truncamento: estados −2..7 mais a sonda 8; 30 desfechos
(15 yield, 8 finish, 7 throw), 513 instruções percorridas.

- Estado 0 (entrada): `ShowCAMenu`, `SetSortingOrder`, `SetParent` e o
  restante da preparação; daí vai para 1 (`yield null`, deslizando quadro a
  quadro com `LevelRamp.GetNextPointWhileFalling`), 2 ou 3 (`WaitForSeconds`),
  ou 4, 5 e 6 (`StartCoroutine`), ou termina.
- Estado 1: repete 1 ou sai para 2–6, ou termina.
- Estados 2 e 3: `ExitFromRamp` e fim.
- Estados 4, 5 e 6: inicia de novo `Slide` com `StartCoroutine`, grava 7.
- Estado 7: fim.
- Os 7 "throw" são chamadas que não retornam (checagens de nulo).

As 7 chamadas virtuais ficaram nomeadas:

| BLR | Receptor | Slot | Método |
|---|---|---:|---|
| 0x22541d8, 0x225467c | `_skateboardAnimationItemHandler` | 6 | `PlaySuitableIdle` |
| 0x2254714, 0x225479c | `_skateboardAnimationItemHandler` | 4 | `PlayRailAnimation` |
| 0x2254814, 0x2254868 | `_skateboardAnimationItemHandler` | 5 | `PlayMogglesAnimation` |
| 0x2254298 | `<>4__this` | 14 | `JumpOnLandArea` |

U8 continua, com o texto ajustado: o método é o do tipo declarado, e uma
subclasse pode sobrescrever.

## Limites

U1 (se cada chamada protegida lança), U2 (condições em dados além do estado),
U3 (efeitos dos métodos chamados) e U4 (quem cria e inicia a máquina) seguem
abertos nas duas. Evidência STATIC, `game_executed=false`. As duas tarefas
seguem `pending` até a revisão independente.
