# `HomePlayButton.LoadPlayScene`: o despacho indireto em `0x2058174` sem decodificar o bloco ilegivel — 2026-11-30

> **Correcao (2026-11-30, mesmo dia da primeira versao deste doc).** O texto abaixo apresenta como achado novo o que **ja estava feito**: o handoff de 2026-11-03 (`RECON_HOME_PLAY_HANDOFF.md`) e o contrato da tarefa
> ja registravam o campo `+0x28` = `DeepLinkManager._mapLinkToLevel`, o slot 0 de `IDictionary` = `get_Item` e o mapa de 149 deep links (`out/recon/tasks/T025/DEVICE/deeplink_map_link_to_level.json`, mesmo layout, consumo de 6.028 bytes).
> O que este doc acrescenta de fato e **a reproducao independente no build 1.230**: o mapa lido por `tools/recon_deeplink_map.py` e **identico** ao anterior (149 chaves, mesmos valores), com validacao extra (todos os valores existem no enum `LevelType`).
> Tambem **nao** e a "primeira classe do T020/nullref lida com consumo exato" como dito na secao final: a leitura anterior ja usava o mesmo layout. A conclusao sobre o despacho continua sendo sustentacao estatica forte, **nao** resolucao: a identidade efetiva da interface segue sem leitura direta.
> A tarefa `T025/METHOD/5fe1bb4a25183678` foi reenviada com essa evidencia e com status parcial (ver `reports/recon/t025_homeplay_resubmit_2026-11-30/`).

Pergunta: o despacho cai num bloco de 6.390 entradas da tabela de usos que nao decodifica (`RECON_IL2CPP_USAGE_TABLE_2026-11-24.md`). Como resolver?
Resposta: **nao precisamos decodificar o bloco; precisamos do que o despacho opera.** Tres evidencias independentes do bloco:

## 1. O campo e o tipo (cpp2il + disassembly)
- No disassembly de `LoadPlayScene` (`0x205810c`): `ldr x20, [x8, #0x28]`, com `x8` = o singleton carregado do slot `0x41aeea8`.
- No `cpp2il`, `PazuCore.DeepLink.DeepLinkManager` tem exatamente **`private SerializableDictionaryBase<String, LevelType> _mapLinkToLevel; //Field offset: 0x28`**
  e a propriedade `public IDictionary<String, LevelType> MapLinkToLevel`. O offset bate.
- `SerializableDictionaryBase<TKey,TValue>` implementa `IDictionary<TKey,TValue>`. No metadata, `IDictionary`2` declara, na ordem: `get_Item, set_Item, get_Keys, get_Values, ContainsKey, Add, Remove, TryGetValue`:
  o **slot 0** do despacho (`w2 = 0` em `GetInterfaceInvokeData`) e `get_Item`.
- Logo `blr x8` em `0x2058174` e `_mapLinkToLevel[chave]`, com a chave vinda de `PlayerPrefs "pazucore_pending_deep_link"` (string lida antes) e retorno `LevelType` (`w0`).
  Isso reforca a sustentacao estatica (ja existia como candidato) com dois dados que nao dependem do bloco; o que continua nao certificado e a identidade exata do slot da interface lida no binario.

## 2. O conteudo do dicionario (lido do asset)
O dicionario e serializado em `sharedassets1.assets` (path_id 265, 6.028 bytes) e e um dos 30 casos `typetreegeneratorapi_nullref_*` do T020. Li **a mao** os bytes
(`tools/recon_deeplink_map.py`): cabecalho de MonoBehaviour (32 bytes) + 3 ints zero + lista de chaves + a mesma lista de chaves + `int[]` de valores.
- **Validacao**: consumo **exato de 6.028 de 6.028 bytes**; as duas listas de chaves sao identicas; chaves e valores tem 149 itens; os 149 valores sao todos valores validos do enum `PWC.Game.LevelType`; chaves e valores unicos.
- Resultado em `reports/recon/deeplink_map_1.230.json`: **149 deep links -> `LevelType`**, por exemplo `cabin -> Cabin_Z2B5L1 (7)`, `campsite -> Campsite_Z2B1L1 (8)`, `minibasketball -> MiniBasketball_L1 (13)`,
  `gym -> Gym_L164 (162)`, `conveniencestore -> ConvenienceStore_L167 (161)`, `basketball -> Basketball_LM1 (163)`.
- Os tres ints zero do inicio nao foram identificados (provavelmente campos da classe base `DrawableDictionary`).

## O que isso diz do comportamento
`LoadPlayScene` le o deep link pendente salvo, procura-o em `_mapLinkToLevel` e, se existe, obtem o `LevelType` do destino (a cena a carregar); caso contrario segue o caminho normal (o fluxo `World`).
Com o conteudo do dicionario conhecido, o destino de cada deep link e dado, nao suposicao. **Nao li** o que o jogo faz com o `LevelType` depois (carregamento da cena) nem a origem do `pazucore_pending_deep_link` (um link externo).

## Para o T020
Esta classe dos `typetreegeneratorapi_nullref_*` (30) foi lida com consumo exato por uma arvore montada a mao (a leitura anterior, de outra sessao, ja tinha chegado ao mesmo layout). O mesmo layout (`_keyValues`/`_keys`/`_values` do `SerializableDictionaryBase`) deve valer para as demais, mas
cada uma tem tipos de valor diferentes (strings, structs); nao tentei. Nao alterei a fila formal (a revisao independente das 77 tarefas esta em andamento).

## Limites
- Layout (3 ints + chaves + chaves + valores) inferido dos bytes de **uma** instancia no build **1.230**; o build antigo nao foi lido.
- A identidade do slot da interface continua sem leitura direta no binario; a forca da conclusao vem do offset `0x28`, do tipo do campo e da ordem de `IDictionary`.
