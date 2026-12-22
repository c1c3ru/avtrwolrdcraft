# T026/STATE_MACHINE/02000536: decisão de escopo (#187)

- Máquina `<FinalizeInitCoroutine>d__38` de `StarsPass.StarsPassViewManager`.
- **Decisão: entra no escopo** (required). Motivo: o Init termina iniciando a máquina pelo nome; o dono tem instância nos assets.
- Resposta da pessoa: "Aceitar a proposta" em 2026-12-22T00:12:00Z (mensagem `cmsg_01DtHoJQYQqBitKase6Z82dbYQJzmMb3HHPbh9KoSk7HNq`).
- Instâncias do dono nos assets: 1.
- Proposta da revisão de escopo (PR #288): `decision_needed`.

## Iniciada pelo nome

`StarsPass.StarsPassViewManager.Init` carrega o literal `"FinalizeInitCoroutine"` (índice 6312, token 0xa0003151, slot 0x4349188, GOT 0x41b5070) em 0x1d4c224 e chama `MonoBehaviour.StartCoroutine(string, object)` em 0x1d4c25c.

A fila segue com `pending` / `unresolved_scope_pending`: esta decisão é registrada aqui para o passo que a aplicar.
