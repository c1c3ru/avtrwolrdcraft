# T026/STATE_MACHINE/02001416 — revisão da exclusão (t026-batch-27-exclusion)

- Máquina: `<SaveScreenCaptureAsync>d__0` de `PWC.QA.RTA.RTAScreenCapturer` (async_metadata_interface, token 0x02001416).
- Exclusão registrada: Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies.
- MoveNext em 0x2234970; janela medida ['0x2234970', '0x2234fbc'] (1612 bytes, SHA-256 conferido no .so: True).
- Chamadas por classe: {'named_game': 2, 'named_non_game': 29, 'named_qa': 4, 'native_runtime': 38, 'plt_import': 5, 'unnamed_outside_game_range': 3}.

## Critérios P1–P6

- P1_named_callees_classified: passa — {"named_non_game": 29, "named_qa": 4, "named_game_qa_to_game": 2}
- P2_unnamed_targets_non_game: passa — {"managed_outside_game_range": 3, "native_runtime": 38, "plt_import": 5, "inside_game_range": 0}
- P3_no_unbound_indirect_call: passa — {"blr_in_window": 0, "callee_with_indirect_call_or_unbounded": []}
- P4_trigger_confined_to_qa: passa — {"owner_method": "PWC.QA.RTA.RTAScreenCapturer.SaveScreenCaptureAsync", "owner_vaddrs": ["0x2234710"], "direct_callers": ["PWC.QA.RTA.RTALevelsTester+<StartTestAsync>d__12.MoveNext", "PWC.QA.RTA.RTALevelsTester+<TestBuildingByLevelTypeAsync_Internal>d__14.MoveNext", "PWC.QA.RTA.RTALevelsTester+<TestSwitcherFlowAsync_Internal>d__15.MoveNext", "PWC.QA.RTA.RTALevelsTester+<TestWorldByNameAndGetErrorsAsync_Internal>d__13.MoveNext", "PWC.QA.RTA.RTAStoreTester+<TestStorePackItemAsync_Internal>d__12.MoveNext"]}
- P5_window_inventory: passa — {"window": ["0x2234970", "0x2234fbc"], "bytes": 1612, "sha256_matches_so": true, "sha256_matches_raw": true, "capped": false, "method": "varredura linear de toda a janela", "call_sites_swept": 81, "call_sites_in_flow_census": 81, "indirect_branches_br": []}
- P6_no_fabricated_lifecycle: passa — "nenhum estado, yield ou conclusão é afirmado"
- directionality_no_game_to_qa_subscription: passa — []

## Chamadas da máquina para código do jogo (QA → jogo)

- `PazuCore.WindowManager.HideClickBlocker`
- `PazuCore.WindowManager.ShowClickBlocker`

## Desconhecidos

- U8: funções nativas do runtime (seção .text) chamadas pela máquina fazem chamada indireta; são infraestrutura do IL2CPP, não código do jogo, mas o alvo final não foi seguido
- U9: alvos gerenciados sem nome fora da faixa do Assembly-CSharp são classificados como não-jogo pela faixa de endereço; instâncias de genéricos definidos no jogo poderiam, em tese, estar fora dessa faixa e não foram descartadas
- U5: a janela medida vai até o próximo método da metadata; corpo completo e caminhos de exceção não provados (complete_body_proven=false)

## Recomendação

**accept_exclusion_record**. registro documentado da exclusão, não verificação dela; nenhum contrato de ciclo de vida; aceite do pai T026 não afirmado.

A tarefa segue `pending` na fila e aguarda revisão independente.
