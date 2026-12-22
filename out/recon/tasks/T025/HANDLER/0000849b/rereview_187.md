# T025/HANDLER/0000849b: re-medição nos bytes (#187)

- Método: `PWC.Level.LevelManager.OnBeforeSceneLoadStage2` (0x0600849c).
- Corpo pela FDE: 0x2313e64–0x2313e70 (12 bytes); janela do metadata 0x2313e64–0x2313e70 (igual).
- Tabela de exceções: 0 trechos, 0 protegidos, landing pads nenhum.

## Chamadas

| Local | Tipo | Alvo | Papel | Nome |
|---|---|---|---|---|

## Campos de `this`

- Lidos: nenhum.
- Gravados: 0x3a (1×).

## Caminhos

1 caminhos, 0 juntados, 3 de 3 instruções executadas.

Fins: ret 1.

## Comparação com o registro

- Chamadas que os bytes mostram e o registro não cita: nenhuma.
- Deslocamentos de `this` que o registro não cita: nenhum.
- SHA-256 da janela do registro: igual aos bytes do corpo.
- Pares local→alvo de chamada que o registro afirma: 0 conferidos, 0 sem a chamada nos bytes.
- Endereços do registro dentro do corpo que não são instrução: nenhum.

**Consistente com o registro.** Re-medição dos bytes para a revisão independente; não é a revisão independente. A tarefa segue `ready` na fila.
