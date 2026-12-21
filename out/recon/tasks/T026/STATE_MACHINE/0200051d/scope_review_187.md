# T026/STATE_MACHINE/0200051d: evidência de escopo (#187)

- Máquina `<SpawnStarsAndMoveToRandomPositions>d__5` de `StarsPass.StarsAnimationUtils`; disposição registrada `unresolved_scope_pending`.
- Instâncias do dono nos assets publicados: 0.
- Método que cria a máquina: `StarsPass.StarsAnimationUtils.SpawnStarsAndMoveToRandomPositions`.
- Chamadores diretos por nível: [["StarsPass.StarsAnimationManager.SpawnStars"], ["StarsPass.StarsAnimationManager.PlayStarsAnim"], ["Game.Store.StorePackItemCurrency.<OnClickWhileClaimable>b__6_1"]].
- Chamadas do MoveNext por classe: {'named_game': 3, 'named_non_game': 2, 'native_runtime': 15, 'unbound_indirect': 2, 'unnamed_outside_game_range_indirect_or_unbounded': 3}.
- Chamados do jogo/QA: LTDescr.setEase, LeanTween.move, StarsPass.StarsAnimationUtils.FindValidRandomPosition.

**Proposta: required_candidate.** o dono não tem instância própria, mas é chamado (até 3 níveis) por tipo(s) com instância nos assets: Game.Store.StorePackItemCurrency, StarsPass.StarsAnimationManager. proposta para decisão humana; não altera a fila nem certifica ciclo de vida.

Limites: contagem de instâncias vem do dump de MonoBehaviours dos assets; objetos criados em tempo de execução (AddComponent, Instantiate de prefab carregado por nome) não aparecem nela; chamadores são só chamadas diretas B/BL; chamadas por delegate, reflexão, mensagem Unity ou SendMessage não aparecem; game_executed=false.
