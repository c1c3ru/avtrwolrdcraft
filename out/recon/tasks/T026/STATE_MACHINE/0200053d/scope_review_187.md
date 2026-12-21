# T026/STATE_MACHINE/0200053d: evidência de escopo (#187)

- Máquina `<Start>d__3` de `MaxDummyStarsPassData.StarsPassDataManager`; disposição registrada `unresolved_scope_pending`.
- Instâncias do dono nos assets publicados: 1.
- Método que cria a máquina: `MaxDummyStarsPassData.StarsPassDataManager.Start` (mensagem Unity, chamada pelo motor).
- Chamadores diretos por nível: [].
- Chamadas do MoveNext por classe: {'named_game': 2, 'native_runtime': 2}.
- Chamados do jogo/QA: StarsPass.StarsPassStoreReady.WaitUntilStoreReady, StarsPass.StarsPassViewManager.Init.

**Proposta: required_candidate.** 1 instância(s) nos assets e a máquina é iniciada por mensagem Unity chamada pelo motor. proposta para decisão humana; não altera a fila nem certifica ciclo de vida.

Limites: contagem de instâncias vem do dump de MonoBehaviours dos assets; objetos criados em tempo de execução (AddComponent, Instantiate de prefab carregado por nome) não aparecem nela; chamadores são só chamadas diretas B/BL; chamadas por delegate, reflexão, mensagem Unity ou SendMessage não aparecem; game_executed=false.
