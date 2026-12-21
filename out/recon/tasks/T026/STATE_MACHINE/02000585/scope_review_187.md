# T026/STATE_MACHINE/02000585: evidência de escopo (#187)

- Máquina `<AnimateCoroutine>d__8` de `BWYW.BWYWSkillLevel`; disposição registrada `unresolved_scope_pending`.
- Instâncias do dono nos assets publicados: 2.
- Método que cria a máquina: `BWYW.BWYWSkillLevel.AnimateCoroutine`.
- Chamadores diretos por nível: [["BWYW.BWYWSkillLevel.IncrementLevel"], ["BWYW.BWYWSkillLevel.IncrementLevelFromInspector", "BWYW.BWYWSkillLevelProgressBarManager+<LevelUpCoroutine>d__31.MoveNext"]].
- Chamadas do MoveNext por classe: {'named_game': 4, 'named_non_game': 16, 'native_runtime': 10, 'unbound_indirect': 3}.
- Chamados do jogo/QA: LeanTween.rotateZ, LeanTween.scale.

**Proposta: required_candidate.** 2 instância(s) nos assets e a máquina é iniciada por código com chamador direto. proposta para decisão humana; não altera a fila nem certifica ciclo de vida.

Limites: contagem de instâncias vem do dump de MonoBehaviours dos assets; objetos criados em tempo de execução (AddComponent, Instantiate de prefab carregado por nome) não aparecem nela; chamadores são só chamadas diretas B/BL; chamadas por delegate, reflexão, mensagem Unity ou SendMessage não aparecem; game_executed=false.
