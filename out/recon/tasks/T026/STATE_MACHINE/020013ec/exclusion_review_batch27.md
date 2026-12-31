# T026/STATE_MACHINE/020013ec — revisão da exclusão (t026-batch-27-exclusion)

- Máquina: `<GetAllLevelsToTestAsync>d__10` de `PWC.QA.RTA.RTALevelsTester` (async_metadata_interface, token 0x020013ec).
- Exclusão registrada: Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies.
- MoveNext em 0x22039f4; janela medida ['0x22039f4', '0x2204500'] (2828 bytes, SHA-256 conferido no .so: True).
- Chamadas por classe: {'named_game': 4, 'named_non_game': 13, 'named_qa': 1, 'native_runtime': 86, 'plt_import': 7, 'unnamed_outside_game_range': 4, 'unnamed_outside_game_range_indirect_or_unbounded': 18}.

## Critérios P1–P6

- P1_named_callees_classified: passa — {"named_non_game": 13, "named_qa": 1, "named_game_qa_to_game": 2}
- P2_unnamed_targets_non_game: passa — {"managed_outside_game_range": 22, "native_runtime": 86, "plt_import": 7, "inside_game_range": 0}
- P3_no_unbound_indirect_call: passa — {"blr_in_window": 0, "callee_with_indirect_call_or_unbounded": ["0x25d6298", "0x28b00ac", "0x28b0e50", "0x28b1b90", "0x28b1c30", "0x28b1e24", "0x2b5a3bc", "0x2b5aab0", "0x2b5b5a0", "0x2ca578c", "0x2ca5fe0", "0x2ca6b54", "0x2ca6c2c", "0x2fc1134", "0x2fc1164", "0x2fdf860", "0x307bb90", "0x307bdc0"]}
- P4_trigger_confined_to_qa: passa — {"owner_method": "PWC.QA.RTA.RTALevelsTester.GetAllLevelsToTestAsync", "owner_vaddrs": ["0x21fdecc"], "direct_callers": ["PWC.QA.RTA.RTALevelsTester+<StartTestAsync>d__12.MoveNext", "PWC.QA.RTA.RTAManager+<Init>d__3.MoveNext", "PWC.QA.RTA.RTAPanelAllTestsSettingsPageUI+<StartTests>d__0.MoveNext", "PWC.QA.RTA.RTAPanelLevelsSettingsPageUI+<StartTests>d__1.MoveNext"]}
- P5_window_inventory: passa — {"window": ["0x22039f4", "0x2204500"], "bytes": 2828, "sha256_matches_so": true, "sha256_matches_raw": true, "capped": false, "method": "varredura linear de toda a janela", "call_sites_swept": 133, "call_sites_in_flow_census": 130, "indirect_branches_br": []}
- P6_no_fabricated_lifecycle: passa — "nenhum estado, yield ou conclusão é afirmado"
- directionality_no_game_to_qa_subscription: passa — []

## Chamadas da máquina para código do jogo (QA → jogo)

- `PWC.CoreExtensions.GetSceneName`
- `PWC.Game.Level.LevelTypeToWorldTypeMap.GetDictionary`

## Desconhecidos

- U6: funções gerenciadas sem nome, fora do código do jogo, que fazem chamada indireta no próprio corpo (internos do chamado, tolerados pelo padrão como U4 dos lotes 20-24); o alvo final dessas chamadas não foi seguido
- U8: funções nativas do runtime (seção .text) chamadas pela máquina fazem chamada indireta; são infraestrutura do IL2CPP, não código do jogo, mas o alvo final não foi seguido
- U9: alvos gerenciados sem nome fora da faixa do Assembly-CSharp são classificados como não-jogo pela faixa de endereço; instâncias de genéricos definidos no jogo poderiam, em tese, estar fora dessa faixa e não foram descartadas
- U5: a janela medida vai até o próximo método da metadata; corpo completo e caminhos de exceção não provados (complete_body_proven=false)

## Recomendação

**accept_exclusion_record**. registro documentado da exclusão, não verificação dela; nenhum contrato de ciclo de vida; aceite do pai T026 não afirmado.

A tarefa segue `pending` na fila e aguarda revisão independente.
