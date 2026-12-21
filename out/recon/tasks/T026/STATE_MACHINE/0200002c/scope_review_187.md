# T026/STATE_MACHINE/0200002c: evidência de escopo (#187)

- Máquina `<ThrowFrisbee>d__12` de `LevelCAFrisbeeItemHandler`; disposição registrada `unresolved_scope_pending`.
- Instâncias do dono nos assets publicados: 2.
- Método que cria a máquina: `LevelCAFrisbeeItemHandler.ThrowFrisbee`.
- Chamadores diretos por nível: [["LevelCAFrisbeeItemHandler.OnAnimationBegin"]].
- Chamadas do MoveNext por classe: {'named_game': 8, 'named_non_game': 22, 'native_runtime': 44, 'plt_import': 2, 'unbound_indirect': 1, 'unnamed_outside_game_range_indirect_or_unbounded': 8}.
- Chamados do jogo/QA: LTDescr.get_id, LTDescr.setOnComplete, LTDescr.setOnUpdate, LeanTween.value, PWC.Level.LevelItem.SetSortingOrder, PWC.PWCUtils.GetRandomNumberInRange, PWC.PWCUtils.TryCancelTween.

**Proposta: required_candidate.** 2 instância(s) nos assets e a máquina é iniciada por código com chamador direto. proposta para decisão humana; não altera a fila nem certifica ciclo de vida.

Limites: contagem de instâncias vem do dump de MonoBehaviours dos assets; objetos criados em tempo de execução (AddComponent, Instantiate de prefab carregado por nome) não aparecem nela; chamadores são só chamadas diretas B/BL; chamadas por delegate, reflexão, mensagem Unity ou SendMessage não aparecem; game_executed=false.
