# T025/HANDLER/00005600: re-medição nos bytes (#187)

- Método: `PWC.BackgroundPlanetSoundHandler.OnBeforeSceneLoadStage1` (0x06005601).
- Corpo pela FDE: 0x2069448–0x20694d4 (140 bytes); janela do metadata 0x2069448–0x20694d4 (igual).
- Tabela de exceções: 0 trechos, 0 protegidos, landing pads nenhum.

## Chamadas

| Local | Tipo | Alvo | Papel | Nome |
|---|---|---|---|---|
| 0x2069468 | call | 0x1b886e8 | ajudante do runtime | — |
| 0x2069490 | call | 0x3cc84e4 | gerenciado | UnityEngine.Component.get_gameObject |
| 0x20694ac | call | 0x1b8885c | ajudante do runtime | — |
| 0x20694c0 | call | 0x1c74b4c | gerenciado | LeanTween.cancel |

## Campos de `this`

- Lidos: 0x58 (2×).
- Gravados: 0x58 (1×).

## Caminhos

4 caminhos, 0 juntados, 35 de 35 instruções executadas.

Fins: ret 2.

## Comparação com o registro

- Chamadas que os bytes mostram e o registro não cita: nenhuma.
- Deslocamentos de `this` que o registro não cita: nenhum.
- SHA-256 da janela do registro: igual aos bytes do corpo.
- Pares local→alvo de chamada que o registro afirma: 2 conferidos, 0 sem a chamada nos bytes.
- Endereços do registro dentro do corpo que não são instrução: nenhum.

**Consistente com o registro.** Re-medição dos bytes para a revisão independente; não é a revisão independente. A tarefa segue `ready` na fila.
