# Revisão independente — T023/ABI/arm64-il2cpp

- **Veredito proposto:** accept-partial
- **Veredito adjudicado:** **accept-partial** (mantido)
- **Revisor:** independente (Grupo B, Onda A); medições próprias em stdlib.
- **Base:** índice rev 2379; insumos com SHAs re-verificados antes do uso.

## Checks (re-derivados por conta própria)

| # | Check | Resultado |
|---|-------|-----------|
| B1 | ELF (parse próprio dos program headers): `e_machine` 183 = EM_AARCH64, `e_entry` 0x1914d6c, 14 phdrs, 8 PT_LOAD, deltas 0x0/0x4000/0x8000/0xc000/0x10000/0x14000/0x18000/0x1c000 (não uniformes), 2 segmentos executáveis | PASS |
| B2 | Metadata (parse próprio do header, seções identificadas por tamanho, não por rótulo): sanity 0xFAB11BAF, versão 31; methods 120.743 × 36 B; typeDefinitions 16.859 × 88 B; images 96 × 40 B; fields 87.759 × 12 B; parameters 120.178 × 12 B | PASS |
| B3 | Checagem de rótulos (par 10/11): fields token em +8, byte alto 0x04 em 400/400 amostras; parameters token em +4, byte alto 0x08 em 400/400; fields bytes mod 16 = 4 (stride 16 refutado). Rótulos conferem como escritos; o aviso de rótulos deslocados do T024 não se aplica a este par | PASS |
| B4 | Fórmula de slot `(offset − 0x138) / 16` re-derivada para `LevelItem` (typedef 5880, `vtable_start` 99797, `vtable_count` 103; decodificação tag `>>29 == 3`, índice `(v & 0x1fffffff) >> 1`, nomes resolvidos pela tabela de métodos): slots 0–3 Equals/Finalize/GetHashCode/ToString; 60/61/62 CacheLevelItemsUnderSelfForNotifyEvents / DetachFromParentIfExists / OnBeforeDetachFromParent; 96/97/98 OnBeforeDestroyWhileInGameplay / AddToCustomRestoreDataBeforeDestroyWhileInGameplay / OnBeforeDestroyDueToItemsCountClamp; (0x738−0x138)/16 = 96, (0x748−0x138)/16 = 97, (0x508−0x138)/16 = 61 | PASS |
| B5 | `static_fields` +0xb8 em 5 sites, como words brutas: 0x2072b58/0x2072b88/0x2072bb8 = `0xf9405c08` (`ldr x8,[x0,#0xb8]`); 0x233d490 = `0xf9405d08` (`ldr x8,[x8,#0xb8]`); 0x233d4c0 = `0xf9405d00` (`ldr x0,[x8,#0xb8]`) | PASS |
| B6 | Convenção de chamada, do meu próprio desassembly: receptor `mov x19,x0` (0x1e64ad0); args `mov w1,#1`, `mov x2,xzr` + `bl`; retorno `cmp w0,#1` após `bl`; link `x30` salvo/restaurado; tail call `b 0x1b88694` (0x233d4d8) | PASS — amostra de sites, como declarado |
| B7 | Marshalling/packing como unknowns explícitos; nenhuma afirmação além dos bytes medidos; header `Il2CppObject` e base +0x138 rotulados como inferência/âncora de fórmula, não como loads medidos | PASS |

## Defeitos

Nenhum defeito material.

## Fix-ups prescritos

Nenhum. Próximos passos já listados no `result.json` do trabalhador
(levantamento sistemático da convenção, `fieldOffsets` na Onda B,
padrão de load da base +0x138) permanecem.

## Motivo do veredito

Fatos ELF/metadata re-medidos e exatos; fórmula de slot re-derivada slot a
slot com nomes resolvidos; âncora +0xb8 re-verificada em 5 sites; unknowns de
marshalling/packing explícitos. Parcial porque a convenção é amostra de sites
(float/SIMD, struct grande, variádicos não surveyed) e a tabela
`fieldOffsets` não foi decodificada.
