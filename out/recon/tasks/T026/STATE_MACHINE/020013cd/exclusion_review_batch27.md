# T026/STATE_MACHINE/020013cd — revisão da exclusão (t026-batch-27-exclusion)

- Máquina: `<WaitFor>d__5` de `PWC.QA.Autoplay.QAAutoPlayUtils` (enumerator_metadata_interface, token 0x020013cd).
- Exclusão registrada: Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies.
- MoveNext em 0x21fca58; janela medida ['0x21fca58', '0x21fcb7c'] (292 bytes, SHA-256 conferido no .so: True).
- Chamadas por classe: {'named_non_game': 3, 'native_runtime': 5, 'unbound_indirect': 1}.

## Critérios P1–P6

- P1_named_callees_classified: passa — {"named_non_game": 3, "named_qa": 0, "named_game_qa_to_game": 0}
- P2_unnamed_targets_non_game: passa — {"managed_outside_game_range": 0, "native_runtime": 5, "plt_import": 0, "inside_game_range": 0}
- P3_no_unbound_indirect_call: não passa — {"blr_in_window": 1, "callee_with_indirect_call_or_unbounded": []}
- P4_trigger_confined_to_qa: passa — {"owner_method": "PWC.QA.Autoplay.QAAutoPlayUtils.WaitFor", "owner_vaddrs": ["0x21f9880"], "direct_callers": ["PWC.QA.Autoplay.QAAutoPlayLevel+<WaitFor>d__58.MoveNext", "PWC.QA.Autoplay.QAAutoPlayUtils+<DragGameObjectTo>d__12.MoveNext", "PWC.QA.Autoplay.QAAutoPlayUtils+<MoveCamera>d__3.MoveNext", "PWC.QA.Autoplay.QAAutoPlayUtils+<MoveCameraToTheRight>d__4.MoveNext"]}
- P5_window_inventory: passa — {"window": ["0x21fca58", "0x21fcb7c"], "bytes": 292, "sha256_matches_so": true, "sha256_matches_raw": true, "capped": false, "method": "varredura linear de toda a janela", "call_sites_swept": 9, "call_sites_in_flow_census": 9, "indirect_branches_br": []}
- P6_no_fabricated_lifecycle: passa — "nenhum estado, yield ou conclusão é afirmado"
- directionality_no_game_to_qa_subscription: passa — []

## Desconhecidos

- U2: chamadas indiretas (BLR) sem alvo resolvido
- U5: a janela medida vai até o próximo método da metadata; corpo completo e caminhos de exceção não provados (complete_body_proven=false)

## Recomendação

**partial** (bloqueiam: P3_no_unbound_indirect_call). registro documentado da exclusão, não verificação dela; nenhum contrato de ciclo de vida; aceite do pai T026 não afirmado.

A tarefa segue `pending` na fila e aguarda revisão independente.
