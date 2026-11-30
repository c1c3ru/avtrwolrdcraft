# `ClothesDropUtils.EnsureData` lido (e uma correcao no nosso `drops.json`) — 2026-11-30

Leitura estatica (Capstone) de `ClothesDropUtils.EnsureData` (`0x2248e84`, 313 instrucoes), fechando o item que ficou aberto em `RECON_T025_BODY_BOUNDS_2026-11-23.md`.

## O que o metodo faz
1. Guarda de uma execucao so: se o dicionario estatico `levelToClothesDropMapDictionary` ja existe e e nao vazio (chamada com `MethodInfo` do dicionario cujo retorno nao nulo faz sair), retorna.
2. Cria `new Dictionary<LevelType, ClothesDropDataMap>()` e o guarda no estatico.
3. Para **cada valor do enum `PWC.Game.LevelType`** (`typeof(LevelType)` -> `Enum.GetValues` -> `IEnumerator`):
   `path = "Level/ClothesDropSystemMap/ClothesDropMap_" + valor.ToString()`; carrega com `Resources.Load` (pelo `typeof(ClothesDropDataMap)` na tabela de tipos); se o resultado nao e nulo
   (`UnityEngine.Object` comparado com null), adiciona `dicionario[valor] = mapa`.
4. Descarta o enumerador (`IDisposable`).
Ou seja: **qualquer valor do `LevelType` cujo asset `ClothesDropMap_<NomeDoEnum>` exista em `Resources/Level/ClothesDropSystemMap/` vira uma loja com drops.** Nao ha lista fixa de lojas no codigo.
(Alguns chamados nao tem nome na tabela: `String.Concat` e o `Dictionary.Add` foram identificados pela posicao na sequencia, nao por anotacao. A sequencia carregar -> comparar com null -> adicionar e a mais simples que bate com o fluxo.)

## Confirmacao cruzada
Os seis mapas que extraimos chamam-se `ClothesDropMap_<X>` e `<X>` e exatamente o **nome** de um valor do enum `LevelType`:
`Fashionshop_L2 = 20`, `Kawaiishop_L5 = 21`, `ShoeShopBrand_L26 = 39`, `ShoesAndBags_Store_L121 = 122`, `KPopStore_L126 = 124`, `EveningStore_L107 = 134`.
O sufixo `_L<n>` faz parte do nome; **nao e o valor do enum**. (O `LevelType` tem 230 entradas; so 6 tem mapa de drops.)

## Correcao no nosso dado
`tools/export_clothes_drops.py` gravava `levelType` com o numero do sufixo (2, 5, 26...), que estava errado. Agora le o enum do `cpp2il` e grava o valor real (20, 21, 39, 122, 124, 134) e acrescenta `levelTypeName`.
Os drops e as pecas nao mudaram (conferido por comparacao com o JSON anterior). O campo `levelType` nao e usado pela logica do cliente; o campo novo `levelTypeName` e ignorado pelo `JsonUtility`.
Nao rodei os testes do Unity: so mudaram dois campos numericos/texto de um recurso que nenhum codigo le.

## No 1.230
`EnsureData` tem a **mesma impressao digital** (313 instrucoes, normalizadas) no build antigo e no instalado: nada mudou.

## Para o cliente
Nada a mudar no comportamento. A leitura confirma que o conjunto de lojas e dirigido por dados (um asset por valor do enum) e que o nosso painel, que lista as 6 lojas encontradas, cobre o que existe.
