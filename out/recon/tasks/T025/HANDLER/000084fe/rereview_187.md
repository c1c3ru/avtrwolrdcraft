# T025/HANDLER/000084fe: re-medição nos bytes (#187)

- Método: `PWC.Level.LevelScreenshotManager.OnBeforeSceneLoad` (0x060084ff).
- Corpo pela FDE: 0x231979c–0x23197a0 (4 bytes); janela do metadata 0x231979c–0x23197a0 (igual).
- Tabela de exceções: 0 trechos, 0 protegidos, landing pads nenhum.

## Chamadas

| Local | Tipo | Alvo | Papel | Nome |
|---|---|---|---|---|
| 0x231979c | tail | 0x23197a0 | gerenciado | PWC.Level.LevelScreenshotManager.TakeScreenshot |

## Campos de `this`

- Lidos: nenhum.
- Gravados: nenhum.

## Caminhos

1 caminhos, 0 juntados, 1 de 1 instruções executadas.

Fins: tail_call 1.

## Comparação com o registro

- Chamadas que os bytes mostram e o registro não cita: nenhuma.
- Deslocamentos de `this` que o registro não cita: nenhum.
- Pares local→alvo de chamada que o registro afirma: 0 conferidos, 0 sem a chamada nos bytes.
- Endereços do registro dentro do corpo que não são instrução: nenhum.

**Consistente com o registro.** Re-medição dos bytes para a revisão independente; não é a revisão independente. A tarefa segue `ready` na fila.
