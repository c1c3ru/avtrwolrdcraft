# T026/STATE_MACHINE/020000cd: decisão de escopo (#187)

- Máquina `<FollowCoroutine>d__10` de `LevelLockPositionItemHandler`.
- **Decisão: entra no escopo** (required). Motivo: o jogo inicia a máquina pelo nome quando um item é arrastado; o dono tem instâncias nos assets.
- Resposta da pessoa: "Aceitar a proposta" em 2026-12-22T00:12:00Z (mensagem `cmsg_01DtHoJQYQqBitKase6Z82dbYQJzmMb3HHPbh9KoSk7HNq`).
- Instâncias do dono nos assets: 10.
- Proposta da revisão de escopo (PR #288): `decision_needed`.

## Iniciada pelo nome

`LevelLockPositionItemHandler.OnBeginDragAction` carrega o literal `"FollowCoroutine"` (índice 6399, token 0xa00031ff, slot 0x4349438, GOT 0x41cbe78) em 0x20e9780 e chama `MonoBehaviour.StartCoroutine(string, object)` em 0x20e97ac.

A fila segue com `pending` / `unresolved_scope_pending`: esta decisão é registrada aqui para o passo que a aplicar.
