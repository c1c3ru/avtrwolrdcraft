# T026/STATE_MACHINE/020000b5: evidência de escopo (#187)

- Máquina `<readInfo>d__188` de `Reporter`; disposição registrada `unresolved_scope_pending`.
- Instâncias do dono nos assets publicados: 0.
- Método que cria a máquina: `Reporter.readInfo`.
- Chamadores diretos por nível: [].
- Chamadas do MoveNext por classe: {'named_non_game': 16, 'native_runtime': 16}.
- Chamados do jogo/QA: nenhum.

**Proposta: exclusion_candidate.** biblioteca de terceiros/depuração sem instância nos assets e sem chamador direto no binário. proposta para decisão humana; não altera a fila nem certifica ciclo de vida.

Limites: contagem de instâncias vem do dump de MonoBehaviours dos assets; objetos criados em tempo de execução (AddComponent, Instantiate de prefab carregado por nome) não aparecem nela; chamadores são só chamadas diretas B/BL; chamadas por delegate, reflexão, mensagem Unity ou SendMessage não aparecem; game_executed=false.
