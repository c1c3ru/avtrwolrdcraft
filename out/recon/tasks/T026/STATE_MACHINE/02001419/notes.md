# T026/STATE_MACHINE/02001419 — revisão da exclusão (t026-batch-27-exclusion)

- Máquina: `<<WaitUntilAsync>g__CheckPredicates|0>d` de `PWC.QA.RTA.RTATasksUtils` (async_metadata_interface, token 0x02001419).
- Exclusão registrada: Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies.
- MoveNext em 0x2235420; janela medida ['0x2235420', '0x22356a4'] (644 bytes, SHA-256 conferido no .so: True).
- Chamadas por classe: {'native_runtime': 18, 'plt_import': 5, 'unbound_indirect': 2, 'unnamed_outside_game_range': 3, 'unnamed_outside_game_range_indirect_or_unbounded': 3}.

## Critérios P1–P6

- P1_named_callees_classified: passa — {"named_non_game": 0, "named_qa": 0, "named_game_qa_to_game": 0}
- P2_unnamed_targets_non_game: passa — {"managed_outside_game_range": 6, "native_runtime": 18, "plt_import": 5, "inside_game_range": 0}
- P3_no_unbound_indirect_call: não passa — {"blr_in_window": 2, "callee_with_indirect_call_or_unbounded": ["0x2fc0e34", "0x2fc0e64", "0x2fda800"]}
- P4_trigger_confined_to_qa: passa — {"owner_method": "PWC.QA.RTA.RTATasksUtils.<WaitUntilAsync", "owner_vaddrs": [], "direct_callers": []}
- P5_window_inventory: passa — {"window": ["0x2235420", "0x22356a4"], "bytes": 644, "sha256_matches_so": true, "sha256_matches_raw": true, "capped": false, "method": "varredura linear de toda a janela", "call_sites_swept": 31, "call_sites_in_flow_census": 31, "indirect_branches_br": []}
- P6_no_fabricated_lifecycle: passa — "nenhum estado, yield ou conclusão é afirmado"
- directionality_no_game_to_qa_subscription: passa — []

## Desconhecidos

- U2: chamadas indiretas (BLR) sem alvo resolvido
- U6: funções gerenciadas sem nome, fora do código do jogo, que fazem chamada indireta no próprio corpo (internos do chamado, tolerados pelo padrão como U4 dos lotes 20-24); o alvo final dessas chamadas não foi seguido
- U8: funções nativas do runtime (seção .text) chamadas pela máquina fazem chamada indireta; são infraestrutura do IL2CPP, não código do jogo, mas o alvo final não foi seguido
- U9: alvos gerenciados sem nome fora da faixa do Assembly-CSharp são classificados como não-jogo pela faixa de endereço; instâncias de genéricos definidos no jogo poderiam, em tese, estar fora dessa faixa e não foram descartadas
- U3: nenhuma chamada direta ao método dono foi achada nos bytes (pode ser chamado por delegate, reflexão ou ser código morto)
- U5: a janela medida vai até o próximo método da metadata; corpo completo e caminhos de exceção não provados (complete_body_proven=false)

## Recomendação

**partial** (bloqueiam: P3_no_unbound_indirect_call). registro documentado da exclusão, não verificação dela; nenhum contrato de ciclo de vida; aceite do pai T026 não afirmado.

A tarefa segue `pending` na fila e aguarda revisão independente.
