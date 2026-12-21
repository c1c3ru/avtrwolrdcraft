# T026/STATE_MACHINE/02001411 — revisão da exclusão (t026-batch-27-exclusion)

- Máquina: `<TrySwipeAsync>d__3` de `PWC.QA.RTA.RTAInput` (async_metadata_interface, token 0x02001411).
- Exclusão registrada: Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies.
- MoveNext em 0x223312c; janela medida ['0x223312c', '0x2233980'] (2132 bytes, SHA-256 conferido no .so: True).
- Chamadas por classe: {'named_non_game': 12, 'named_qa': 5, 'native_runtime': 54, 'plt_import': 5, 'unnamed_outside_game_range': 6, 'unnamed_outside_game_range_indirect_or_unbounded': 9}.

## Critérios P1–P6

- P1_named_callees_classified: passa — {"named_non_game": 12, "named_qa": 5, "named_game_qa_to_game": 0}
- P2_unnamed_targets_non_game: passa — {"managed_outside_game_range": 15, "native_runtime": 54, "plt_import": 5, "inside_game_range": 0}
- P3_no_unbound_indirect_call: passa — {"blr_in_window": 0, "callee_with_indirect_call_or_unbounded": ["0x25256dc", "0x2fc1134", "0x2fc1164", "0x2fdf860"]}
- P4_trigger_confined_to_qa: passa — {"owner_method": "PWC.QA.RTA.RTAInput.TrySwipeAsync", "owner_vaddrs": ["0x222ca10"], "direct_callers": ["PWC.QA.RTA.RTAStoreTester+<TestStorePackItemAsync_Internal>d__12.MoveNext"]}
- P5_window_inventory: passa — {"window": ["0x223312c", "0x2233980"], "bytes": 2132, "sha256_matches_so": true, "sha256_matches_raw": true, "capped": false, "method": "varredura linear de toda a janela", "call_sites_swept": 91, "call_sites_in_flow_census": 91, "indirect_branches_br": ["0x2233230"]}
- P6_no_fabricated_lifecycle: passa — "nenhum estado, yield ou conclusão é afirmado"
- directionality_no_game_to_qa_subscription: passa — []

## Desconhecidos

- U6: funções gerenciadas sem nome, fora do código do jogo, que fazem chamada indireta no próprio corpo (internos do chamado, tolerados pelo padrão como U4 dos lotes 20-24); o alvo final dessas chamadas não foi seguido
- U8: funções nativas do runtime (seção .text) chamadas pela máquina fazem chamada indireta; são infraestrutura do IL2CPP, não código do jogo, mas o alvo final não foi seguido
- U9: alvos gerenciados sem nome fora da faixa do Assembly-CSharp são classificados como não-jogo pela faixa de endereço; instâncias de genéricos definidos no jogo poderiam, em tese, estar fora dessa faixa e não foram descartadas
- U7: desvios indiretos BR na janela (tabelas de salto dos estados); a varredura linear cobre o código da janela, mas não prova que nenhum BR sai dela
- U5: a janela medida vai até o próximo método da metadata; corpo completo e caminhos de exceção não provados (complete_body_proven=false)

## Recomendação

**accept_exclusion_record**. registro documentado da exclusão, não verificação dela; nenhum contrato de ciclo de vida; aceite do pai T026 não afirmado.

A tarefa segue `pending` na fila e aguarda revisão independente.
