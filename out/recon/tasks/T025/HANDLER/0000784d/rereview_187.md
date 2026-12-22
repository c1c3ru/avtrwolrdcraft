# T025/HANDLER/0000784d: re-medição nos bytes (#187)

- Método: `PWC.Level.LevelKillArea.OnBeforeSceneLoadStage1` (0x0600784e).
- Corpo pela FDE: 0x22855a4–0x228582c (648 bytes); janela do metadata 0x22855a4–0x228582c (igual).
- Tabela de exceções: 16 trechos, 11 protegidos, landing pads 0x228579c, 0x22857a0, 0x22857a4, 0x22857a8, 0x22857ac, 0x22857b0, 0x22857b4, 0x22857b8, 0x22857fc, 0x2285828.

## Chamadas

| Local | Tipo | Alvo | Papel | Nome |
|---|---|---|---|---|
| 0x22855cc | call | 0x1b886e8 | ajudante do runtime | — |
| 0x22855d8 | call | 0x1b886e8 | ajudante do runtime | — |
| 0x22855e4 | call | 0x1b886e8 | ajudante do runtime | — |
| 0x22855f0 | call | 0x1b886e8 | ajudante do runtime | — |
| 0x22855fc | call | 0x1b886e8 | ajudante do runtime | — |
| 0x2285608 | call | 0x1b886e8 | ajudante do runtime | — |
| 0x2285614 | call | 0x1b886e8 | ajudante do runtime | — |
| 0x228563c | call | 0x1b886e8 | ajudante do runtime | — |
| 0x2285674 | call | 0x1b8885c | ajudante do runtime | — |
| 0x2285680 | call | 0x236c690 | gerenciado | PWC.Level.Maker.LevelMakerItemsCategoriesData.GetData |
| 0x22856a4 | call | 0x2cf12b4 | gerenciado | — |
| 0x22856d0 | call | 0x29c0b20 | gerenciado | — |
| 0x22856e8 | call | 0x1b8885c | ajudante do runtime | — |
| 0x22856f8 | call | 0x3ccb8d8 | gerenciado | UnityEngine.Object.op_Equality |
| 0x228570c | call | 0x22fa6b0 | gerenciado | PWC.Level.LevelItem.GetPDPrefabGuid |
| 0x2285720 | call | 0x236c904 | gerenciado | PWC.Level.Maker.LevelMakerItemsCategoriesData.IsMenuContainsPrefab |
| 0x2285734 | call | 0x232b9ac | gerenciado | PWC.Level.LevelUtils.DestroyLevelItem |
| 0x228574c | call | 0x29c0b1c | gerenciado | — |
| 0x2285778 | call | 0x3379f00 | gerenciado | System.Array.Clear |
| 0x2285790 | call | 0x1b88980 | ajudante do runtime | — |
| 0x2285794 | call | 0x1b88980 | ajudante do runtime | — |
| 0x2285798 | call | 0x1b88980 | ajudante do runtime | — |
| 0x22857c8 | call | 0x3f939e0 | importação | import:__cxa_begin_catch |
| 0x22857d0 | call | 0x3f939f0 | importação | import:__cxa_end_catch |
| 0x22857e4 | call | 0x29c0b1c | gerenciado | — |
| 0x22857f0 | call | 0x1b88978 | ajudante do runtime | — |
| 0x2285810 | call | 0x29c0b1c | gerenciado | — |
| 0x228581c | call | 0x1c4d150 | ajudante do runtime | — |
| 0x2285824 | call | 0x1b88978 | ajudante do runtime | — |
| 0x2285828 | call | 0x1914dc0 | ajudante do runtime | — |

## Campos de `this`

- Lidos: 0x118 (2×).
- Gravados: nenhum.

## Caminhos

95 caminhos, 159 juntados, 162 de 162 instruções executadas.

Fins: loop_bound 4, noreturn_call 4, ret 4.

## Comparação com o registro

- Chamadas que os bytes mostram e o registro não cita: nenhuma.
- Deslocamentos de `this` que o registro não cita: nenhum.
- Pares local→alvo de chamada que o registro afirma: 27 conferidos, 0 sem a chamada nos bytes.
- Endereços do registro dentro do corpo que não são instrução: nenhum.

**Consistente com o registro.** Re-medição dos bytes para a revisão independente; não é a revisão independente. A tarefa segue `ready` na fila.
