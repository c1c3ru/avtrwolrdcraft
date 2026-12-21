# T026/STATE_MACHINE/02001410 — revisão da exclusão (t026-batch-27-exclusion)

- Máquina: `<TryClickAsync>d__2` de `PWC.QA.RTA.RTAInput` (async_metadata_interface, token 0x02001410).
- Exclusão registrada: Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies.
- MoveNext em 0x2232a00; janela medida ['0x2232a00', '0x22330b0'] (1712 bytes, SHA-256 conferido no .so: True).
- Chamadas por classe: {'named_non_game': 11, 'named_qa': 4, 'native_runtime': 47, 'plt_import': 5, 'unnamed_outside_game_range': 5, 'unnamed_outside_game_range_indirect_or_unbounded': 6}.

## Critérios P1–P6

- P1_named_callees_classified: passa — {"named_non_game": 11, "named_qa": 4, "named_game_qa_to_game": 0}
- P2_unnamed_targets_non_game: passa — {"managed_outside_game_range": 11, "native_runtime": 47, "plt_import": 5, "inside_game_range": 0}
- P3_no_unbound_indirect_call: passa — {"blr_in_window": 0, "callee_with_indirect_call_or_unbounded": ["0x25256dc", "0x2fc1134", "0x2fc1164", "0x2fdf860"]}
- P4_trigger_confined_to_qa: passa — {"owner_method": "PWC.QA.RTA.RTAInput.TryClickAsync", "owner_vaddrs": ["0x221e770"], "direct_callers": ["PWC.QA.RTA.RTAGameUtils+<TryClickBackButtonAsync>d__8.MoveNext", "PWC.QA.RTA.RTALevelsTester+<>c__DisplayClass14_0+<<TestBuildingByLevelTypeAsync_Internal>g__TryEnterLevelFromBuilding|0>d.MoveNext", "PWC.QA.RTA.RTALevelsTester+<TestSwitcherFlowAsync_Internal>d__15.MoveNext", "PWC.QA.RTA.RTALevelsTester+<TryMoveToWorld_Internal>d__9.MoveNext", "PWC.QA.RTA.RTAStoreTester+<<TryClaimItem_Internal>g__EnsureClaimMade|13_1>d.MoveNext", "PWC.QA.RTA.RTAStoreTester+<<TryClaimItem_Internal>g__TryClickClaimButton|13_2>d.MoveNext", "PWC.QA.RTA.RTAStoreTester+<>c__DisplayClass12_0+<<TestStorePackItemAsync_Internal>g__ClickStoreButton|1>d.MoveNext", "PWC.QA.RTA.RTAStoreTester+<TestStorePackItemAsync_Internal>d__12.MoveNext", "PWC.QA.RTA.RTAStoreTester+<TryClaimItem_Internal>d__13.MoveNext"]}
- P5_window_inventory: passa — {"window": ["0x2232a00", "0x22330b0"], "bytes": 1712, "sha256_matches_so": true, "sha256_matches_raw": true, "capped": false, "method": "varredura linear de toda a janela", "call_sites_swept": 78, "call_sites_in_flow_census": 78, "indirect_branches_br": []}
- P6_no_fabricated_lifecycle: passa — "nenhum estado, yield ou conclusão é afirmado"
- directionality_no_game_to_qa_subscription: passa — []

## Desconhecidos

- U6: funções gerenciadas sem nome, fora do código do jogo, que fazem chamada indireta no próprio corpo (internos do chamado, tolerados pelo padrão como U4 dos lotes 20-24); o alvo final dessas chamadas não foi seguido
- U8: funções nativas do runtime (seção .text) chamadas pela máquina fazem chamada indireta; são infraestrutura do IL2CPP, não código do jogo, mas o alvo final não foi seguido
- U9: alvos gerenciados sem nome fora da faixa do Assembly-CSharp são classificados como não-jogo pela faixa de endereço; instâncias de genéricos definidos no jogo poderiam, em tese, estar fora dessa faixa e não foram descartadas
- U5: a janela medida vai até o próximo método da metadata; corpo completo e caminhos de exceção não provados (complete_body_proven=false)

## Recomendação

**accept_exclusion_record**. registro documentado da exclusão, não verificação dela; nenhum contrato de ciclo de vida; aceite do pai T026 não afirmado.

A tarefa segue `pending` na fila e aguarda revisão independente.
