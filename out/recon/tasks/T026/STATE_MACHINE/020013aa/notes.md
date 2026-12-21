# T026/STATE_MACHINE/020013aa — revisão da exclusão (t026-batch-27-exclusion)

- Máquina: `<DragLevelItemTo>d__47` de `PWC.QA.Autoplay.QAAutoPlayLevel` (enumerator_metadata_interface, token 0x020013aa).
- Exclusão registrada: Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies.
- MoveNext em 0x21f4608; janela medida ['0x21f4608', '0x21f4984'] (892 bytes, SHA-256 conferido no .so: True).
- Chamadas por classe: {'named_game': 2, 'named_non_game': 5, 'named_qa': 2, 'native_runtime': 22, 'unnamed_outside_game_range_indirect_or_unbounded': 3}.

## Critérios P1–P6

- P1_named_callees_classified: passa — {"named_non_game": 5, "named_qa": 2, "named_game_qa_to_game": 2}
- P2_unnamed_targets_non_game: passa — {"managed_outside_game_range": 3, "native_runtime": 22, "plt_import": 0, "inside_game_range": 0}
- P3_no_unbound_indirect_call: passa — {"blr_in_window": 0, "callee_with_indirect_call_or_unbounded": ["0x28802a0", "0x2b2b114"]}
- P4_trigger_confined_to_qa: passa — {"owner_method": "PWC.QA.Autoplay.QAAutoPlayLevel.DragLevelItemTo", "owner_vaddrs": ["0x21f0770"], "direct_callers": ["PWC.QA.Autoplay.QAAutoPlayLevel+<DragAllSavedLevelItemsToTheirSavedPositions>d__40.MoveNext", "PWC.QA.Autoplay.QAAutoPlayLevel+<DragAllVisibleLevelItemsToVisibleDropAreas>d__42.MoveNext", "PWC.QA.Autoplay.QAAutoPlayLevel+<DragCharacterToSitArea>d__44.MoveNext", "PWC.QA.Autoplay.QAAutoPlayLevel+<DragCharacterToSleepArea>d__46.MoveNext", "PWC.QA.Autoplay.QAAutoPlayLevel+<DragLevelItemToDropArea>d__45.MoveNext", "PWC.QA.Autoplay.QAAutoPlayLevel+<DragLevelItemToRandomConsumer>d__26.MoveNext", "PWC.QA.Autoplay.QAAutoPlayLevel+<DragVisibleLevelItemsToRandomConsumers>d__24.MoveNext", "PWC.QA.Autoplay.QAAutoPlayLevel+<DragVisibleLevelItemsToRandomDragActionConsumers>d__23.MoveNext", "PWC.QA.Autoplay.QAAutoPlayLevel+<DropVisibleLevelItemsFromTopToBottom>d__41.MoveNext"]}
- P5_window_inventory: passa — {"window": ["0x21f4608", "0x21f4984"], "bytes": 892, "sha256_matches_so": true, "sha256_matches_raw": true, "capped": false, "method": "varredura linear de toda a janela", "call_sites_swept": 34, "call_sites_in_flow_census": 9, "indirect_branches_br": ["0x21f46b8"]}
- P6_no_fabricated_lifecycle: passa — "nenhum estado, yield ou conclusão é afirmado"
- directionality_no_game_to_qa_subscription: não passa — ["PWC.Level.LevelCharacter.add_OnEndDropOnRestAreaAction", "PWC.Level.LevelItem.add_OnEndLandAction"]

## Chamadas da máquina para código do jogo (QA → jogo)

- `PWC.Level.LevelCharacter.add_OnEndDropOnRestAreaAction`
- `PWC.Level.LevelItem.add_OnEndLandAction`

## Desconhecidos

- U6: funções gerenciadas sem nome, fora do código do jogo, que fazem chamada indireta no próprio corpo (internos do chamado, tolerados pelo padrão como U4 dos lotes 20-24); o alvo final dessas chamadas não foi seguido
- U9: alvos gerenciados sem nome fora da faixa do Assembly-CSharp são classificados como não-jogo pela faixa de endereço; instâncias de genéricos definidos no jogo poderiam, em tese, estar fora dessa faixa e não foram descartadas
- U7: desvios indiretos BR na janela (tabelas de salto dos estados); a varredura linear cobre o código da janela, mas não prova que nenhum BR sai dela
- U4: a máquina inscreve um handler em evento de código do jogo; o jogo passa a chamar código de QA em tempo de execução (mesma questão aberta do 020013ca)
- U5: a janela medida vai até o próximo método da metadata; corpo completo e caminhos de exceção não provados (complete_body_proven=false)

## Recomendação

**partial** (bloqueiam: directionality_no_game_to_qa_subscription). registro documentado da exclusão, não verificação dela; nenhum contrato de ciclo de vida; aceite do pai T026 não afirmado.

A tarefa segue `pending` na fila e aguarda revisão independente.
