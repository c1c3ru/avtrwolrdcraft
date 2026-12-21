# T026/STATE_MACHINE/02000574: evidência de escopo (#187)

- Máquina `<LevelUpCoroutine>d__31` de `BWYW.BWYWSkillLevelProgressBarManager`; disposição registrada `unresolved_scope_pending`.
- Instâncias do dono nos assets publicados: 2.
- Método que cria a máquina: `BWYW.BWYWSkillLevelProgressBarManager.LevelUpCoroutine`.
- Chamadores diretos por nível: [["BWYW.BWYWMenuManager.OnTaskClaim", "BWYW.BWYWSkillLevelProgressBarManager.LevelUp"]].
- Chamadas do MoveNext por classe: {'named_game': 16, 'named_non_game': 23, 'native_runtime': 22, 'unbound_indirect': 1}.
- Chamados do jogo/QA: BWYW.BWYWSkillLevel.IncrementLevel, BWYW.BWYWSkillLevelProgressBarManager.AnimateProgress, BWYW.BWYWUtils.IsSkillOneDayBeforeLastDay, LTDescr.setEaseInBack, LTDescr.setEaseOutBack, LeanTween.move, LeanTween.moveX, LeanTween.scale, PWC.LevelPhone.DeliveryApp.DeliveryProgressBar.ShowProgress.

**Proposta: required_candidate.** 2 instância(s) nos assets e a máquina é iniciada por código com chamador direto. proposta para decisão humana; não altera a fila nem certifica ciclo de vida.

Limites: contagem de instâncias vem do dump de MonoBehaviours dos assets; objetos criados em tempo de execução (AddComponent, Instantiate de prefab carregado por nome) não aparecem nela; chamadores são só chamadas diretas B/BL; chamadas por delegate, reflexão, mensagem Unity ou SendMessage não aparecem; game_executed=false.
