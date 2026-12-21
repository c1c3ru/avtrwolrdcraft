# Revisão independente — T023/TYPES/value-reference

- **Veredito proposto:** accept
- **Veredito adjudicado:** **accept** (mantido)
- **Revisor:** independente (Grupo A, Onda A); recontagens e conferências no `.cs` bruto e na metadata.
- **Base:** índice rev 2379; insumos com SHAs re-verificados antes do uso.

## Checks (re-derivados por conta própria)

| # | Check | Resultado |
|---|-------|-----------|
| B1 | `types.jsonl` recontado: 16.859 linhas; por kind class 12.642, enum 1.414, struct 2.152, interface 651 — exatos | PASS |
| B2 | Nomes distintos (nome, aridade): 16.449; value puro 3.427, reference puro 13.021, mixed 1 (SharedStatic). O trabalhador declara value 3.428 = value puro + mixed; a aritmética fecha (3.427 + 13.021 + 1 = 16.449), mas a convenção de bucket não está documentada (defeito D1) | PASS |
| B3 | Caso mixed conferido verbatim em `BurstLike.cs`: linha 7 `public static class SharedStatic`, linha 15 `public struct SharedStatic` — mesmo arquivo, homônimo genérico | PASS |
| B4 | 4 unknowns idênticos aos do dicionário; `fieldCount` na metadata: 8719 = 5, 11468 = 1, 14838 = 0, 16110 = 0 | PASS |
| B5 | Sem classificação por nome: `KeyValuePair` classe estática (`KeyValuePair.cs:3`) vs struct genérico (`KeyValuePair\`2.cs:4`) classificados separadamente; 3 tipos aleatórios conferidos verbatim no `.cs` bruto (declaração e linha) | PASS |
| B6 | Total de enums 1.414 verificado por grep independente no dump bruto (1.414 declarações `enum`) | PASS |

## Defeitos

| # | Severidade | Defeito |
|---|-----------|---------|
| D1 | baixa | Convenção do bucket do mixed não documentada: a chave mixed (SharedStatic) é contada em value (3.428 = 3.427 puros + 1 mixed) e não em reference. O `result.json` não diz em qual bucket cai a chave mixed. |
| D2 | baixa | `unknown_full_list_note` diz "amostra de 25 acima", mas a amostra (`unknown_typedefs_sample`) tem exatamente 4 entradas — a lista completa. Texto de template defasado. |

## Fix-ups prescritos

1. Documentar no `result.json` que a chave mixed é contada no bucket value (ou explicitar value puro 3.427 + mixed 1).
2. Corrigir `unknown_full_list_note` para "amostra contém os 4 unknowns (lista completa)".

## Motivo do veredito

Contagens re-derivadas do intermediário e do `.cs` bruto; caso mixed e exemplo KeyValuePair conferidos verbatim; unknowns idênticos aos do dicionário e confirmados na metadata. Os dois defeitos são de documentação, sem impacto na classificação.
