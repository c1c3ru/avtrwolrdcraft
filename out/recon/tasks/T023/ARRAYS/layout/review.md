# Revisão independente — T023/ARRAYS/layout

- **Veredito proposto:** accept-partial
- **Veredito adjudicado:** **accept-partial** (mantido)
- **Revisor:** independente (Grupo B, Onda A); julgado pelos arquivos em disco, com re-derivação própria.
- **Base:** índice rev 2379; insumos com SHAs re-verificados antes do uso
  (`libil2cpp.so` b63661fa…, `global-metadata.dat` 1ea14cf5…, `metadata_methods.jsonl`
  7d6a73ce…, 120.743 linhas).

## Checks (re-derivados por conta própria)

| # | Check | Resultado |
|---|-------|-----------|
| A1 | `System.Array` 0 campos no metadata (typedef 6631, fieldCount 0, fieldStart 0xFFFFFFFF) | PASS |
| A2 | `FixedArray3`1` 3 campos Item0/1/2, tokens 0x0400057a–0x0400057c (typedef 231) | PASS |
| A3 | `FixedArray3.cs`: 9 linhas `//Field offset: 0x0` (3 Item + 6 do enumerador aninhado) | PASS |
| A4 | `Array.cs` `RawData`: Bounds +0x10, Count +0x18, Data +0x20 | PASS |
| A5 | Desassembly próprio (Capstone 5.0.7) de `DestroyCurrentItems` 000032a8 (0x1e64abc, 208 B, delta 0x4000): `ldr w8,[x20,#0x18]` ×2 (0x1e64afc, 0x1e64b64); `add x8,x20,w21,sxtw #3`; `ldr x19,[x8,#0x20]`; `ldr x20,[x19,#0x30]` (_points); `ldrb w8,[x19,#0x38]` (_isNewEveryLoad); `bl 0x1b88980` / `bl 0x1b88988` | PASS |
| A6 | `recon_static_array.py` não executado; escopo (conteúdo de array estático, não layout) documentado a partir da leitura | PASS — consistente com o brief (entrada `assembly_csharp_methods.jsonl` ausente, D7). O tool do repo não foi relido (caminho restrito); não é defeito do filho |
| A7 | Resíduos R-ARR-1 (bounds +0x10 só Cpp2IL), R-ARR-2 (stride value-type não medido), R-ARR-4 registrados como unknowns, sem afirmação além dos bytes | PASS |
| A8 | Cross-check dicionário Grupo A: 10.829 linhas re-contadas no arquivo (`field_offsets.jsonl`); `_points` 0x30 / `_isNewEveryLoad` 0x38 citados | PASS (citação; cobertura do dicionário não re-verificada aqui) |

## Defeitos

Nenhum defeito material. Nenhum número do contrato foi refutado.

## Fix-ups prescritos

Nenhum. Próximos passos já listados no `result.json` do trabalhador
(stride value-type, bounds multidimensional, `fieldOffsets` na Onda B) permanecem.

## Motivo do veredito

Contrato SZARRAY corroborado em assembly onde afirmado (length +0x18, dados +0x20,
stride 8 p/ reference); bounds e stride value-type corretamente mantidos como
unknown; `FixedArray3` corretamente unknown. Parcial, não completo, pelos resíduos
abertos — exatamente o que o veredito proposto diz.
