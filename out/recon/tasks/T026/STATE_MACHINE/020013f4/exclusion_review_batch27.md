# T026/STATE_MACHINE/020013f4 — revisão da exclusão (t026-batch-27-exclusion)

- Máquina: `<Init>d__3` de `PWC.QA.RTA.RTAManager` (async_metadata_interface, token 0x020013f4).
- Exclusão registrada: Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies.
- MoveNext em 0x2222420; janela medida ['0x2222420', '0x22227ec'] (972 bytes, SHA-256 conferido no .so: True).
- Chamadas por classe: {'named_game': 2, 'named_non_game': 5, 'named_qa': 4, 'native_runtime': 27, 'plt_import': 5, 'unnamed_outside_game_range': 2, 'unnamed_outside_game_range_indirect_or_unbounded': 3}.

## Critérios P1–P6

- P1_named_callees_classified: passa — {"named_non_game": 5, "named_qa": 4, "named_game_qa_to_game": 2}
- P2_unnamed_targets_non_game: passa — {"managed_outside_game_range": 5, "native_runtime": 27, "plt_import": 5, "inside_game_range": 0}
- P3_no_unbound_indirect_call: passa — {"blr_in_window": 0, "callee_with_indirect_call_or_unbounded": ["0x2fc1134", "0x2fc1164", "0x2fdf860"]}
- P4_trigger_confined_to_qa: passa — {"owner_method": "PWC.QA.RTA.RTAManager.Init", "owner_vaddrs": ["0x2221e48"], "direct_callers": ["PWC.QA.RTA.RTAPanelUIHandler+<ResetWorldAsync_Internal>d__21.MoveNext"]}
- P5_window_inventory: passa — {"window": ["0x2222420", "0x22227ec"], "bytes": 972, "sha256_matches_so": true, "sha256_matches_raw": true, "capped": false, "method": "varredura linear de toda a janela", "call_sites_swept": 48, "call_sites_in_flow_census": 48, "indirect_branches_br": []}
- P6_no_fabricated_lifecycle: passa — "nenhum estado, yield ou conclusão é afirmado"
- directionality_no_game_to_qa_subscription: passa — []

## Chamadas da máquina para código do jogo (QA → jogo)

- `PazuCore.WindowManager.HideClickBlocker`
- `PazuCore.WindowManager.ShowClickBlocker`

## Desconhecidos

- U6: funções gerenciadas sem nome, fora do código do jogo, que fazem chamada indireta no próprio corpo (internos do chamado, tolerados pelo padrão como U4 dos lotes 20-24); o alvo final dessas chamadas não foi seguido
- U8: funções nativas do runtime (seção .text) chamadas pela máquina fazem chamada indireta; são infraestrutura do IL2CPP, não código do jogo, mas o alvo final não foi seguido
- U9: alvos gerenciados sem nome fora da faixa do Assembly-CSharp são classificados como não-jogo pela faixa de endereço; instâncias de genéricos definidos no jogo poderiam, em tese, estar fora dessa faixa e não foram descartadas
- U5: a janela medida vai até o próximo método da metadata; corpo completo e caminhos de exceção não provados (complete_body_proven=false)

## Recomendação

**accept_exclusion_record**. registro documentado da exclusão, não verificação dela; nenhum contrato de ciclo de vida; aceite do pai T026 não afirmado.

A tarefa segue `pending` na fila e aguarda revisão independente.
