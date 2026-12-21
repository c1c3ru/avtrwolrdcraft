# Revisão independente — T023/RUNTIME/barriers-calls

- **Veredito proposto:** accept-partial
- **Veredito adjudicado:** **accept-partial** (mantido)
- **Revisor:** independente (Grupo B, Onda A); censo próprio por word-scan e
  desassembly próprio (Capstone 5.0.7).
- **Base:** índice rev 2379; insumos com SHAs re-verificados antes do uso.

## Checks (re-derivados por conta própria)

| # | Check | Resultado |
|---|-------|-----------|
| R1 | Censo BL/B próprio sobre os 2 segmentos LOAD executáveis (mesma decodificação: `BL = (w & 0xfc000000) == 0x94000000`, `B = … == 0x14000000`, alvo = pc + imm26×4). Todos os 9 helpers reproduzidos **exatamente**: 0x1b88694 58.688 BL / 10.701 B; 0x1b88980 80.246 / 0; 0x1b88988 16.846 / 0; 0x1b8885c 72.606 / 7; 0x1b886e8 199.390 / 0; 0x1b886fc 60.145 / 7; 0x1b8884c 23.467 / 0; 0x1b88970 56.409 / 1; 0x1b886e4 0 / 1. Soma BL dos 5 nomeados 427.776; total bruto de BL 1.244.738 | PASS |
| R2 | Primeiros sites BL conferem (ex.: 0x1b88694 em 0x1923170, 0x19231e8, 0x1923250) | PASS |
| R3 | Desassembly próprio de 000032a8: `bl 0x1b886e8` em 0x1e64ae0 (lazy init, `strb flag=1` em 0x1e64ae8); `bl 0x1b88980` em 0x1e64b84; `bl 0x1b88988` em 0x1e64b88 (após `b.hs`) | PASS |
| R4 | Desassembly próprio da janela final de 00008659: `bl 0x1b886e8` em 6 sites (0x233d384, 0x233d3c0, 0x233d3fc, 0x233d428, 0x233d454, 0x233d480); `bl 0x1b8885c` em 0x233d4b8 guardado por `ldr w9,[x8,#0xe0]; cbnz w9,skip`; store de valor `str w20,[x8,#0x10]` sem barrier (0x233d43c); tail `b 0x1b88694` em 0x233d4d8 (word `0x17e12c6f`) logo após `str x19,[x0,#0x18]!` | PASS |
| R5 | Nenhum nome de runtime afirmado; todos os 9 papéis marcados como inferidos por posição no fluxo; 4 extras explicitamente dossier-sourced (execute-next-frame), não re-desmontados | PASS |
| R6 | Limite registrado: word-scan cru, não atribuição por método (uma word de dados pode inflar a contagem) | PASS |
| R7 | R-RUN-4 (comparação por site com o corroborate-dossiers do Grupo A): fechado por esta revisão — os sites por dossiê acima foram verificados por desassembly próprio e conferem com os dois filhos | PASS — resíduo encerrado pela revisão |

## Nota de método do revisor

Minha primeira passada do word-scan retornou contagens ~40% menores por um
bug meu (`p_paddr` lido como `p_filesz`, truncando o segmento executável).
Detectei pela divergência com o trabalhador, corrigi o parse do Phdr ELF64
(`p_filesz` em +32) e re-medi: os números passaram a bater exatamente.
Registro aqui como cautela de método, não como defeito do trabalhador —
o censo dele estava certo.

## Defeitos

Nenhum defeito material.

## Fix-ups prescritos

Nenhum. Próximos passos já listados no `result.json` do trabalhador
(atribuição por método, resolução dos 4 extras, amostra do padrão tail-B)
permanecem.

## Motivo do veredito

Censo BL/B reproduzido exatamente nos 9 helpers; sites por dossiê verificados
por desassembly próprio; papéis corretamente inferidos, sem nomes de runtime
afirmados; limite do word-scan registrado. Parcial porque o censo é cru
(sem atribuição por método) e nenhum helper foi resolvido para nome de runtime.
