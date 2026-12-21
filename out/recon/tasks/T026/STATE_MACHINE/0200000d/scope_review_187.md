# T026/STATE_MACHINE/0200000d: evidência de escopo (#187)

- Máquina `<Start>d__32` de `VideoPacksCreator`; disposição registrada `unresolved_scope_pending`.
- Instâncias do dono nos assets publicados: 0.
- Método que cria a máquina: `VideoPacksCreator.Start` (mensagem Unity, chamada pelo motor).
- Chamadores diretos por nível: [].
- Chamadas do MoveNext por classe: {'named_game': 4, 'named_non_game': 6, 'native_runtime': 10}.
- Chamados do jogo/QA: PazuCore.SoundManager.Stop, PazuCore.Utils.get_IsEditor, VideoPacksCreator.ResetItemsAndAvatars, VideoPacksCreator.SyncAvatars.

**Proposta: exclusion_candidate.** o dono não tem instância nos assets, então a mensagem Unity que inicia a máquina não roda a partir dos assets publicados (pode ser adicionado em tempo de execução). proposta para decisão humana; não altera a fila nem certifica ciclo de vida.

Limites: contagem de instâncias vem do dump de MonoBehaviours dos assets; objetos criados em tempo de execução (AddComponent, Instantiate de prefab carregado por nome) não aparecem nela; chamadores são só chamadas diretas B/BL; chamadas por delegate, reflexão, mensagem Unity ou SendMessage não aparecem; game_executed=false.
