# T026/STATE_MACHINE/02001422 — revisão da exclusão (t026-batch-27-exclusion)

- Máquina: `<Wrapper_Internal>d__5` de `PWC.QA.RTA.RTATaskCoroutineBridge` (enumerator_metadata_interface, token 0x02001422).
- Exclusão registrada: Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies.
- MoveNext em 0x2236b80; janela medida ['0x2236b80', '0x2236c18'] (152 bytes, SHA-256 conferido no .so: True).
- Chamadas por classe: {'native_runtime': 3, 'unnamed_outside_game_range_indirect_or_unbounded': 1}.

## Critérios P1–P6

- P1_named_callees_classified: passa — {"named_non_game": 0, "named_qa": 0, "named_game_qa_to_game": 0}
- P2_unnamed_targets_non_game: passa — {"managed_outside_game_range": 1, "native_runtime": 3, "plt_import": 0, "inside_game_range": 0}
- P3_no_unbound_indirect_call: passa — {"blr_in_window": 0, "callee_with_indirect_call_or_unbounded": ["0x2fc1730"]}
- P4_trigger_confined_to_qa: passa — {"owner_method": "PWC.QA.RTA.RTATaskCoroutineBridge.Wrapper_Internal", "owner_vaddrs": ["0x2236320"], "direct_callers": ["PWC.QA.RTA.RTATaskCoroutineBridge.Run"]}
- P5_window_inventory: passa — {"window": ["0x2236b80", "0x2236c18"], "bytes": 152, "sha256_matches_so": true, "sha256_matches_raw": true, "capped": false, "method": "varredura linear de toda a janela", "call_sites_swept": 4, "call_sites_in_flow_census": 4, "indirect_branches_br": []}
- P6_no_fabricated_lifecycle: passa — "nenhum estado, yield ou conclusão é afirmado"
- directionality_no_game_to_qa_subscription: passa — []

## Desconhecidos

- U6: funções gerenciadas sem nome, fora do código do jogo, que fazem chamada indireta no próprio corpo (internos do chamado, tolerados pelo padrão como U4 dos lotes 20-24); o alvo final dessas chamadas não foi seguido
- U9: alvos gerenciados sem nome fora da faixa do Assembly-CSharp são classificados como não-jogo pela faixa de endereço; instâncias de genéricos definidos no jogo poderiam, em tese, estar fora dessa faixa e não foram descartadas
- U5: a janela medida vai até o próximo método da metadata; corpo completo e caminhos de exceção não provados (complete_body_proven=false)

## Recomendação

**accept_exclusion_record**. registro documentado da exclusão, não verificação dela; nenhum contrato de ciclo de vida; aceite do pai T026 não afirmado.

A tarefa segue `pending` na fila e aguarda revisão independente.
