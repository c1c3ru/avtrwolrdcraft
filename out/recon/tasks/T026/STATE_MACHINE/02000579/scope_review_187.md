# T026/STATE_MACHINE/02000579: evidência de escopo (#187)

- Máquina `<Init>d__20` de `BWYW.PWCSkillManager`; disposição registrada `unresolved_scope_pending`.
- Instâncias do dono nos assets publicados: 1.
- Método que cria a máquina: `BWYW.PWCSkillManager.Init`.
- Chamadores diretos por nível: [["BWYW.PWCSkillManager.Start"]].
- Chamadas do MoveNext por classe: {'named_game': 8, 'native_runtime': 14}.
- Chamados do jogo/QA: BWYW.BWYWUtils.GetActiveSkillType, BWYW.BWYWUtils.GetCurrentActiveChapterNameFromSkillType, BWYW.BWYWUtils.IsAnyProgressExist, BWYW.BWYWUtils.SetActiveSkillType, PazuCore.KeychainManager.IsReady, PazuCore.PazuCloud.User.CanUseCloud.

**Proposta: required_candidate.** 1 instância(s) nos assets e a máquina é iniciada por código com chamador direto. proposta para decisão humana; não altera a fila nem certifica ciclo de vida.

Limites: contagem de instâncias vem do dump de MonoBehaviours dos assets; objetos criados em tempo de execução (AddComponent, Instantiate de prefab carregado por nome) não aparecem nela; chamadores são só chamadas diretas B/BL; chamadas por delegate, reflexão, mensagem Unity ou SendMessage não aparecem; game_executed=false.
