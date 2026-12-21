# T026/STATE_MACHINE/02001388 — revisão da exclusão (t026-batch-27-exclusion)

- Máquina: `<Init>d__7` de `PWC.QA.Level.LevelQAManager` (enumerator_metadata_interface, token 0x02001388).
- Exclusão registrada: Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies.
- MoveNext em 0x21ed1b8; janela medida ['0x21ed1b8', '0x21eedf8'] (7232 bytes, SHA-256 conferido no .so: True).
- Chamadas por classe: {'named_game': 18, 'named_non_game': 30, 'named_qa': 10, 'native_runtime': 211, 'plt_import': 4, 'unbound_indirect': 7, 'unnamed_outside_game_range': 3, 'unnamed_outside_game_range_indirect_or_unbounded': 40}.

## Critérios P1–P6

- P1_named_callees_classified: passa — {"named_non_game": 30, "named_qa": 10, "named_game_qa_to_game": 16}
- P2_unnamed_targets_non_game: passa — {"managed_outside_game_range": 43, "native_runtime": 211, "plt_import": 4, "inside_game_range": 0}
- P3_no_unbound_indirect_call: não passa — {"blr_in_window": 7, "callee_with_indirect_call_or_unbounded": ["0x24f0b84", "0x24f17fc", "0x250ac44", "0x2520358", "0x2521a34", "0x2521fdc", "0x260da4c", "0x28802a0", "0x28f2950", "0x290c8b4", "0x290d5fc", "0x290d680", "0x29c0b20", "0x2b2fc74", "0x2b311e0", "0x2b5a3bc", "0x2ca2e30", "0x2ca3394", "0x2ca3684", "0x2ca41f8", "0x2ca4ea4", "0x2cefee8", "0x2cf0010", "0x2cf044c", "0x2cf071c", "0x2cf11fc", "0x2cf12b4"]}
- P4_trigger_confined_to_qa: passa — {"owner_method": "PWC.QA.Level.LevelQAManager.Init", "owner_vaddrs": ["0x21ec4c0"], "direct_callers": ["PWC.QA.Level.LevelQAManager+<Start>d__6.MoveNext"]}
- P5_window_inventory: passa — {"window": ["0x21ed1b8", "0x21eedf8"], "bytes": 7232, "sha256_matches_so": true, "sha256_matches_raw": true, "capped": false, "method": "varredura linear de toda a janela", "call_sites_swept": 323, "call_sites_in_flow_census": 64, "indirect_branches_br": ["0x21ed530"]}
- P6_no_fabricated_lifecycle: passa — "nenhum estado, yield ou conclusão é afirmado"
- directionality_no_game_to_qa_subscription: passa — []

## Chamadas da máquina para código do jogo (QA → jogo)

- `PWC.AvatarSpine.AvatarSpineConfig..ctor`
- `PWC.AvatarSpine.AvatarSpineDataManager.SaveCharacter`
- `PWC.AvatarSpine.AvatarSpineDataManager.TryLoadIDList`
- `PWC.AvatarSpine.SpineTypeUtils.GetCharacterDefaultSkinDatas`
- `PWC.CameraMovementClampper.FocusOnXPosition`
- `PWC.CameraMovementClampper.SetBounds`
- `PWC.CameraMovementClampper.TweenToXPosition`
- `PWC.Level.LevelAreaBase.GetWorldBounds`
- `PWC.Level.LevelAvatarData.DeleteAllData`
- `PWC.Level.LevelBaby.Init`
- `PWC.Level.LevelCharacterInteractionHandler.SitOn`
- `PWC.Level.LevelCharacterInteractionHandler.SleepOn`
- `PWC.Level.LevelUtils.SpawnAvatar`
- `PWC.Level.LevelUtils.TryGetSpineTypeFromID`
- `PWC.PersistentData.PDUtils.GetAllMappedPDPrefabs`
- `PWC.PersistentData.PDUtils.Spawn`

## Desconhecidos

- U2: chamadas indiretas (BLR) sem alvo resolvido
- U6: funções gerenciadas sem nome, fora do código do jogo, que fazem chamada indireta no próprio corpo (internos do chamado, tolerados pelo padrão como U4 dos lotes 20-24); o alvo final dessas chamadas não foi seguido
- U8: funções nativas do runtime (seção .text) chamadas pela máquina fazem chamada indireta; são infraestrutura do IL2CPP, não código do jogo, mas o alvo final não foi seguido
- U9: alvos gerenciados sem nome fora da faixa do Assembly-CSharp são classificados como não-jogo pela faixa de endereço; instâncias de genéricos definidos no jogo poderiam, em tese, estar fora dessa faixa e não foram descartadas
- U7: desvios indiretos BR na janela (tabelas de salto dos estados); a varredura linear cobre o código da janela, mas não prova que nenhum BR sai dela
- U5: a janela medida vai até o próximo método da metadata; corpo completo e caminhos de exceção não provados (complete_body_proven=false)

## Recomendação

**partial** (bloqueiam: P3_no_unbound_indirect_call). registro documentado da exclusão, não verificação dela; nenhum contrato de ciclo de vida; aceite do pai T026 não afirmado.

A tarefa segue `pending` na fila e aguarda revisão independente.
