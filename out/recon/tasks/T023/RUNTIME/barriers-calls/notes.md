# T023/RUNTIME/barriers-calls — notes

## Veredito proposto: accept-partial

Inventário de GC/write-barrier e chamadas runtime: censo BL/B por helper
em todo o `.so` + sites por dossiê verificados por desassembly. Papéis
inferidos por posição no fluxo, nunca resolvidos para nomes de runtime.
Nada marcado done.

## Método

1. Downloads frescos via raw dos 5 contratos dos dossiês (SHAs conferem
   com os `evidence_refs` do `base_T023`); cópia local de
   `RECON_RUNTIME_HELPERS_2026-11-23.md` verificada por SHA (`cfd4ae09…`).
2. Censo próprio BL/B por word-scan exato sobre os 2 segmentos LOAD
   executáveis: `BL = (w & 0xfc000000) == 0x94000000`,
   `B = (w & 0xfc000000) == 0x14000000`,
   `alvo = pc + imm26_com_sinal × 4`. (Um primeiro scan com máscara
   errada `0x7c000000` retornou 0 para tudo; corrigido e re-medido —
   registrado aqui para não repetir o erro.)
3. Desassembly Capstone de 000032a8 (52 instruções) e da janela final de
   00008659; um site BL re-decodificado à mão
   (0x1923170, word `0x94099549` → `0x1b88694`).

## Provas

### Censo BL/B (segmentos executáveis, word-scan)

| helper | BL | B | papel (inferido) |
|---|---|---|---|
| 0x1b88694 | 58.688 | 10.701 | write barrier |
| 0x1b88980 | 80.246 | 0 | throw NullReferenceException |
| 0x1b88988 | 16.846 | 0 | throw IndexOutOfRangeException |
| 0x1b8885c | 72.606 | 7 | ClassInit (cctor guard) |
| 0x1b886e8 | 199.390 | 0 | lazy metadata-usage resolve |
| 0x1b886fc | 60.145 | 7 | type-load guard (dossiê) |
| 0x1b8884c | 23.467 | 0 | inferred throw (dossiê) |
| 0x1b88970 | 56.409 | 1 | allocation (dossiê) |
| 0x1b886e4 | 0 | 1 | tail target (dossiê) |

Soma BL dos 5 nomeados: 427.776 (referência: 1.244.738 BL brutos no censo
do T024). Limite: word-scan cru — uma word de dados dentro de um
segmento executável que por acaso decodifique como BL/B inflaria a
contagem; não é atribuição por método.

### Sites por dossiê (desassembly próprio)

**000032a8 `DestroyCurrentItems`:**

- `bl 0x1b886e8` em 0x1e64ae0 — lazy init (adrp/ldr GOT antes,
  `strb flag=1` depois, em 0x1e64ae8).
- `bl 0x1b88980` em 0x1e64b84 — null (array, elemento, `GetChild`).
- `bl 0x1b88988` em 0x1e64b88 — índice fora do limite (após `b.hs`).

**00008659 `OnBeforeSceneLoadStage3`:**

- `bl 0x1b886e8` em 6 sites (0x233d384, 0x233d3c0, 0x233d3fc, 0x233d428,
  0x233d454, 0x233d480).
- `bl 0x1b8885c` em 0x233d4b8, guardado por
  `ldr w9,[x8,#0xe0]; cbnz w9,skip` — exatamente o padrão do doc de
  helpers (o chamador testa `[klass+0xe0]` antes).
- `b 0x1b88694` em 0x233d4d8 (word `0x17e12c6f` decodificada à mão para
  o alvo), imediatamente após `str x19,[x0,#0x18]!` — store de referência
  em campo estático seguido de tail-branch para a barrier. O store de
  valor `str w20,[x8,#0x10]` em 0x233d43c não tem barrier — consistente
  com barrier só para stores de referência.
- `static_fields` +0xb8 re-observado aqui também (0x233d490, 0x233d4c0).

**00002d72:** nenhum helper na extensão de 4 bytes (só tail branch).

### Helpers extras (só do dossiê execute-next-frame, não re-desmontados)

- 0x1b886fc — type-load guard (nota U6 do dossiê); BL em 0x1cbedf0.
- 0x1b88970 — allocation (nota U6); 56.409 BL no censo.
- 0x1b8884c — throw inferido da NotSupportedException construída
  (U2/T8 do dossiê; semântica exata UNKNOWN); BL em 0x1cbedfc.
- 0x1b886e4 — tail target (`tail_targets` do dossiê); único B em
  0x198c8e8 (word `0x1407ef7f`), 0 BL.

Os papéis dos 4 extras são os rótulos inferidos do próprio dossiê,
citados como tal — não foram re-derivados aqui.

## Resíduos

- R-RUN-1: censo é word-scan; falta atribuição por método.
- R-RUN-2: nenhum helper resolvido para nome de runtime.
- R-RUN-3: papéis dos 4 extras são do dossiê, não re-desmontados.
- R-RUN-4: cross-check com os contratos do Grupo A pendente.

## Próximos passos

Ver `result.json` (`next_steps`).

## Cross-check com o Grupo A (feito 2026-12-20)

O dicionário de field offsets não se aplica a este filho (call sites de
runtime). O `result.json` do corroborate-dossiers do Grupo A existe
(18:08, 18.917 bytes); a comparação por site com seu `evidence.json`
não foi rodada neste passo — fica para a revisão independente (R-RUN-4).
