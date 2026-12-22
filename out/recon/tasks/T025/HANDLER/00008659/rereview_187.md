# T025/HANDLER/00008659: re-medição nos bytes (#187)

- Método: `PWC.Level.LevelMakerSwitcher.OnBeforeSceneLoadStage3` (0x0600865a).
- Corpo pela FDE: 0x233d360–0x233d4dc (380 bytes); janela do metadata 0x233d360–0x233d4dc (igual).
- Tabela de exceções: 0 trechos, 0 protegidos, landing pads nenhum.

## Chamadas

| Local | Tipo | Alvo | Papel | Nome |
|---|---|---|---|---|
| 0x233d384 | call | 0x1b886e8 | ajudante do runtime | — |
| 0x233d3c0 | call | 0x1b886e8 | ajudante do runtime | — |
| 0x233d3fc | call | 0x1b886e8 | ajudante do runtime | — |
| 0x233d428 | call | 0x1b886e8 | ajudante do runtime | — |
| 0x233d454 | call | 0x1b886e8 | ajudante do runtime | — |
| 0x233d480 | call | 0x1b886e8 | ajudante do runtime | — |
| 0x233d4a0 | call | 0x2089064 | gerenciado | PWC.WorldMakerData.WorldMakerDataManager.GetUniqueMakerLevelSceneIDSuffix |
| 0x233d4b8 | call | 0x1b8885c | ajudante do runtime | — |
| 0x233d4d8 | tail | 0x1b88694 | ajudante do runtime | — |

## Campos de `this`

- Lidos: 0x48 (1×).
- Gravados: nenhum.

## Caminhos

5 caminhos, 40 juntados, 95 de 95 instruções executadas.

Fins: tail_call 1.

## Comparação com o registro

- Chamadas que os bytes mostram e o registro não cita: nenhuma.
- Deslocamentos de `this` que o registro não cita: nenhum.
- Pares local→alvo de chamada que o registro afirma: 9 conferidos, 0 sem a chamada nos bytes.
- Endereços do registro dentro do corpo que não são instrução: nenhum.

**Consistente com o registro.** Re-medição dos bytes para a revisão independente; não é a revisão independente. A tarefa segue `ready` na fila.
