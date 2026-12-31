# T026/STATE_MACHINE/020013f6 — revisão da exclusão (t026-batch-27-exclusion)

- Máquina: `<StartTestsAsync>d__12` de `PWC.QA.RTA.RTAManager` (async_metadata_interface, token 0x020013f6).
- Exclusão registrada: Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies.
- MoveNext em 0x2223c68; janela medida ['0x2223c68', '0x2223ef4'] (652 bytes, SHA-256 conferido no .so: True).
- Chamadas por classe: {'named_non_game': 7, 'named_qa': 4, 'native_runtime': 14, 'plt_import': 5, 'unnamed_outside_game_range': 1}.

## Critérios P1–P6

- P1_named_callees_classified: passa — {"named_non_game": 7, "named_qa": 4, "named_game_qa_to_game": 0}
- P2_unnamed_targets_non_game: passa — {"managed_outside_game_range": 1, "native_runtime": 14, "plt_import": 5, "inside_game_range": 0}
- P3_no_unbound_indirect_call: passa — {"blr_in_window": 0, "callee_with_indirect_call_or_unbounded": []}
- P4_trigger_confined_to_qa: passa — {"owner_method": "PWC.QA.RTA.RTAManager.StartTestsAsync", "owner_vaddrs": ["0x22221b4"], "direct_callers": ["PWC.QA.RTA.RTAPanelAllTestsSettingsPageUI+<StartTests>d__0.MoveNext", "PWC.QA.RTA.RTAPanelLevelsSettingsPageUI+<StartTests>d__1.MoveNext", "PWC.QA.RTA.RTAPanelStoreSettingsPageUI+<StartTests>d__0.MoveNext"]}
- P5_window_inventory: passa — {"window": ["0x2223c68", "0x2223ef4"], "bytes": 652, "sha256_matches_so": true, "sha256_matches_raw": true, "capped": false, "method": "varredura linear de toda a janela", "call_sites_swept": 31, "call_sites_in_flow_census": 31, "indirect_branches_br": []}
- P6_no_fabricated_lifecycle: passa — "nenhum estado, yield ou conclusão é afirmado"
- directionality_no_game_to_qa_subscription: passa — []

## Desconhecidos

- U8: funções nativas do runtime (seção .text) chamadas pela máquina fazem chamada indireta; são infraestrutura do IL2CPP, não código do jogo, mas o alvo final não foi seguido
- U9: alvos gerenciados sem nome fora da faixa do Assembly-CSharp são classificados como não-jogo pela faixa de endereço; instâncias de genéricos definidos no jogo poderiam, em tese, estar fora dessa faixa e não foram descartadas
- U5: a janela medida vai até o próximo método da metadata; corpo completo e caminhos de exceção não provados (complete_body_proven=false)

## Recomendação

**accept_exclusion_record**. registro documentado da exclusão, não verificação dela; nenhum contrato de ciclo de vida; aceite do pai T026 não afirmado.

A tarefa segue `pending` na fila e aguarda revisão independente.
