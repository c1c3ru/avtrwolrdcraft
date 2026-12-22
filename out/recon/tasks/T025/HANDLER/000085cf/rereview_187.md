# T025/HANDLER/000085cf: re-medição nos bytes (#187)

- Método: `PWC.Level.LevelNewAvatarManager.OnBeforeSceneLoadStage1` (0x060085d0).
- Corpo pela FDE: 0x2336b68–0x2336c14 (172 bytes); janela do metadata 0x2336b68–0x2336c14 (igual).
- Tabela de exceções: 0 trechos, 0 protegidos, landing pads nenhum.

## Chamadas

| Local | Tipo | Alvo | Papel | Nome |
|---|---|---|---|---|
| 0x2336b94 | call | 0x1b886e8 | ajudante do runtime | — |
| 0x2336bac | call | 0x1b8885c | ajudante do runtime | — |
| 0x2336bc4 | call | 0x3cc84e4 | gerenciado | UnityEngine.Component.get_gameObject |
| 0x2336bd0 | call | 0x3ccb244 | gerenciado | UnityEngine.GameObject.get_scene |
| 0x2336be0 | call | 0x3cdad18 | gerenciado | UnityEngine.SceneManagement.Scene.get_name |
| 0x2336bf0 | call | 0x31df55c | gerenciado | System.String.op_Inequality |
| 0x2336bfc | call | 0x2336ac0 | gerenciado | PWC.Level.LevelNewAvatarManager.RestoreDoneButtonFlagsIfReloadedBeforePostInit |
| 0x2336c10 | call | 0x1b88980 | ajudante do runtime | — |

## Campos de `this`

- Lidos: nenhum.
- Gravados: nenhum.

## Caminhos

4 caminhos, 2 juntados, 43 de 43 instruções executadas.

Fins: noreturn_call 2, ret 1.

## Comparação com o registro

- Chamadas que os bytes mostram e o registro não cita: nenhuma.
- Deslocamentos de `this` que o registro não cita: nenhum.
- Pares local→alvo de chamada que o registro afirma: 8 conferidos, 0 sem a chamada nos bytes.
- Endereços do registro dentro do corpo que não são instrução: nenhum.

**Consistente com o registro.** Re-medição dos bytes para a revisão independente; não é a revisão independente. A tarefa segue `ready` na fila.
