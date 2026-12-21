# T026/STATE_MACHINE/02000539: evidência de escopo (#187)

- Máquina `<WaitUntilStoreReady>d__0` de `StarsPass.StarsPassStoreReady`; disposição registrada `unresolved_scope_pending`.
- Instâncias do dono nos assets publicados: 0.
- Método que cria a máquina: `StarsPass.StarsPassStoreReady.WaitUntilStoreReady`.
- Chamadores diretos por nível: [["MaxDummyStarsPassData.StarsPassDataManager+<Start>d__3.MoveNext", "MaxDummyStarsPassData.StarsPassManager+<Start>d__3.MoveNext", "StarsPass.StarsPassViewManager+<Start>d__36.MoveNext"]].
- Chamadas do MoveNext por classe: {'named_game': 5, 'named_non_game': 1, 'native_runtime': 10}.
- Chamados do jogo/QA: Game.Store.StoreManager.GetStoreData, Game.Store.StoreManager.InvalidateCurrentData, Game.Store.StoreManager.IsDataReady, PazuCore.Utils.get_IsEditor.

**Proposta: required_candidate.** o dono não tem instância própria, mas é chamado (até 3 níveis) por tipo(s) com instância nos assets: MaxDummyStarsPassData.StarsPassDataManager, MaxDummyStarsPassData.StarsPassManager, StarsPass.StarsPassViewManager. proposta para decisão humana; não altera a fila nem certifica ciclo de vida.

Limites: contagem de instâncias vem do dump de MonoBehaviours dos assets; objetos criados em tempo de execução (AddComponent, Instantiate de prefab carregado por nome) não aparecem nela; chamadores são só chamadas diretas B/BL; chamadas por delegate, reflexão, mensagem Unity ou SendMessage não aparecem; game_executed=false.
