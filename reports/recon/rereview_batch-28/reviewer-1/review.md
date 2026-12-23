# Re-revisão independente dos fix-ups do revisor 1 — T026, lote 28

**Re-revisor:** RE-REVISOR dos fix-ups do REVISOR 1 · **Data:** 2026-12-23 ·
**Base:** índice rev 2425; T026 vivo rev 2289–2425, SHA `54c246614c2f…`;
`libil2cpp.so` SHA `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728`,
74.680.624 bytes (reconfirmado por SHA antes de qualquer medição).

**Método.** Re-derivação independente a partir dos arquivos em disco — nada foi
aceito do relatório do executor (`fixups/reviewer-1/RELATORIO.md`) nem da
revisão 1 (`review/review-r1.md`, lida na íntegra antes de julgar) sem
re-medir: disassembly linear fresca com capstone 5.0.7 de cada janela MoveNext
a partir do `.so` verificado por SHA; jump table decodificada **mecanicamente
das próprias instruções de despacho** (`adrp` página + `add` offset → vaddr da
tabela; `adr` → base; `ldrb`/`ldrh` → tamanho da entrada; `add …, lsl #2` →
escala 4; `cmp w8, #N` → N+1 entradas), bytes da tabela lidos do `.so`;
caminhada CFG a partir da entrada da janela (fallthrough + alvos de branch +
alvos BR resolvidos; BL/BLR caem através; `ret` terminal); contagem de
arestas: `ret` → RET, `br` → BR, `b` incondicional → taken, branch
condicional (`b.cond`/`cbz`/`cbnz`/`tbz`/`tbnz`) → taken + fallthrough,
demais (incl. BL/BLR) → fallthrough. Deltas ELF extraídos dos program headers
(RX `0x4000`, primeiro LOAD `0x0`); nomes/tokens conferidos no
`metadata_methods.jsonl` local (120.743 linhas, SHA `7d6a73ce…`).
Nada escrito no GitHub; nenhuma proposta montada; nada lido ou executado
dentro de `~/workspace/avtrwolrdcraft`.

**Resultado geral: 223 checks independentes — 223 PASS, 0 FAIL.**
(b9 75/75, bc 86/86, d2 55/55, globais 7/7.) Quatro FAILs iniciais do meu
próprio script eram bugs do script, não dos arquivos — corrigidos e
re-executados com re-medição fresca: comparação de `kind` sensível a
maiúsculas (`"BL"` vs `"bl"` do capstone, alvos numericamente idênticos);
chave de `_evidence.json` de d2 aninhada sob `remeasurement`; padrão de
varredura `"taken": 2` que casava como substring de `"taken": 27`; e a frase
de U3 em bc ("stays open", não "segue aberto"). Após as correções, 223/223.

## Vereditos adjudicados (finais)

| Filho | R1 (antes do fix-up) | Adjudicado aqui | Checks | Defeitos restantes no escopo do fix-up |
|---|---|---|---|---|
| 020013b9 | accept-partial | **accept** ⬆ | 75/75 | nenhum |
| 020013bc | accept-partial | **accept** ⬆ | 86/86 | nenhum |
| 020013d2 | accept-partial | **accept** ⬆ | 55/55 | nenhum |

**Os 3 filhos são elevados de accept-partial para accept.** Nenhum filho vira
`done` em nenhuma hipótese (claim máximo `pending_candidate`, respeitado em
todos os 3; `proposed_verdict`/`status`/`state_in_queue` idênticos ao antes).
Todos permanecem `pending` na fila.

