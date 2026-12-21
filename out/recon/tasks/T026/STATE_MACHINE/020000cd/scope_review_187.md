# T026/STATE_MACHINE/020000cd: evidência de escopo (#187)

- Máquina `<FollowCoroutine>d__10` de `LevelLockPositionItemHandler`; disposição registrada `unresolved_scope_pending`.
- Instâncias do dono nos assets publicados: 10.
- Método que cria a máquina: `LevelLockPositionItemHandler.FollowCoroutine`.
- Chamadores diretos por nível: [].
- Chamadas do MoveNext por classe: {'named_game': 1, 'native_runtime': 2}.
- Chamados do jogo/QA: LevelLockPositionItemHandler.ChangePosition.

**Proposta: decision_needed.** evidência mista: instâncias sem gatilho achado. proposta para decisão humana; não altera a fila nem certifica ciclo de vida.

Limites: contagem de instâncias vem do dump de MonoBehaviours dos assets; objetos criados em tempo de execução (AddComponent, Instantiate de prefab carregado por nome) não aparecem nela; chamadores são só chamadas diretas B/BL; chamadas por delegate, reflexão, mensagem Unity ou SendMessage não aparecem; game_executed=false.
