# Revisão independente — T023/STRINGS/layout

- **Veredito proposto:** accept
- **Veredito adjudicado:** **accept** (mantido)
- **Revisor:** independente (Grupo A, Onda A); desassembly próprio com capstone 5.0.7, tabela de literais e tabela de metadata lidas por conta própria.
- **Base:** índice rev 2379; insumos com SHAs re-verificados antes do uso.

## Checks (re-derivados por conta própria)

| # | Check | Resultado |
|---|-------|-----------|
| E1 | `String.cs`: blob SHA-1 45baede3… conferido no dump local, 14.869 B; linhas 23–24 verbatim (`_stringLength` 0x10, `_firstChar` 0x14) | PASS |
| E2 | Metadata (leitura própria): System.String tdi 6409, flags 0x102101, parent 27866, 7 campos com offsets 0x0, 0x0, 0x0, 0x0, 0x10 (`_stringLength`), 0x14 (`_firstChar`), 0x0 — conferem com o contrato e com o dicionário (`System.string`, 7 entradas) | PASS |
| E3 | Assembly re-medido: `get_Length` `ldr w0,[x0,#0x10]` @0x31e68b0; `get_Chars` `ldrsw x8,[x0,#0x10]` @0x31db020 e `ldrh w0,[x8,#0x14]` @0x31db044; `IsNullOrEmpty` `ldr w8,[x0,#0x10]` @0x31dffe0 | PASS |
| E4 | Literal 6540 lido da tabela de literais (entrada: comprimento 18, offset 0x2f110): `GAME_CURRENT_WORLD`, exato | PASS |
| E5 | GOT slot 0x41c85b8: os 2 xrefs resolvidos via ADRP+LDR — Get @0x2073260 (`adrp x19,#0x41c8000` @0x2073250 + `ldr x19,[x19,#0x5b8]`) e Set @0x207289c (`adrp x21,#0x41c8000` @0x2072894 + `ldr x21,[x21,#0x5b8]`); o alvo do slot guarda o usage codificado 0xa0003319 = tag 5, índice 6540; os loads de warm-up em 0x2073288/0x20728ac estão no bloco de init e foram corretamente excluídos | PASS |
| E6 | Uso como string confirmado pelo chamado: Set faz tail-call para `PlayerPrefs.SetString` (0x3cc59e0, resolvido em `metadata_methods.jsonl`) com o valor do slot como chave | PASS |
| E7 | String managed distinguida de buffer nativo (notas + `result.json` afirmam explicitamente: caracteres UTF-16 inline a partir de +20, sem ponteiro externo); placeholders 0x0 (consts + `Empty`) marcados unknown | PASS |
| E8 | Contagens herdadas da evidência, marcadas como não re-varridas: 22.102 literais (confere com o par 0: 176.816 B / 8) e blob 583.836 B (confere com o par 1) — transparência mantida, não re-varrido aqui | PASS |

## Defeitos

Nenhum defeito material. Nota: o rótulo "kind 5" do usage codificado é a decodificação do trabalhador; o índice 6540 foi verificado exatamente e o uso como string literal foi confirmado pelo chamado a `PlayerPrefs.SetString` — não verifiquei a tabela de enumeração de kinds contra fonte autoritativa, então registro como nota, não como defeito.

## Fix-ups prescritos

Nenhum.

## Motivo do veredito

Offsets 0x10/0x14 confirmados por três vias independentes (`.cs`, tabela de metadata, assembly em 3 métodos); literal 6540 e os 2 xrefs re-medidos a partir dos bytes; uso como string confirmado pelo chamado; distinção managed/nativo explícita. Nada a rebaixar.