**Justificativa da elevação (adjudicada, não por inércia).** O defeito que
motivou o rebaixamento em R1 era de medição — omissão de BLs alcançáveis e
contagens taken erradas porque o gate dos trabalhadores media contra o escopo
do censo, não contra o conjunto CFG-alcançável. Os 5 fix-ups corrigem
exatamente esse defeito, e a correção foi re-derivada aqui do zero e conferida
set-for-set (ver § Medição). A substância já verificada em R1 (janelas,
jump tables, citações `.cs`, conjuntos de bloqueio, prévios verbatim) não foi
afetada. Os resíduos que permanecem — unknowns U1–U8 do contrato prévio
(MoveNext vazio no `.cs`, alvos não resolvidos, despacho BLR virtual,
scheduler) — são limites declarados do filho, não erros de medição deste
pacote: são o motivo de o status permanecer `pending_candidate`, não motivo
para aceitação parcial da medição. É o mesmo padrão do lote 27, em que
fix-ups bem aplicados levaram a elevações. Em bc, o fix-up ainda *fortalece*
o pacote: o bloco de cauda agora registra a chamada a
`MonoBehaviour.StartCoroutine`, com U3 honestamente mantido aberto (o que é
iniciado continua não estabelecido).

## Medição re-derivada (valores prescritos confirmados, 0 divergências)

- **020013b9** — janela 0x21f87f8–0x21f8d10, 326 instruções, **326/326
  CFG-alcançáveis** (nenhuma inalcançável). Jump table decodificada dos bytes:
  0xb56606, 4 entradas u8 [0, 168, 180, 190], alvos
  0x21f892c/0x21f8bcc/0x21f8bfc/0x21f8c24 — idênticos aos registrados.
  `taken_sites` 27/27 set-for-set; `edge_counts` {320, 27, 1, 1} exatos;
  `calls[]` 57/57 set-for-set com alvos idênticos. Os 7 `cbz` para 0x21f8d0c
  confirmados (0x21f89b4, 0x21f8bd4, 0x21f8c30, 0x21f8c58, 0x21f8c7c, 0x21f8ca0,
  0x21f8cc0); 0x21f8d0c é `bl #0x1b88980`. RET 0x21f8d08, disjunto de taken.
- **020013bc** — janela 0x21f90d0–0x21f97b0, 440 instruções, **440/440
  CFG-alcançáveis**. Jump table: 0xb5660a, 19 entradas u16
  [5, 31, 45, 75, 87, 0, 91, 0, 103, 115, 131, 148, 166, 181, 244, 270, 287,
  320, 337], base 0x21f9194 — idêntica à registrada (0x21f9194 repetido).
  `taken_sites` 59/59 set-for-set; `edge_counts` {416, 59, 1, 1} exatos;
  `calls[]` 73/73 set-for-set. Bloco de cauda confirmado: `0x21f9628 b.lt
  #0x21f9778` (entrada), `0x21f97a8 b #0x21f9768` (retorno ao epílogo),
  `0x21f9784 cbz x21, #0x21f97ac`; os 3 BLs: 0x21f9780 → 0x21ef108
  `RunGeneralCoroutine` (token 0x06006f05, file_offset 0x21eb108), 0x21f9794 →
  0x3ccbf8c `MonoBehaviour.StartCoroutine` (token 0x0600075c, file_offset
  0x3cc7f8c) — ambos conferidos nome/token/imagem/file_offset no
  `metadata_methods.jsonl` — e 0x21f97ac → 0x1b88980 (ausente da tabela,
  helper de runtime). Alvos distintos 27. RET 0x21f9774, disjunto de taken.
- **020013d2** — janela 0x21fce30–0x21fd634, 513 instruções, **513/513
  CFG-alcançáveis**. Jump table: 0xb56630, 9 entradas u16
  [0, 9, 49, 193, 206, 228, 262, 222, 279] — idêntica à registrada.
  `taken_strict_sites` 53/53 set-for-set; `calls[]` 89/89 intacto após o
  fix-up (set-for-set com alvos idênticos, incluindo o BLR 0x21fd5cc).
  RET 0x21fd628, disjunto de taken.
- **`file_offset`:** presente em todas as entradas `calls[]` dos 3 filhos e
  igual a `target − 0x4000` onde aplicável; as 2 entradas
  `metadata_pinned_verbatim` de bc conferem contra o jsonl; `calls[]`
  ordenado por site nos 3 filhos; totais conferem com `len(calls[])`.

## Consistência claim / notes / _evidence

