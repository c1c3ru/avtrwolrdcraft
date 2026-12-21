# T026/STATE_MACHINE/020013ed — revisão da exclusão (t026-batch-27-exclusion)

- Máquina: `<StartTestAsync>d__12` de `PWC.QA.RTA.RTALevelsTester` (async_metadata_interface, token 0x020013ed).
- Exclusão registrada: Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies.
- MoveNext em 0x220457c; janela medida ['0x220457c', '0x22061a4'] (7208 bytes, SHA-256 conferido no .so: True).
- Chamadas por classe: {'named_game': 3, 'named_non_game': 45, 'named_qa': 20, 'native_runtime': 206, 'plt_import': 11, 'unnamed_outside_game_range': 8, 'unnamed_outside_game_range_indirect_or_unbounded': 38}.

## Critérios P1–P6

- P1_named_callees_classified: passa — {"named_non_game": 45, "named_qa": 20, "named_game_qa_to_game": 2}
- P2_unnamed_targets_non_game: passa — {"managed_outside_game_range": 46, "native_runtime": 206, "plt_import": 11, "inside_game_range": 0}
- P3_no_unbound_indirect_call: passa — {"blr_in_window": 0, "callee_with_indirect_call_or_unbounded": ["0x2509300", "0x250b264", "0x25baf74", "0x28b18e0", "0x29c0b1c", "0x29c0b20", "0x2b2db6c", "0x2cefee8", "0x2cf071c", "0x2cf12b4", "0x2cf1e18", "0x2eae6ec", "0x2fc1134", "0x2fc1164", "0x2fdf860", "0x307bb90", "0x307bdc0"]}
- P4_trigger_confined_to_qa: passa — {"owner_method": "PWC.QA.RTA.RTALevelsTester.StartTestAsync", "owner_vaddrs": ["0x22010f4"], "direct_callers": ["PWC.QA.RTA.RTALevelsTester+<StartTestAsync>d__12.MoveNext", "PWC.QA.RTA.RTAManager+<PerformTests_Internal>d__13.MoveNext"]}
- P5_window_inventory: passa — {"window": ["0x220457c", "0x22061a4"], "bytes": 7208, "sha256_matches_so": true, "sha256_matches_raw": true, "capped": false, "method": "varredura linear de toda a janela", "call_sites_swept": 331, "call_sites_in_flow_census": 324, "indirect_branches_br": ["0x2204994"]}
- P6_no_fabricated_lifecycle: passa — "nenhum estado, yield ou conclusão é afirmado"
- directionality_no_game_to_qa_subscription: passa — []

## Chamadas da máquina para código do jogo (QA → jogo)

- `PWC.UGC.UGCManager.ToggleEditMode`
- `PazuCore.WindowManager.HideClickBlocker`

## Desconhecidos

- U6: funções gerenciadas sem nome, fora do código do jogo, que fazem chamada indireta no próprio corpo (internos do chamado, tolerados pelo padrão como U4 dos lotes 20-24); o alvo final dessas chamadas não foi seguido
- U8: funções nativas do runtime (seção .text) chamadas pela máquina fazem chamada indireta; são infraestrutura do IL2CPP, não código do jogo, mas o alvo final não foi seguido
- U9: alvos gerenciados sem nome fora da faixa do Assembly-CSharp são classificados como não-jogo pela faixa de endereço; instâncias de genéricos definidos no jogo poderiam, em tese, estar fora dessa faixa e não foram descartadas
- U7: desvios indiretos BR na janela (tabelas de salto dos estados); a varredura linear cobre o código da janela, mas não prova que nenhum BR sai dela
- U5: a janela medida vai até o próximo método da metadata; corpo completo e caminhos de exceção não provados (complete_body_proven=false)

## Recomendação

**accept_exclusion_record**. registro documentado da exclusão, não verificação dela; nenhum contrato de ciclo de vida; aceite do pai T026 não afirmado.

A tarefa segue `pending` na fila e aguarda revisão independente.
