# T025/HANDLER/00006e43: re-medição nos bytes (#187)

- Método: `PWC.PersistentData.PersistentDataManager.OnBeforeSceneLoadStage2` (0x06006e44).
- Corpo pela FDE: 0x21e09b0–0x21e09b4 (4 bytes); janela do metadata 0x21e09b0–0x21e09b4 (igual).
- Tabela de exceções: 0 trechos, 0 protegidos, landing pads nenhum.

## Chamadas

| Local | Tipo | Alvo | Papel | Nome |
|---|---|---|---|---|
| 0x21e09b0 | tail | 0x21e09b4 | gerenciado | PWC.PersistentData.PersistentDataManager.SaveProgressInAllScenes |

## Campos de `this`

- Lidos: nenhum.
- Gravados: nenhum.

## Caminhos

1 caminhos, 0 juntados, 1 de 1 instruções executadas.

Fins: tail_call 1.

## Comparação com o registro

- Chamadas que os bytes mostram e o registro não cita: nenhuma.
- Deslocamentos de `this` que o registro não cita: nenhum.
- SHA-256 da janela do registro: igual aos bytes do corpo.
- Pares local→alvo de chamada que o registro afirma: 0 conferidos, 0 sem a chamada nos bytes.
- Endereços do registro dentro do corpo que não são instrução: nenhum.

**Consistente com o registro.** Re-medição dos bytes para a revisão independente; não é a revisão independente. A tarefa segue `ready` na fila.