- b9: `calls_summary` {total 57, bl 57, derived_delta 57, census 19 + span 37
  + tail 1}; `claim.json` "57 calls"; notes.md:29 (320/27, escopo
  CFG-alcançável) e :42 (19 + 37 + 1 cauda); `divergences[0]` +
  `fixup_reviewer_1` registram que o 38º BL do prévio é o BL de cauda,
  restaurado; `established[]` "57 calls".
- bc: `calls_summary` {total 73, bl 73, metadata_pinned 2, derived_delta 71,
  census 10 + span 60 + tail 3, distinct_targets 27};
  `metadata_targets_checked`/`verbatim_vs_jsonl` 2; `claim.json` "73 calls";
  notes.md:29 (416/59) e :42 (10 + 60 + 3, incl. RunGeneralCoroutine e
  StartCoroutine); U3 em `prior_unknowns` (`fixup_batch28_note`) e notes.md:68
  registra a chamada a `StartCoroutine` — **U3 segue aberto**.
- d2: `taken_strict_count` 53, `taken_sites_match_census` false,
  `census_taken_count` 3 preservado; `claim.json` e o `claim` em
  `result.json` mantêm a frase do censo intacta e acrescentam
  "(CFG-reachable recount over the full window: 53 taken, 1 RET)"; notes.md:12
  ("Strict taken count (CFG-reachable recount): 53 (census taken: 3,
  unchanged — the census 3 are a subset of the 53)"); `_evidence.json`
  `remeasurement.taken_strict` 53, `taken_match_census` false; `calls[]`
  intacto (89/89).
- `edge_verification` nos 3 filhos declara o escopo CFG-alcançável e não mais
  afirma a recontagem do censo.

## Varredura de valores antigos e literal rejeitado

- Valores antigos ausentes dos 4 arquivos novos de cada filho (padrões com
  delimitador exato, para não casar substring de 27/59/53): "56 calls",
  `"total": 56,`, `fallthrough 81`, `"taken": 2,` em b9; "70 calls",
  `"total": 70,`, `fallthrough 52`, `"taken": 3,` em bc;
  `"taken_strict_count": 3,`, "taken sites match the census: True" em d2.
- Literal rejeitado `0x2d52630`: ausente dos 12 arquivos novos; ocorre
  exatamente 1 vez em todo o diretório de d2, na cópia verbatim do prévio
  (`prior-batch-22/020013d2/result.json`, não tocada); ausente em b9 e bc.
  Confirma-se o julgamento de R1: exceção documentada de cópia verbatim,
  nenhum fix-up.
- Sobreviventes legítimos, todos de escopo do censo ou do prévio (não
  tocados): `linear_only_addresses` e notes.md:28 (ver § Julgamentos);
  `reachable_instructions` 83/55; `jump_table.span_*` e `span_divergences`
  (b9 37 BLs / prior 38, bc 60 BLs / 23 distintos); bc notes.md:53 (frase
  verbatim do prévio, "23 distinct targets"); d2 `census_taken_count: 3`, a
  parentética do censo "(102 instructions, 3 taken, 1 RET, 23 calls)" e os 3
  registros `"kind": "taken"` do `flow_census`.

## Árvore e integridade

- Comparado `fixups/reviewer-1/tree_before.sha256` (250 entradas): exatamente
  os 12 arquivos dos 3 filhos mudaram; nenhum outro arquivo sob `children/`
  mudou ou foi apagado; `prior-*` intactos.
- Snapshot `before/` autenticado: os 12 arquivos de `before/` têm SHA-256
  idênticos aos de `tree_before.sha256`; os 12 diffs em `fixups/reviewer-1/diffs/`
  reproduzem byte a byte o estado atual a partir de `before/`.
- `proposed_verdict`/`status`/`state_in_queue` idênticos ao antes nos 3
  filhos — nenhum filho `done`; nada além dos 5 fix-ups prescritos foi
  alterado nos arquivos.

## Julgamentos dos dois pontos de atenção do executor

### (a) Forma direta em DEF-D2-1 — ACEITÁVEL, nenhum fix-up adicional

