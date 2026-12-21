# T026/STATE_MACHINE/02000028: evidência de escopo (#187)

- Máquina `<ThrowDogBall>d__11` de `LevelCADogBallHandler`; disposição registrada `unresolved_scope_pending`.
- Instâncias do dono nos assets publicados: 1.
- Método que cria a máquina: `LevelCADogBallHandler.ThrowDogBall`.
- Chamadores diretos por nível: [["LevelCADogBallHandler.OnAnimationEvent"]].
- Chamadas do MoveNext por classe: {'named_game': 7, 'named_non_game': 13, 'native_runtime': 19, 'unbound_indirect': 1, 'unnamed_outside_game_range_indirect_or_unbounded': 3}.
- Chamados do jogo/QA: LTDescr.get_id, LTDescr.setOnComplete, LTDescr.setOnUpdate, LeanTween.value, PWC.Level.LevelAnimal.ReturnToIdleAnimation, PWC.Level.LevelItem.SetSortingOrder, PWC.PWCUtils.TryCancelTween.

**Proposta: required_candidate.** 1 instância(s) nos assets e a máquina é iniciada por código com chamador direto. proposta para decisão humana; não altera a fila nem certifica ciclo de vida.

Limites: contagem de instâncias vem do dump de MonoBehaviours dos assets; objetos criados em tempo de execução (AddComponent, Instantiate de prefab carregado por nome) não aparecem nela; chamadores são só chamadas diretas B/BL; chamadas por delegate, reflexão, mensagem Unity ou SendMessage não aparecem; game_executed=false.
