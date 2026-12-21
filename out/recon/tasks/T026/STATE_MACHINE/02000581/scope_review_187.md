# T026/STATE_MACHINE/02000581: evidência de escopo (#187)

- Máquina `<Start>d__10` de `BWYW.BWYWProgressStickerManager`; disposição registrada `unresolved_scope_pending`.
- Instâncias do dono nos assets publicados: 1.
- Método que cria a máquina: `BWYW.BWYWProgressStickerManager.Start` (mensagem Unity, chamada pelo motor).
- Chamadores diretos por nível: [].
- Chamadas do MoveNext por classe: {'named_game': 11, 'named_non_game': 9, 'native_runtime': 9, 'unbound_indirect': 3}.
- Chamados do jogo/QA: BWYW.BWYWUtils.GetCurrentActiveChapterNameFromSkillType, BWYW.BWYWUtils.GetTotalXPInADay, BWYW.BWYWUtils.GetUserSkillData, BWYW.BWYWUtils.HasUnclaimedGift, BWYW.BWYWUtils.HasUnclaimedTask, BWYW.BWYWUtils.IsSkillLastDay, BWYW.SkillData.GetCurrentDay, BWYW.SkillData.IsSkillFinished, PWC.LevelPhone.DeliveryApp.DeliveryProgressBar.ShowProgress, PazuCore.Utils.get_IsEditor.

**Proposta: required_candidate.** 1 instância(s) nos assets e a máquina é iniciada por mensagem Unity chamada pelo motor. proposta para decisão humana; não altera a fila nem certifica ciclo de vida.

Limites: contagem de instâncias vem do dump de MonoBehaviours dos assets; objetos criados em tempo de execução (AddComponent, Instantiate de prefab carregado por nome) não aparecem nela; chamadores são só chamadas diretas B/BL; chamadas por delegate, reflexão, mensagem Unity ou SendMessage não aparecem; game_executed=false.
