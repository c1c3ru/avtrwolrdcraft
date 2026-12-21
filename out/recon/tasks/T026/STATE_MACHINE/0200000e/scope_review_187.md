# T026/STATE_MACHINE/0200000e: evidência de escopo (#187)

- Máquina `<StartAnimations>d__34` de `VideoPacksCreator`; disposição registrada `unresolved_scope_pending`.
- Instâncias do dono nos assets publicados: 0.
- Método que cria a máquina: `VideoPacksCreator.StartAnimations`.
- Chamadores diretos por nível: [].
- Chamadas do MoveNext por classe: {'named_game': 10, 'named_non_game': 22, 'native_runtime': 21, 'unbound_indirect': 3, 'unnamed_outside_game_range_indirect_or_unbounded': 25}.
- Chamados do jogo/QA: AvatarProperty.PlayCostumeAnimations, LTDescr.setEaseLinear, LTDescr.setOnUpdate, LeanTween.move, LeanTween.value, PazuCore.SoundManager.Play, SpineObjects.PlayCostumeAnimations, VideoPacksCreator.ResetAnim.

**Proposta: exclusion_candidate.** nenhuma instância nos assets e nenhum chamador direto; possível código sem uso. proposta para decisão humana; não altera a fila nem certifica ciclo de vida.

Limites: contagem de instâncias vem do dump de MonoBehaviours dos assets; objetos criados em tempo de execução (AddComponent, Instantiate de prefab carregado por nome) não aparecem nela; chamadores são só chamadas diretas B/BL; chamadas por delegate, reflexão, mensagem Unity ou SendMessage não aparecem; game_executed=false.
