# T026/STATE_MACHINE/020013ef — revisão da exclusão (t026-batch-27-exclusion)

- Máquina: `<TestSwitcherFlowAsync_Internal>d__15` de `PWC.QA.RTA.RTALevelsTester` (async_metadata_interface, token 0x020013ef).
- Exclusão registrada: Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies.
- MoveNext em 0x221d1c0; janela medida ['0x221d1c0', '0x221e770'] (5552 bytes, SHA-256 conferido no .so: True).
- Chamadas por classe: {'named_game': 1, 'named_non_game': 44, 'named_qa': 10, 'native_runtime': 177, 'plt_import': 5, 'unnamed_outside_game_range': 10, 'unnamed_outside_game_range_indirect_or_unbounded': 18}.

## Critérios P1–P6

- P1_named_callees_classified: passa — {"named_non_game": 44, "named_qa": 10, "named_game_qa_to_game": 1}
- P2_unnamed_targets_non_game: passa — {"managed_outside_game_range": 28, "native_runtime": 177, "plt_import": 5, "inside_game_range": 0}
- P3_no_unbound_indirect_call: passa — {"blr_in_window": 0, "callee_with_indirect_call_or_unbounded": ["0x25bb11c", "0x2fc0e34", "0x2fc0e64", "0x2fc1134", "0x2fc1164", "0x2fda800", "0x2fdf860", "0x307bb90", "0x307bdc0"]}
- P4_trigger_confined_to_qa: passa — {"owner_method": "PWC.QA.RTA.RTALevelsTester.TestSwitcherFlowAsync_Internal", "owner_vaddrs": ["0x22014a4"], "direct_callers": ["PWC.QA.RTA.RTALevelsTester+<TestBuildingByLevelTypeAsync_Internal>d__14.MoveNext"]}
- P5_window_inventory: passa — {"window": ["0x221d1c0", "0x221e770"], "bytes": 5552, "sha256_matches_so": true, "sha256_matches_raw": true, "capped": false, "method": "varredura linear de toda a janela", "call_sites_swept": 265, "call_sites_in_flow_census": 265, "indirect_branches_br": ["0x221d40c"]}
- P6_no_fabricated_lifecycle: passa — "nenhum estado, yield ou conclusão é afirmado"
- directionality_no_game_to_qa_subscription: passa — []

## Chamadas da máquina para código do jogo (QA → jogo)

- `PWC.CoreExtensions.GetSceneName`

## Desconhecidos

- U6: funções gerenciadas sem nome, fora do código do jogo, que fazem chamada indireta no próprio corpo (internos do chamado, tolerados pelo padrão como U4 dos lotes 20-24); o alvo final dessas chamadas não foi seguido
- U8: funções nativas do runtime (seção .text) chamadas pela máquina fazem chamada indireta; são infraestrutura do IL2CPP, não código do jogo, mas o alvo final não foi seguido
- U9: alvos gerenciados sem nome fora da faixa do Assembly-CSharp são classificados como não-jogo pela faixa de endereço; instâncias de genéricos definidos no jogo poderiam, em tese, estar fora dessa faixa e não foram descartadas
- U7: desvios indiretos BR na janela (tabelas de salto dos estados); a varredura linear cobre o código da janela, mas não prova que nenhum BR sai dela
- U5: a janela medida vai até o próximo método da metadata; corpo completo e caminhos de exceção não provados (complete_body_proven=false)

## Recomendação

**accept_exclusion_record**. registro documentado da exclusão, não verificação dela; nenhum contrato de ciclo de vida; aceite do pai T026 não afirmado.

A tarefa segue `pending` na fila e aguarda revisão independente.
