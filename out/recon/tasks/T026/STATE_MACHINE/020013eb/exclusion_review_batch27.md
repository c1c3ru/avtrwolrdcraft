# T026/STATE_MACHINE/020013eb — revisão da exclusão (t026-batch-27-exclusion)

- Máquina: `<GetAllCachedLevelTypesAsync>d__8` de `PWC.QA.RTA.RTALevelsTester` (async_metadata_interface, token 0x020013eb).
- Exclusão registrada: Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies.
- MoveNext em 0x2202208; janela medida ['0x2202208', '0x2203978'] (6000 bytes, SHA-256 conferido no .so: True).
- Chamadas por classe: {'named_game': 3, 'named_non_game': 14, 'named_qa': 6, 'native_runtime': 152, 'plt_import': 11, 'unbound_indirect': 9, 'unnamed_outside_game_range': 3, 'unnamed_outside_game_range_indirect_or_unbounded': 40}.

## Critérios P1–P6

- P1_named_callees_classified: passa — {"named_non_game": 14, "named_qa": 6, "named_game_qa_to_game": 3}
- P2_unnamed_targets_non_game: passa — {"managed_outside_game_range": 43, "native_runtime": 152, "plt_import": 11, "inside_game_range": 0}
- P3_no_unbound_indirect_call: não passa — {"blr_in_window": 9, "callee_with_indirect_call_or_unbounded": ["0x2506de8", "0x2508b68", "0x251243c", "0x251591c", "0x251fc30", "0x251ff78", "0x25201e4", "0x25bb11c", "0x29b3a54", "0x29b3a58", "0x2b2e598", "0x2b31650", "0x2b56ad4", "0x2b571c8", "0x2b57cd8", "0x2c5c414", "0x2c5cc94", "0x2c5d890", "0x2ca578c", "0x2fc1134", "0x2fc1164", "0x2fdf860", "0x307bb90", "0x307bdc0", "0x30dfd3c"]}
- P4_trigger_confined_to_qa: passa — {"owner_method": "PWC.QA.RTA.RTALevelsTester.GetAllCachedLevelTypesAsync", "owner_vaddrs": ["0x2200bc0"], "direct_callers": ["PWC.QA.RTA.RTALevelsTester+<GetAllLevelsToTestAsync>d__10.MoveNext"]}
- P5_window_inventory: passa — {"window": ["0x2202208", "0x2203978"], "bytes": 6000, "sha256_matches_so": true, "sha256_matches_raw": true, "capped": false, "method": "varredura linear de toda a janela", "call_sites_swept": 238, "call_sites_in_flow_census": 227, "indirect_branches_br": []}
- P6_no_fabricated_lifecycle: passa — "nenhum estado, yield ou conclusão é afirmado"
- directionality_no_game_to_qa_subscription: passa — []

## Chamadas da máquina para código do jogo (QA → jogo)

- `PWC.CoreExtensions.GetSceneName`
- `PazuCore.WindowManager.HideClickBlocker`
- `PazuCore.WindowManager.ShowClickBlocker`

## Desconhecidos

- U2: chamadas indiretas (BLR) sem alvo resolvido
- U6: funções gerenciadas sem nome, fora do código do jogo, que fazem chamada indireta no próprio corpo (internos do chamado, tolerados pelo padrão como U4 dos lotes 20-24); o alvo final dessas chamadas não foi seguido
- U8: funções nativas do runtime (seção .text) chamadas pela máquina fazem chamada indireta; são infraestrutura do IL2CPP, não código do jogo, mas o alvo final não foi seguido
- U9: alvos gerenciados sem nome fora da faixa do Assembly-CSharp são classificados como não-jogo pela faixa de endereço; instâncias de genéricos definidos no jogo poderiam, em tese, estar fora dessa faixa e não foram descartadas
- U5: a janela medida vai até o próximo método da metadata; corpo completo e caminhos de exceção não provados (complete_body_proven=false)

## Recomendação

**partial** (bloqueiam: P3_no_unbound_indirect_call). registro documentado da exclusão, não verificação dela; nenhum contrato de ciclo de vida; aceite do pai T026 não afirmado.

A tarefa segue `pending` na fila e aguarda revisão independente.
