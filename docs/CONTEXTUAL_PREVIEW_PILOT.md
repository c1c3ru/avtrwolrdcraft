# Piloto da prévia contextual (#102)

O menu de interações do interior lista configurações resolvidas no catálogo
da própria cena e oferece **Prévia** somente para o avatar adulto pronto,
quando a faixa única da configuração e o idle existem no esqueleto carregado.
O toque executa a faixa 0 uma vez, fecha o painel e enfileira `Idle_Stand_1`.
O painel é paginado, bloqueia gestos atrás dele e não abre instâncias duplicadas.
Configurações incompatíveis ficam visíveis como indisponíveis.

A prévia não equipa, não move e não altera itens ou saves. Ela não reproduz
posições, amarração de objetos, elegibilidade por alvo, pré-animações, idle
alternativo, texturas obrigatórias, repetições ou trilhas múltiplas. Não
converte `sourcedFolders`/hipóteses de outras famílias em ações jogáveis.

## Evidência

Em `cabin_ca.json`, duas instâncias remetem a `LevelCAHatItemHandler` do
adulto. O catálogo resolve `CA/Hats/Put_On_Hat` e
`CA/Hats/Throw_On_Hat`. Os nomes e o idle constam no esqueleto versionado;
a busca real de clipes é feita no runtime. Três testes da política passaram
em .NET fora do Unity. Isso não reproduz a renderização nem o toque.

## Aceite em Unity/Android

No piloto cabin, abrir Interações com o adulto pronto, testar as duas
prévias, observar retorno ao idle e verificar que nenhum objeto ou save mudou.
Testar voltar, reabrir, caminhar durante a prévia e trocar de cena sem menu
órfão. Validar que outro tipo de avatar, clipe ausente e configs complexas
não oferecem prévia. Cobrir uso em outro interior antes de expandir o piloto.

A interação real ainda exige contratos por família: avatar, item/posição,
condições, cancelamento, idle e validação diferencial no aparelho.

## Os quatro eixos do catálogo completo (#197)

A [classificação](../out/recon/contextual_animation_catalog_axes.json) cruza
os 974 handlers e 3150 configs do catálogo inteiro (`ca-catalog.json`, não só
cabin) contra os quatro eixos que a interação real precisa, confirmando com
números reais o que este piloto deliberadamente não cobre:

- **Interação com objetos**: 487 handlers têm `boneName` preenchido (osso do
  avatar onde algo é preso), com 10 valores distintos — `Hold_Point_L`,
  `Hold_Point_R`, `Cart`, `Trolley`, `Kite_Holder` entre eles. Não são mãos
  vazias; é o avatar segurando um objeto real do mundo.
- **Elegibilidade**: `spineType` por handler cobre 828 Character, 86 Toddler,
  23 Dog, 8+7+7+2+1 em cinco tipos (5/8/11/15/16) sem esqueleto extraído —
  `ContextualAnimationRules.SpineKind`/`HasCAPrefix` já cobrem só os seis
  tipos com esqueleto conhecido; os cinco restantes seguem sem cobertura, não
  por decisão, por falta de dado.
- **Transições**: raras no catálogo inteiro — 1 config com `preAnimation`,
  21 com `alternateIdleAnimation`, 6 com `keepCurrentAnimation`, 13 com
  `isDisableOtherAnimations`. `ContextualAnimationRules.CAPlayType` já modela
  os estados (`PlayingPreAnimation`/`PlayingAlternateIdle`), mas nenhuma
  classe do client ainda lê esses quatro campos do catálogo.
- **Variantes**: 819 dos 974 handlers (84%) têm mais de uma config — a
  maioria das interações reais já é multi-variante, não a exceção como o
  piloto (duas configs em cabin) sugere isoladamente.

Isso não implementa nenhuma das quatro coisas; só documenta a escala real do
que falta, pra priorizar antes de expandir o piloto além de cabin.

## Elegibilidade por tipo de avatar (#219, etapa 1)

`CAEligibilityRules` (`Core/Avatar/CAEligibility.cs`) decide se uma interação
contextual da cena é oferecida ao avatar atual. Ela só é oferecida quando o
`spineType` do handler é o do avatar (adulto 1, criança 13, bebê 2) e esse
tipo tem esqueleto extraído. Handlers dos tipos 0, 5, 8, 11, 15 e 16 nunca são
oferecidos, sem palpite. O menu de interações passa a listar só as elegíveis
e, quando nenhuma é, informa quantas são de outro tipo de avatar.

Nos 58 interiores exportados há 136 entradas de handler: 127 do adulto, 7 da
criança, 1 do gato e 1 do cachorro. Com o adulto, as 9 restantes (em
`ballet`, `countryclubstreet_l187`, `hospital_t1s4`, `jellybean_street` e
`yoga_build_t1s3`) saem da lista em vez de aparecer como indisponíveis.

A prévia continua só no adulto e com as mesmas restrições. Isso não implementa
variantes, transições nem objeto preso ao osso (etapas 2 a 4 da #219).
Testes: `CAEligibilityTests` (6) e `SceneCAPreviewTests` (3) passam no harness
.NET fora do Unity. Falta o aceite em Unity/Android: abrir Interações com
adulto e criança num interior misto (por exemplo `hospital_t1s4`) e conferir
a lista e a mensagem.

## Páginas por animação (#219, etapa 2)

Lido nos bytes da 1.227 com `tools/recon_disasm.py`:

- `LevelContextualAnimationMenu.InitPages` (`0x2133520`) cria `Page(menu, caHandler)`
  para cada handler e coloca as configs desse handler em ordem; quando a página
  chega ao máximo, abre outra do mesmo handler. Variantes de handlers diferentes
  nunca dividem página. O índice de cada config (`LevelCAConfig.index`, `+0x28`)
  recebe a posição na lista do handler.
- `GetMaxAnimationItemsPerPage` (`0x213543c`) devolve 7 quando o alvo é
  `ILevelAvatar` (`LevelCharacter`, `LevelToddler`, `LevelBaby`), 6 quando é
  `LevelAnimal` e 0, com o log "Selected target is not alive!", quando o alvo
  não está vivo.
- `LevelCAHandlerBase.IsSingleCAInMenu` devolve `false`; nos handlers com dados
  (`LevelCAHandlerWithData`, `0x2246050`) devolve `Data.IsSingleCA`. Onde o menu
  usa esse valor não foi lido; fica fora desta etapa.

`CAMenuPages` (`Core/Avatar/CAMenuPages.cs`) reproduz a paginação, e o menu de
interações passa a mostrar uma página por handler, com até 7 variantes para os
avatares humanos. Nos 58 interiores exportados, o adulto tem 127 handlers com
351 variantes, nenhum com mais de 7: antes eram 51 páginas misturando
animações, agora são 127, uma por animação.

Não reproduzido: a ordem dos handlers (o original percorre a lista do alvo do
último para o primeiro, e a lista do cliente vem de outra fonte), categorias,
miniaturas, a página inicial e `IsSingleCAInMenu`. Testes: `CAMenuPagesTests`
(5) no harness .NET, 49 no total. O teste em Unity e no aparelho fica para
depois: abrir Interações na cabana e no hospital e conferir uma animação por
página e a navegação entre páginas.
