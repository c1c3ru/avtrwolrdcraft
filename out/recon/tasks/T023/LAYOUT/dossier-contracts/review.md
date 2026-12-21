# Revisão independente — T023/LAYOUT/dossier-contracts

- **Veredito proposto:** accept-partial
- **Veredito adjudicado:** **accept-partial** (mantido)
- **Revisor:** independente (Grupo A, Onda A); contagens recomputadas do `result.json`, offsets re-lidos na tabela de metadata por conta própria (RELA) e ponteiros verificados.
- **Base:** índice rev 2379; insumos com SHAs re-verificados antes do uso.

## Checks (re-derivados por conta própria)

| # | Check | Resultado |
|---|-------|-----------|
| D1 | Contagens recomputadas dos contratos: 13 estruturas, 70 campos, 56 justificados, 14 unknown; justificativas 15 cpp2il+metadata+assembly, 38 cpp2il+metadata, 3 "sem acesso no corpo medido" | PASS |
| D2 | 14 unknowns confirmados com o motivo: 6 consts (metadata 0x0 em todos — MAKER_HOUSE_*, MAKER_STREET_*, PLAYER_PREFS_CURRENT_WORLD_KEY, FILE_NAME, STATE_KEY, EDITOR_FORCE_PLATFORM_KEY); Item1/Item2 de `FixedArray3<T>` (metadata 0x0, 0x0); 6 campos do `<Enumerate>d__10` (metadata todos 0x0) | PASS |
| D3 | `field_count` metadata == dicionário nas 13 estruturas; Cpp2IL vs metadata: 0 divergências nos 12 tipos dos dossiês + String + FixedArray3 + d__38/d__10, re-lidos na minha própria leitura da tabela | PASS |
| D4 | Os 3 campos "sem acesso no corpo medido" são exatamente `_spawner`, `_index` e `_itemsState` — consistentes com o filho corroborate-dossiers | PASS |
| D5 | `field_offsets_pointer_vaddr` verificados via RELA: LevelMakerSwitcher 0xb81a5c, FixedArray3 0xb58120, d__38 0xb59b5c — todos conferem | PASS |
| D6 | Divergências registradas, não corrigidas: D-chain-ItemsTracker (cadeia corrigida Instance +8 → ItemsTracker +0x38 confirmada instrução por instrução em 0x232bde0/0x232bdf8, 2 sítios); D5; D6; bloco não-token 6.389 vs 6.390 (convenção de limite, re-medido em C8 do filho 3) | PASS |

## Defeitos

Nenhum defeito material.

## Fix-ups prescritos

Nenhum. Os 14 unknowns estão documentados com motivo; os próximos passos são os do filho corroborate-dossiers (corpos adicionais para os 3 campos metadata-only).

## Motivo do veredito

Contagens e unknowns recomputados e confirmados na metadata; 0 divergências Cpp2IL vs metadata na amostra total dos contratos; ponteiros e divergências entre dossiês verificados. Parcial porque 14 campos permanecem unknown com motivo documentado — exatamente o que o veredito proposto declara.
