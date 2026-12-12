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
