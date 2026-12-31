# T026/STATE_MACHINE/0200141a — revisão da exclusão (t026-batch-27-exclusion)

- Máquina: `<SafeDelayAsync>d__0` de `PWC.QA.RTA.RTATasksUtils` (async_metadata_interface, token 0x0200141a).
- Exclusão registrada: Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies.
- MoveNext em 0x2235720; janela medida ['0x2235720', '0x2235b74'] (1108 bytes, SHA-256 conferido no .so: True).
- Chamadas por classe: {'named_non_game': 16, 'native_runtime': 24, 'plt_import': 5, 'unnamed_outside_game_range': 3}.

## Critérios P1–P6

- P1_named_callees_classified: passa — {"named_non_game": 16, "named_qa": 0, "named_game_qa_to_game": 0}
- P2_unnamed_targets_non_game: passa — {"managed_outside_game_range": 3, "native_runtime": 24, "plt_import": 5, "inside_game_range": 0}
- P3_no_unbound_indirect_call: passa — {"blr_in_window": 0, "callee_with_indirect_call_or_unbounded": []}
- P4_trigger_confined_to_qa: passa — {"owner_method": "PWC.QA.RTA.RTATasksUtils.SafeDelayAsync", "owner_vaddrs": ["0x2234fbc"], "direct_callers": ["PWC.QA.RTA.RTAGameUtils+<WaitUntilSceneLoadedAsync_Internal>d__11.MoveNext", "PWC.QA.RTA.RTAInput+<PrepareInteractionAsync_Internal>d__5.MoveNext", "PWC.QA.RTA.RTAInput+<TryClickAsync>d__2.MoveNext", "PWC.QA.RTA.RTAInput+<TrySwipeAsync>d__3.MoveNext", "PWC.QA.RTA.RTAScreenCapturer+<SaveScreenCaptureAsync>d__0.MoveNext", "PWC.QA.RTA.RTAStoreTester+<>c__DisplayClass12_0+<<TestStorePackItemAsync_Internal>g__ClickStoreButton|1>d.MoveNext", "PWC.QA.RTA.RTAStoreTester+<TestStorePackItemAsync_Internal>d__12.MoveNext", "PWC.QA.RTA.RTAStoreTester+<TryClaimItem_Internal>d__13.MoveNext", "PWC.QA.RTA.RTATasksUtils+<WaitUntilAsync>d__1.MoveNext"]}
- P5_window_inventory: passa — {"window": ["0x2235720", "0x2235b74"], "bytes": 1108, "sha256_matches_so": true, "sha256_matches_raw": true, "capped": false, "method": "varredura linear de toda a janela", "call_sites_swept": 48, "call_sites_in_flow_census": 48, "indirect_branches_br": []}
- P6_no_fabricated_lifecycle: passa — "nenhum estado, yield ou conclusão é afirmado"
- directionality_no_game_to_qa_subscription: passa — []

## Desconhecidos

- U8: funções nativas do runtime (seção .text) chamadas pela máquina fazem chamada indireta; são infraestrutura do IL2CPP, não código do jogo, mas o alvo final não foi seguido
- U9: alvos gerenciados sem nome fora da faixa do Assembly-CSharp são classificados como não-jogo pela faixa de endereço; instâncias de genéricos definidos no jogo poderiam, em tese, estar fora dessa faixa e não foram descartadas
- U5: a janela medida vai até o próximo método da metadata; corpo completo e caminhos de exceção não provados (complete_body_proven=false)

## Recomendação

**accept_exclusion_record**. registro documentado da exclusão, não verificação dela; nenhum contrato de ciclo de vida; aceite do pai T026 não afirmado.

A tarefa segue `pending` na fila e aguarda revisão independente.
