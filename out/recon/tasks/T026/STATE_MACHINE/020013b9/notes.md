# T026/STATE_MACHINE/020013b9 — revisão da exclusão (t026-batch-27-exclusion)

- Máquina: `<PutItemsInCharactersHandsAndPlayCAAnimations>d__33` de `PWC.QA.Autoplay.QAAutoPlayLevel` (enumerator_metadata_interface, token 0x020013b9).
- Exclusão registrada: Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies.
- MoveNext em 0x21f87f8; janela medida ['0x21f87f8', '0x21f8d10'] (1304 bytes, SHA-256 conferido no .so: True).
- Chamadas por classe: {'named_qa': 4, 'native_runtime': 41, 'unnamed_outside_game_range_indirect_or_unbounded': 12}.

## Critérios P1–P6

- P1_named_callees_classified: passa — {"named_non_game": 0, "named_qa": 4, "named_game_qa_to_game": 0}
- P2_unnamed_targets_non_game: passa — {"managed_outside_game_range": 12, "native_runtime": 41, "plt_import": 0, "inside_game_range": 0}
- P3_no_unbound_indirect_call: passa — {"blr_in_window": 0, "callee_with_indirect_call_or_unbounded": ["0x251279c", "0x2515c10", "0x2520358", "0x2b311e0", "0x2b31888", "0x2cf044c", "0x2cf1f90", "0x2eae6ec"]}
- P4_trigger_confined_to_qa: passa — {"owner_method": "PWC.QA.Autoplay.QAAutoPlayLevel.PutItemsInCharactersHandsAndPlayCAAnimations", "owner_vaddrs": ["0x21efd60"], "direct_callers": ["PWC.QA.Autoplay.QAAutoPlayLevel+<RunGeneralCoroutine>d__5.MoveNext"]}
- P5_window_inventory: passa — {"window": ["0x21f87f8", "0x21f8d10"], "bytes": 1304, "sha256_matches_so": true, "sha256_matches_raw": true, "capped": false, "method": "varredura linear de toda a janela", "call_sites_swept": 57, "call_sites_in_flow_census": 19, "indirect_branches_br": ["0x21f8928"]}
- P6_no_fabricated_lifecycle: passa — "nenhum estado, yield ou conclusão é afirmado"
- directionality_no_game_to_qa_subscription: passa — []

## Desconhecidos

- U6: funções gerenciadas sem nome, fora do código do jogo, que fazem chamada indireta no próprio corpo (internos do chamado, tolerados pelo padrão como U4 dos lotes 20-24); o alvo final dessas chamadas não foi seguido
- U9: alvos gerenciados sem nome fora da faixa do Assembly-CSharp são classificados como não-jogo pela faixa de endereço; instâncias de genéricos definidos no jogo poderiam, em tese, estar fora dessa faixa e não foram descartadas
- U7: desvios indiretos BR na janela (tabelas de salto dos estados); a varredura linear cobre o código da janela, mas não prova que nenhum BR sai dela
- U5: a janela medida vai até o próximo método da metadata; corpo completo e caminhos de exceção não provados (complete_body_proven=false)

## Recomendação

**accept_exclusion_record**. registro documentado da exclusão, não verificação dela; nenhum contrato de ciclo de vida; aceite do pai T026 não afirmado.

A tarefa segue `pending` na fila e aguarda revisão independente.
