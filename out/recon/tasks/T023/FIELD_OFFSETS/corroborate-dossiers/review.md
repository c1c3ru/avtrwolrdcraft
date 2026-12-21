# Revisão independente — T023/FIELD_OFFSETS/corroborate-dossiers

- **Veredito proposto:** accept-partial
- **Veredito adjudicado:** **accept-partial** (mantido)
- **Revisor:** independente (Grupo A, Onda A); desassembly próprio com capstone 5.0.7 a partir dos bytes locais do `.so` (SHA verificado); tabela de metadata re-lida por conta própria via RELA.
- **Base:** índice rev 2379; insumos com SHAs re-verificados antes do uso.

## Checks (re-derivados por conta própria)

| # | Check | Resultado |
|---|-------|-----------|
| C1 | Contagens recomputadas do `result.json`: 18 campos, 15 corroborados em assembly, 18 em metadata, 0 refutados, 3 Cpp2IL-only nos corpos medidos (4+4+7+3; assembly 4+2+6+3) | PASS |
| C2 | 00008659, corpo 0x233d360 (95 insns, conferido): `ldr w8,[x19,#0x48]` @0x233d390 (`_directionType`); `ldr x20,[x8]` @0x233d470 (static 0x0); `str x19,[x0,#0x18]!` @0x233d4cc (static 0x18); última insn `b 0x1b88694`; `file_offset` 0x2339360 (= vaddr − 0x4000) | PASS |
| C3 | 00002d72, helper 0x1e299b4 (149 insns, conferido): `ldr x8,[x19,#0x78]` @0x1e29a34; `ldr x0,[x19,#0x68]` @0x1e29a60; único 0x70 é `ldr x2,[x8,#0x70]` @0x1e29b14 (caminho de falha do bounds-check, base ≠ this); nenhum acesso com #0x98 nos 596 B; nenhum `[x19,#0x70]`; `file_offset` 0x1e25da8 | PASS |
| C4 | 000032a8, corpo próprio 0x1e64abc (52 insns): `ldr x20,[x19,#0x30]` @0x1e64af4 (`_points`); `ldrb w8,[x19,#0x38]` @0x1e64aec (`_isNewEveryLoad`). Callee 0x232b9ac (378 insns): `ldr x0,[x8,#0x20]` @0x232bc4c (sceneGuid); `ldr x9,[x8,#8]` @0x232bde0 (Instance); `ldr x0,[x9,#0x38]` @0x232bdf8 (ItemsTracker); `ldr x8,[x8,#8]` @0x232bb8c (LevelUtils). Únicos +0x10 no callee são spills `[sp,#0x10]` ou #0x108 — `_itemsState` sem acesso, como registrado. `file_offset` 0x1e60abc | PASS |
| C5 | execute-next-frame, MoveNext 0x1cbed54 (27 insns): `ldr w8,[x0,#0x10]` @0x1cbed58 (`<>1__state`); `str xzr,[x19,#0x18]!` @0x1cbed6c (`<>2__current`); `ldr x8,[x19,#0x20]` @0x1cbed90 (`action`); ctor `str w19,[x20,#0x10]` @0x1cbed40; fábrica `str x19,[x0,#0x20]!` @0x1cb844c; Dispose = 1 único `ret` | PASS |
| C6 | Dupla corroboração do 000032a8: offsets da tabela de metadata (leitura própria via RELA) conferem com o assembly nos 7 campos (sceneGuid 0x20, Instance 0x8, ItemsTracker 0x38, LevelUtils 0x8, _itemsState 0x10, _points 0x30, _isNewEveryLoad 0x38) | PASS |
| C7 | D5 registrado, não corrigido em silêncio: `queue_divergences_recorded_not_fixed` traz o SHA mismatch do execute-next-frame (61f0bf29… na main vs f90b96c3… no `evidence_ref`) | PASS |
| C8 | Bloco não-token 0x42E55F8..0x42F1DA0 re-medido: 51.112 B = 6.389 entradas (exclusivo) / 6.390 (inclusivo) — a divergência com o T024 é convenção de limite; 3.117/6.389 com bit0=1 (exato); 0 entradas RELA dentro do bloco | PASS |

## Defeitos

Nenhum defeito material. Nota: a identidade de classe do slot GOT 0x41b4e60 (GameSceneManager) por token não foi re-estabelecida — o trabalhador registra isso explicitamente como unknown; o store +0x18 em si está corroborado por instrução + tabela.

## Fix-ups prescritos

Nenhum. Próximos passos já listados no `result.json` (medir outros corpos de `LevelDigHoleArea` para `_spawner`/`_index`; medir um corpo de `ItemsTracker` para `_itemsState`; decisão do coordenador sobre o D5) permanecem.

## Motivo do veredito

Todas as instruções citadas re-medidas byte a byte no meu próprio desassembly, incluindo os dois negativos (`_spawner`/`_index` sem acesso no helper) e o `_itemsState` ausente por desenho; contagens recomputadas; D5 registrado; bloco não-token re-medido exatamente. Parcial porque 3 campos seguem metadata-only nos corpos medidos — exatamente o que o veredito proposto declara.
