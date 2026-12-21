# T026/STATE_MACHINE/02000099: evidência de escopo (#187)

- Máquina `<Start>d__229` de `iTween`; disposição registrada `unresolved_scope_pending`.
- Instâncias do dono nos assets publicados: 0.
- Método que cria a máquina: `iTween.Start` (mensagem Unity, chamada pelo motor).
- Chamadores diretos por nível: [].
- Chamadas do MoveNext por classe: {'named_game': 1, 'named_non_game': 1, 'native_runtime': 3}.
- Chamados do jogo/QA: iTween.TweenStart.

**Proposta: exclusion_candidate.** biblioteca de terceiros/depuração sem instância nos assets e sem chamador direto no binário. proposta para decisão humana; não altera a fila nem certifica ciclo de vida.

Limites: contagem de instâncias vem do dump de MonoBehaviours dos assets; objetos criados em tempo de execução (AddComponent, Instantiate de prefab carregado por nome) não aparecem nela; chamadores são só chamadas diretas B/BL; chamadas por delegate, reflexão, mensagem Unity ou SendMessage não aparecem; game_executed=false.