A substituição direta de `taken_strict_*` (3 → 53) é aceitável. O argumento do
executor sustenta-se: `census_taken_count: 3` já existe no mesmo objeto
`remeasurement_batch28` e preserva o escopo do censo, de modo que os dois
escopos continuam distinguíveis sem renomear — e a distinção está pinada em
três lugares independentes, não só no objeto: `taken_sites_match_census:
false`, o `claim` (result.json e claim.json, frase do censo + contagem 53
lado a lado) e notes.md:12. A alternativa renomear + acrescentar, que o
revisor 1 declarou aceitável, não acrescentaria correção — só churn de
esquema. Ressalva registrada (observação, não defeito): o nome do campo
`taken_strict_*` não carrega escopo e seu significado mudou entre versões do
pacote (3 no escopo do censo → 53 no escopo CFG-alcançável); qualquer gate
futuro que compare `taken_strict_*` entre versões deve ler o rótulo de escopo
do claim/notes, não o nome do campo.

### (b) `linear_only_addresses` não alterado — ACEITÁVEL, nenhum fix-up adicional

A definição sustenta manter as listas intactas. Verificado: em b9, 243/243
endereços de `linear_only_addresses` são hoje CFG-alcançáveis; em bc,
385/385; em d2, os 411 de `linear_not_reachable` também. Isso **não** é uma
inconsistência, porque o campo é definido contra o grafo alcançável do
**censo**, não o CFG-alcançável: notes.md:28 diz textualmente "decoded but
outside the census reachable graph", e no `result.json` o campo forma um par
coerente com `reachable_instructions` (83/55, contagem do censo) — 83+243=326
e 55+385=440, aritmética verificável. Remover os endereços hoje alcançáveis
falsificaria o registro do censo; renomear o campo quebraria o esquema do
lote 28 que o gate e o verificador de R1 já consomem, sem ganho de correção.
O mesmo padrão vale para `linear_not_reachable` de d2 — tratamento
consistente nos 3 filhos. Ressalva registrada (observação, não defeito): o
nome nu do campo em `result.json`, sem rótulo de escopo adjacente, pode
induzir a erro um leitor que não leia notes.md:28 — todos os endereços
listados são hoje CFG-alcançáveis e aparecem em `taken_sites`/`calls[]`. É
um ponto para uma futura revisão de esquema (p. ex. `linear_only_vs_census`),
não um fix-up destes pacotes; nenhum claim em `claim.json`/`result.json`
afirma que esses endereços sejam inalcançáveis no sentido CFG.

## Defeitos restantes

**Nenhum defeito restante no escopo dos 5 fix-ups.** Limites conhecidos
declarados (não defeitos, já presentes no contrato prévio e no status
`pending_candidate`): b9 U1–U7; bc U1–U8 (U3 segue aberto apesar da nova
evidência de `StartCoroutine`); d2 U1–U8, 16 alvos distintos não resolvidos
(68 sites) + despacho BLR virtual; b9 com 0 alvos metadata-pinned (todos
derived-delta). Observações sem fix-up: a ressalva de escopo de
`taken_strict_*` (§a) e o nome de `linear_only_addresses` (§b).

## Escopo e arquivos desta re-revisão

- Escopo: somente os 3 filhos (020013b9, 020013bc, 020013d2) e os 5 fix-ups
  DEF-B9-1/2, DEF-BC-1/2, DEF-D2-1. Os demais filhos do lote 28 não foram
  re-verificados aqui.
- Entregáveis em `~/workspace/avtrwolrdcraft-t026/batch-28/review-rereview/reviewer-1/`:
  `review.md` (este arquivo), `review-020013b9.json`,
  `review-020013bc.json`, `review-020013d2.json`, `review.json`
  (consolidado), `rereview_checks.py` (verificador independente: ELF,
  capstone, decode de jump table, CFG, consistência, SHA de prévios, tabela
  de metadados), `rereview_checks.json` (saída bruta por check, 223 checks).
- Nenhuma escrita no GitHub; nenhuma proposta montada; nenhum arquivo sob
  `children/` foi alterado por esta re-revisão.
