# T026/STATE_MACHINE/02000067: evidência de escopo (#187)

- Máquina `<timeoutCheck>d__2` de `LeanTester`; disposição registrada `unresolved_scope_pending`.
- Instâncias do dono nos assets publicados: 0.
- Método que cria a máquina: `LeanTester.timeoutCheck`.
- Chamadores diretos por nível: [["LeanTester.Start"]].
- Chamadas do MoveNext por classe: {'named_game': 2, 'named_non_game': 3, 'native_runtime': 10}.
- Chamados do jogo/QA: LeanTest.formatB, LeanTest.overview.

**Proposta: decision_needed.** biblioteca de terceiros/depuração, mas com instância nos assets ou chamador direto; decidir se o cliente reimplementado precisa dela. proposta para decisão humana; não altera a fila nem certifica ciclo de vida.

Limites: contagem de instâncias vem do dump de MonoBehaviours dos assets; objetos criados em tempo de execução (AddComponent, Instantiate de prefab carregado por nome) não aparecem nela; chamadores são só chamadas diretas B/BL; chamadas por delegate, reflexão, mensagem Unity ou SendMessage não aparecem; game_executed=false.
