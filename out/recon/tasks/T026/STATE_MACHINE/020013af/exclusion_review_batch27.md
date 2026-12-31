# T026/STATE_MACHINE/020013af — revisão da exclusão (t026-batch-27-exclusion)

- Máquina: `<DragVisibleLevelItemsToRandomConsumers>d__24` de `PWC.QA.Autoplay.QAAutoPlayLevel` (enumerator_metadata_interface, token 0x020013af).
- Exclusão registrada: Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies.
- MoveNext em 0x21f5594; janela medida ['0x21f5594', '0x21f6608'] (4212 bytes, SHA-256 conferido no .so: True).
- Chamadas por classe: {'named_game': 21, 'named_non_game': 29, 'named_qa': 7, 'native_runtime': 66, 'unbound_indirect': 6, 'unnamed_outside_game_range_indirect_or_unbounded': 24}.

## Critérios P1–P6

- P1_named_callees_classified: passa — {"named_non_game": 29, "named_qa": 7, "named_game_qa_to_game": 14}
- P2_unnamed_targets_non_game: passa — {"managed_outside_game_range": 24, "native_runtime": 66, "plt_import": 0, "inside_game_range": 0}
- P3_no_unbound_indirect_call: não passa — {"blr_in_window": 6, "callee_with_indirect_call_or_unbounded": ["0x24f0fdc", "0x24f1214", "0x24f17fc", "0x2502fd0", "0x2512bf4", "0x251daf0", "0x2520358", "0x28f2950", "0x28f36fc", "0x28f4ecc", "0x2b311e0", "0x2cf044c", "0x2cf1f90", "0x2eae6ec"]}
- P4_trigger_confined_to_qa: passa — {"owner_method": "PWC.QA.Autoplay.QAAutoPlayLevel.DragVisibleLevelItemsToRandomConsumers", "owner_vaddrs": ["0x21ef91c"], "direct_callers": ["PWC.QA.Autoplay.QAAutoPlayLevel+<DragVisibleLevelItemsToRandomDropConsumers>d__18.MoveNext"]}
- P5_window_inventory: passa — {"window": ["0x21f5594", "0x21f6608"], "bytes": 4212, "sha256_matches_so": true, "sha256_matches_raw": true, "capped": false, "method": "varredura linear de toda a janela", "call_sites_swept": 153, "call_sites_in_flow_census": 153, "indirect_branches_br": []}
- P6_no_fabricated_lifecycle: passa — "nenhum estado, yield ou conclusão é afirmado"
- directionality_no_game_to_qa_subscription: passa — []

## Chamadas da máquina para código do jogo (QA → jogo)

- `Bounds1D..ctor`
- `PWC.Level.CharacterCategoryTypeLevelExtensionMethods.GetLevelClothingType`
- `PWC.Level.LevelCharacterInteractionHandler+Area.GetWorldPosition`
- `PWC.Level.LevelCharacterInteractionHandler+Area.UpdateBoneData`
- `PWC.Level.LevelCharacterInteractionHandler.CanEatOrDrink`
- `PWC.Level.LevelCharacterInteractionHandler.GetAreaByType`
- `PWC.Level.LevelCharacterInteractionHandler.TryGetClothingArea`
- `PWC.Level.LevelClothingItem.GetCategoryType`
- `PWC.Level.LevelConsumerExtensionMethods.IsAlive`
- `PWC.Level.LevelDropArea.GetRandomPositionForItem`
- `PWC.Level.LevelItem.HasLevelItemsOnSelf`
- `PWC.Level.LevelUndroppableArea.SortedUndroppableAreas`
- `PWC.Level.LevelUtils.IsTouchingPointVisibleToUser`
- `PWC.Level.Queries.LevelDropAreaQuery.PerformBasicTests`

## Desconhecidos

- U2: chamadas indiretas (BLR) sem alvo resolvido
- U6: funções gerenciadas sem nome, fora do código do jogo, que fazem chamada indireta no próprio corpo (internos do chamado, tolerados pelo padrão como U4 dos lotes 20-24); o alvo final dessas chamadas não foi seguido
- U9: alvos gerenciados sem nome fora da faixa do Assembly-CSharp são classificados como não-jogo pela faixa de endereço; instâncias de genéricos definidos no jogo poderiam, em tese, estar fora dessa faixa e não foram descartadas
- U5: a janela medida vai até o próximo método da metadata; corpo completo e caminhos de exceção não provados (complete_body_proven=false)

## Recomendação

**partial** (bloqueiam: P3_no_unbound_indirect_call). registro documentado da exclusão, não verificação dela; nenhum contrato de ciclo de vida; aceite do pai T026 não afirmado.

A tarefa segue `pending` na fila e aguarda revisão independente.
