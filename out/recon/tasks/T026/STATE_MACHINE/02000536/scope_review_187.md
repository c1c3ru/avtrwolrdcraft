# T026/STATE_MACHINE/02000536: evidência de escopo (#187)

- Máquina `<FinalizeInitCoroutine>d__38` de `StarsPass.StarsPassViewManager`; disposição registrada `unresolved_scope_pending`.
- Instâncias do dono nos assets publicados: 1.
- Método que cria a máquina: `StarsPass.StarsPassViewManager.FinalizeInitCoroutine`.
- Chamadores diretos por nível: [].
- Chamadas do MoveNext por classe: {'named_game': 3, 'named_non_game': 4, 'native_runtime': 6}.
- Chamados do jogo/QA: StarsPass.StarsPassLongBar.Init, StarsPass.StarsPassViewManager.AutoClaimReachedCurrencyGifts, StarsPass.StarsPassViewManager.HideLoadingScreen.

**Proposta: decision_needed.** evidência mista: instâncias sem gatilho achado. proposta para decisão humana; não altera a fila nem certifica ciclo de vida.

Limites: contagem de instâncias vem do dump de MonoBehaviours dos assets; objetos criados em tempo de execução (AddComponent, Instantiate de prefab carregado por nome) não aparecem nela; chamadores são só chamadas diretas B/BL; chamadas por delegate, reflexão, mensagem Unity ou SendMessage não aparecem; game_executed=false.
