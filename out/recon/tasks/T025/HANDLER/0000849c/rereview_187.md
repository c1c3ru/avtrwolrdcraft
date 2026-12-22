# T025/HANDLER/0000849c: re-medição nos bytes (#187)

- Método: `PWC.Level.LevelManager.OnBeforeSceneLoadStage3` (0x0600849d).
- Corpo pela FDE: 0x2313e70–0x2313ee0 (112 bytes); janela do metadata 0x2313e70–0x2313ee0 (igual).
- Tabela de exceções: 0 trechos, 0 protegidos, landing pads nenhum.

## Chamadas

| Local | Tipo | Alvo | Papel | Nome |
|---|---|---|---|---|
| 0x2313e94 | call | 0x1b886e8 | ajudante do runtime | — |
| 0x2313ea0 | call | 0x1b886e8 | ajudante do runtime | — |
| 0x2313ec0 | call | 0x1b8885c | ajudante do runtime | — |
| 0x2313edc | tail | 0x1b88694 | ajudante do runtime | — |

## Campos de `this`

- Lidos: nenhum.
- Gravados: nenhum.

## Caminhos

3 caminhos, 0 juntados, 28 de 28 instruções executadas.

Fins: tail_call 1.

## Comparação com o registro

- Chamadas que os bytes mostram e o registro não cita: nenhuma.
- Deslocamentos de `this` que o registro não cita: nenhum.
- SHA-256 da janela do registro: igual aos bytes do corpo.
- Pares local→alvo de chamada que o registro afirma: 0 conferidos, 0 sem a chamada nos bytes.
- Endereços do registro dentro do corpo que não são instrução: nenhum.

**Consistente com o registro.** Re-medição dos bytes para a revisão independente; não é a revisão independente. A tarefa segue `ready` na fila.
