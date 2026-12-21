# T026/STATE_MACHINE/020013ca — revisão da exclusão (t026-batch-27-exclusion)

- Máquina: `<DragGameObjectTo>d__12` de `PWC.QA.Autoplay.QAAutoPlayUtils` (enumerator_metadata_interface, token 0x020013ca).
- Exclusão registrada: Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies.
- MoveNext em 0x21fbc78; janela medida ['0x21fbc78', '0x21fc4dc'] (2148 bytes, SHA-256 conferido no .so: True).
- Chamadas por classe: {'named_game': 11, 'named_non_game': 16, 'named_qa': 4, 'native_runtime': 47, 'unnamed_outside_game_range_indirect_or_unbounded': 7}.

## Critérios P1–P6

- P1_named_callees_classified: passa — {"named_non_game": 16, "named_qa": 4, "named_game_qa_to_game": 6}
- P2_unnamed_targets_non_game: passa — {"managed_outside_game_range": 7, "native_runtime": 47, "plt_import": 0, "inside_game_range": 0}
- P3_no_unbound_indirect_call: passa — {"blr_in_window": 0, "callee_with_indirect_call_or_unbounded": ["0x25256dc", "0x25751c8", "0x25cbf8c", "0x25cc588", "0x28837a8", "0x2b2b114"]}
- P4_trigger_confined_to_qa: passa — {"owner_method": "PWC.QA.Autoplay.QAAutoPlayUtils.DragGameObjectTo", "owner_vaddrs": ["0x21f5490"], "direct_callers": ["PWC.QA.Autoplay.QAAutoPlayLevel+<DragTo>d__54.MoveNext"]}
- P5_window_inventory: passa — {"window": ["0x21fbc78", "0x21fc4dc"], "bytes": 2148, "sha256_matches_so": true, "sha256_matches_raw": true, "capped": false, "method": "varredura linear de toda a janela", "call_sites_swept": 85, "call_sites_in_flow_census": 85, "indirect_branches_br": []}
- P6_no_fabricated_lifecycle: passa — "nenhum estado, yield ou conclusão é afirmado"
- directionality_no_game_to_qa_subscription: não passa — ["PWC.DragDropItemBase.add_TryOverrideGetPointerPositionForDragAction"]

## Chamadas da máquina para código do jogo (QA → jogo)

- `LTDescr.setOnComplete`
- `LTDescr.setOnUpdate`
- `LeanTween.value`
- `PWC.DragDropItemBase+TryOverrideGetPointerPositionDelegate..ctor`
- `PWC.DragDropItemBase.add_TryOverrideGetPointerPositionForDragAction`
- `PWC.DragDropItemBase.remove_TryOverrideGetPointerPositionForDragAction`

## Desconhecidos

- U6: funções gerenciadas sem nome, fora do código do jogo, que fazem chamada indireta no próprio corpo (internos do chamado, tolerados pelo padrão como U4 dos lotes 20-24); o alvo final dessas chamadas não foi seguido
- U9: alvos gerenciados sem nome fora da faixa do Assembly-CSharp são classificados como não-jogo pela faixa de endereço; instâncias de genéricos definidos no jogo poderiam, em tese, estar fora dessa faixa e não foram descartadas
- U4: a máquina inscreve um handler em evento de código do jogo; o jogo passa a chamar código de QA em tempo de execução (mesma questão aberta do 020013ca)
- U5: a janela medida vai até o próximo método da metadata; corpo completo e caminhos de exceção não provados (complete_body_proven=false)

## Recomendação

**partial** (bloqueiam: directionality_no_game_to_qa_subscription). registro documentado da exclusão, não verificação dela; nenhum contrato de ciclo de vida; aceite do pai T026 não afirmado.

A tarefa segue `pending` na fila e aguarda revisão independente.
