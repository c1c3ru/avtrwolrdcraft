# T025/HANDLER/00006999: re-medição nos bytes (#187)

- Método: `PWC.AvatarSpeech.AvatarSpeechUIMenu.OnBeforeSceneLoadStage1` (0x0600699a).
- Corpo pela FDE: 0x2194904–0x2194908 (4 bytes); janela do metadata 0x2194904–0x2194908 (igual).
- Tabela de exceções: 0 trechos, 0 protegidos, landing pads nenhum.

## Chamadas

| Local | Tipo | Alvo | Papel | Nome |
|---|---|---|---|---|
| 0x2194904 | tail | 0x2194864 | gerenciado | PWC.AvatarSpeech.AvatarSpeechUIMenu.TrySaveUserDataToFile |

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
