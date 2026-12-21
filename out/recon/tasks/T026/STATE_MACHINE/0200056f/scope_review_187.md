# T026/STATE_MACHINE/0200056f: evidência de escopo (#187)

- Máquina `<Init>d__67` de `BWYW.BWYWMenuManager`; disposição registrada `unresolved_scope_pending`.
- Instâncias do dono nos assets publicados: 1.
- Método que cria a máquina: `BWYW.BWYWMenuManager.Init`.
- Chamadores diretos por nível: [["BWYW.BWYWMenuManager.Start"]].
- Chamadas do MoveNext por classe: {'named_game': 21, 'named_non_game': 4, 'native_runtime': 38, 'unnamed_outside_game_range_indirect_or_unbounded': 2}.
- Chamados do jogo/QA: BWYW.BWYWGiftData.get_numOfGifts, BWYW.BWYWMenuManager.AnimateButton, BWYW.BWYWMenuManager.ChangeToTab, BWYW.BWYWMenuManager.CheckFTUE, BWYW.BWYWMenuManager.InitMenu, BWYW.BWYWMenuManager.SetupSkillsMenu, BWYW.BWYWMenuManager.SetupTimerIfNeeded, BWYW.BWYWUtils.GetActiveSkillType, BWYW.BWYWUtils.GetCurrentActiveChapterNameFromSkillType, BWYW.BWYWUtils.IsNewSkill, BWYW.BWYWUtils.SetActiveSkillType, BWYW.BWYWUtils.SetNotNewSkill, PazuCore.KeychainManager.IsReady, PazuCore.PazuCloud.User.CanUseCloud, PazuCore.SoundManager.GetCurrentClipPlayingName, PazuCore.SoundManager.Play, PazuCore.Utils.get_IsEditor.

**Proposta: required_candidate.** 1 instância(s) nos assets e a máquina é iniciada por código com chamador direto. proposta para decisão humana; não altera a fila nem certifica ciclo de vida.

Limites: contagem de instâncias vem do dump de MonoBehaviours dos assets; objetos criados em tempo de execução (AddComponent, Instantiate de prefab carregado por nome) não aparecem nela; chamadores são só chamadas diretas B/BL; chamadas por delegate, reflexão, mensagem Unity ou SendMessage não aparecem; game_executed=false.
