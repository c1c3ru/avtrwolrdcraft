# T026/STATE_MACHINE/02001401 — revisão da exclusão (t026-batch-27-exclusion)

- Máquina: `<CacheStoreDataItems>d__10` de `PWC.QA.RTA.RTAStoreTester` (async_metadata_interface, token 0x02001401).
- Exclusão registrada: Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies.
- MoveNext em 0x2226994; janela medida ['0x2226994', '0x2227570'] (3036 bytes, SHA-256 conferido no .so: True).
- Chamadas por classe: {'named_game': 2, 'named_non_game': 4, 'named_qa': 1, 'native_runtime': 94, 'plt_import': 11, 'unnamed_outside_game_range': 4, 'unnamed_outside_game_range_indirect_or_unbounded': 21}.

## Critérios P1–P6

- P1_named_callees_classified: passa — {"named_non_game": 4, "named_qa": 1, "named_game_qa_to_game": 2}
- P2_unnamed_targets_non_game: passa — {"managed_outside_game_range": 25, "native_runtime": 94, "plt_import": 11, "inside_game_range": 0}
- P3_no_unbound_indirect_call: passa — {"blr_in_window": 0, "callee_with_indirect_call_or_unbounded": ["0x25c1828", "0x29c0b1c", "0x29c0b20", "0x2b2b114", "0x2b531ec", "0x2b543f0", "0x2b5aab0", "0x2c5438c", "0x2c54c0c", "0x2ca41f8", "0x2cf044c", "0x2cf12b4", "0x2fc0e34", "0x2fc0e64", "0x2fda800", "0x30d7e38"]}
- P4_trigger_confined_to_qa: passa — {"owner_method": "PWC.QA.RTA.RTAStoreTester.CacheStoreDataItems", "owner_vaddrs": ["0x2222884"], "direct_callers": ["PWC.QA.RTA.RTAManager+<Init>d__3.MoveNext", "PWC.QA.RTA.RTAStoreTester+<StartTestAsync>d__11.MoveNext"]}
- P5_window_inventory: passa — {"window": ["0x2226994", "0x2227570"], "bytes": 3036, "sha256_matches_so": true, "sha256_matches_raw": true, "capped": false, "method": "varredura linear de toda a janela", "call_sites_swept": 137, "call_sites_in_flow_census": 131, "indirect_branches_br": []}
- P6_no_fabricated_lifecycle: passa — "nenhum estado, yield ou conclusão é afirmado"
- directionality_no_game_to_qa_subscription: passa — []

## Chamadas da máquina para código do jogo (QA → jogo)

- `Game.Store.StoreData+Item.IsRequireRealMoneyPurchase`
- `Game.Store.StoreManager.GetStoreData`

## Desconhecidos

- U6: funções gerenciadas sem nome, fora do código do jogo, que fazem chamada indireta no próprio corpo (internos do chamado, tolerados pelo padrão como U4 dos lotes 20-24); o alvo final dessas chamadas não foi seguido
- U8: funções nativas do runtime (seção .text) chamadas pela máquina fazem chamada indireta; são infraestrutura do IL2CPP, não código do jogo, mas o alvo final não foi seguido
- U9: alvos gerenciados sem nome fora da faixa do Assembly-CSharp são classificados como não-jogo pela faixa de endereço; instâncias de genéricos definidos no jogo poderiam, em tese, estar fora dessa faixa e não foram descartadas
- U5: a janela medida vai até o próximo método da metadata; corpo completo e caminhos de exceção não provados (complete_body_proven=false)

## Recomendação

**accept_exclusion_record**. registro documentado da exclusão, não verificação dela; nenhum contrato de ciclo de vida; aceite do pai T026 não afirmado.

A tarefa segue `pending` na fila e aguarda revisão independente.
