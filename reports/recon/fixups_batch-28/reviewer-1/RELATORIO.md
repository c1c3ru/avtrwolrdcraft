# Fix-ups do revisor 1 — lote 28, T026 (DEF-B9-1/2, DEF-BC-1/2, DEF-D2-1)

**Executor:** fix-ups reviewer-1 · **Data:** 2026-12-23 · **Base:** índice rev 2425,
T026 rev 2289–2425, SHA `54c246614c2f…`; `libil2cpp.so` SHA
`b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728`, 74.680.624 bytes
(reconfirmado por SHA antes de qualquer medição).
**Nenhuma escrita no GitHub. Nenhum veredito alterado. Nenhum filho virou `done`.**

## Resultado: 5/5 fix-ups aplicados

| Fix-up | Filho | Antes → Depois | Status |
|---|---|---|---|
| DEF-B9-1 | 020013b9 | `calls[]` 56 → 57 (+ BL de cauda 0x21f8d0c → 0x1b88980) | aplicado |
| DEF-B9-2 | 020013b9 | `taken_sites` 2 → 27; `edge_counts` 81/2 → 320/27 | aplicado |
| DEF-BC-1 | 020013bc | `calls[]` 70 → 73 (+ 3 BLs de cauda); distintos 24 → 27 | aplicado |
| DEF-BC-2 | 020013bc | `taken_sites` 3 → 59; `edge_counts` 52/3 → 416/59 | aplicado |
| DEF-D2-1 | 020013d2 | `taken_strict` 3 → 53 (forma direta, ver § D2) | aplicado |

## Como cada valor foi re-medido (antes de aplicar)

Script: `remeasure_fixups.py`, log: `remeasure_fixups.log` — **todos os valores
prescritos confirmados, 0 divergências**. Método, sem copiar nada da revisão:

- `.so` verificado por SHA-256 + tamanho; deltas ELF extraídos dos program
  headers (RX `0x4000`, primeiro LOAD `0x0`).
- Disassembly linear fresca com capstone 5.0.7 de cada janela MoveNext.
- Jump table decodificada mecanicamente das próprias instruções de despacho
  (`adrp` página + `add` offset → vaddr da tabela; `adr` → base;
  `ldrb`/`ldrh` → tamanho da entrada; `add …, lsl #2` → escala 4;
  `cmp w8, #N` → N+1 entradas), bytes da tabela lidos do `.so`:
  - b9: tabela 0xb56606, 4 entradas u8 [0, 168, 180, 190], alvos
    0x21f892c/0x21f8bcc/0x21f8bfc/0x21f8c24.
  - bc: tabela 0xb5660a, 19 entradas u16, 18 alvos distintos (0x21f9194 repetido).
  - d2: tabela 0xb56630, 9 entradas u16 [0, 9, 49, 193, 206, 228, 262, 222, 279],
    alvos 0x21fcfa0…0x21fd3fc.
- Caminhada CFG a partir da entrada da janela (fallthrough + alvos de branch +
  alvos BR resolvidos; BL/BLR caem através; `ret` terminal).
- Contagem de arestas: `ret` → RET; `br` → BR; `b` incondicional → taken;
  branch condicional (`b.cond`/`cbz`/`cbnz`/`tbz`/`tbnz`) → taken + fallthrough;
  demais (incl. BL/BLR) → fallthrough.
- Alvos de metadados conferidos por `vaddr` no `metadata_methods.jsonl` local
  (SHA `7d6a73ce…`, 120.743 linhas): 0x21ef108 =
  `Assembly-CSharp.dll!PWC.QA.Autoplay.QAAutoPlayLevel.RunGeneralCoroutine`
  (token 0x06006f05, file_offset 0x21eb108); 0x3ccbf8c =
  `UnityEngine.CoreModule.dll!UnityEngine.MonoBehaviour.StartCoroutine`
  (token 0x0600075c, file_offset 0x3cc7f8c); 0x1b88980 ausente da tabela
  (helper de runtime, `metadata_target: null`).
- Checagens pontuais confirmadas na re-medição: os 7 `cbz` para 0x21f8d0c em b9
  (0x21f89b4, 0x21f8bd4, 0x21f8c30, 0x21f8c58, 0x21f8c7c, 0x21f8ca0, 0x21f8cc0);
  em bc, `0x21f9628 b.lt #0x21f9778` (entrada do bloco de cauda) e
  `0x21f97a8 b #0x21f9768` (retorno ao epílogo); RET separado e disjunto de
  `taken` nos 3 filhos (b9 0x21f8d08, bc 0x21f9774, d2 0x21fd628).

Durante a re-medição, dois bugs do próprio script de medição foram encontrados
e corrigidos antes de qualquer aplicação (registrados aqui, não nos filhos):
o decode do despacho varria a janela inteira e pegava `cmp`/`adrp` dos corpos
de estado; e o `cmp` de bc (`cmp w8, #0x12`) era lido como decimal. Após as
correções, todas as contagens bateram exatamente com a prescrição.

## O que foi aplicado, por filho

### 020013b9 — DEF-B9-1 + DEF-B9-2
- `result.json`: `calls[]` + entrada
  `{"site": "0x21f8d0c", "kind": "BL", "target": "0x1b88980",
  "file_offset": "0x1b84980",
  "file_offset_source": "derived_elf_delta_not_metadata_pinned",
  "metadata_target": null, "in_span": false, "in_census_reachable": false}`;
  `calls_summary`: total 56 → 57, `bl` 56 → 57, `derived_delta` 56 → 57,
  + `"tail_block": 1`; `edge_counts`: {320, 27, 1, 1}; `taken_sites`: 27 sites;
  `edge_verification` reescrito declarando o escopo CFG-alcançável
  (entrada + alvos 0x21f892c/0x21f8bcc/0x21f8bfc/0x21f8c24);
  `divergences[0]` + chave `fixup_reviewer_1` registrando que o 38º BL do
  prévio é o BL de cauda alcançável, re-delimitado para fora do span e agora
  restaurado; `established[]`: "56 calls" → "57 calls".
- `claim.json`: "56 calls with file_offset" → "57 calls with file_offset".
- `notes.md`: linha 29 (arestas 81/2 → 320/27, escopo CFG-alcançável);
  linha 42 ("57 total … 19 from the census reachable set, 37 from the
  jump-table span, 1 from the shared tail block at 0x21f8d0c"); seção
  Divergences com a nota do 38º BL.
- `_evidence.json`: `calls_total`/`calls_bl`/`calls_derived_delta` 56 → 57.

### 020013bc — DEF-BC-1 + DEF-BC-2
- `result.json`: `calls[]` + 3 entradas do bloco de cauda (0x21f9780 →
  0x21ef108 `RunGeneralCoroutine`, `metadata_pinned_verbatim`, file_offset
  0x21eb108; 0x21f9794 → 0x3ccbf8c `MonoBehaviour.StartCoroutine`,
  `metadata_pinned_verbatim`, file_offset 0x3cc7f8c; 0x21f97ac → 0x1b88980,
  `derived_elf_delta_not_metadata_pinned`, file_offset 0x1b84980);
  `calls_summary`: total 70 → 73, `bl` 70 → 73, `metadata_pinned` 0 → 2,
  `derived_delta` 70 → 71, `metadata_targets_checked` 0 → 2,
  `metadata_targets_verbatim_vs_jsonl` 0 → 2, + `"tail_block": 3`,
  `"tail_block_distinct_targets": 3`, `"distinct_targets": 27`;
  `edge_counts`: {416, 59, 1, 1}; `taken_sites`: 59 sites;
  `edge_verification` reescrito com o escopo CFG-alcançável (entrada + 19
  alvos resolvidos, cf. `disassembly.jump_table.targets`); U3 em
  `prior_unknowns` + chave `fixup_batch28_note` (o texto do prévio foi
  preservado intacto): o bloco de cauda chama `MonoBehaviour.StartCoroutine`
  (0x21f9794) — U3 segue aberto; `established[]`: "70 calls" → "73 calls".
- `claim.json`: "70 calls with file_offset" → "73 calls with file_offset".
- `notes.md`: linha 29 (arestas 52/3 → 416/59, escopo CFG-alcançável);
  linha 42 ("73 total … 3 from the tail block at 0x21f9778–0x21f97ac (incl.
  RunGeneralCoroutine and MonoBehaviour.StartCoroutine). Distinct call
  targets: 27 reachable (24 recorded before this fix-up; the 3 tail-block
  targets are all new)."); U3 com a nota do `StartCoroutine`, U3 segue aberto.
- `_evidence.json`: `calls_total`/`calls_bl` 70 → 73, `calls_metadata_pinned`
  0 → 2, `calls_derived_delta` 70 → 71.

### 020013d2 — DEF-D2-1 (forma direta)
- **Escolha documentada:** substituição direta de `taken_strict_*` pelo
  recount CFG-alcançável (53), NÃO a alternativa renomear+acrescentar.
  Motivo: `census_taken_count: 3` já existe no mesmo objeto
  `remeasurement_batch28` e preserva o escopo do censo, de modo que os dois
  escopos continuam distinguíveis sem renomear; `taken_strict` passa a
  significar a recontagem estrita sobre o conjunto CFG-alcançável, como nos
  checks M4/M6 da revisão.
- `result.json`: `taken_strict_count` 3 → 53; `taken_strict_sites` → 53 sites;
  `taken_sites_match_census` true → false; `claim` (em `result.json` e em
  `claim.json`): frase do censo mantida intacta, acrescentado
  "(CFG-reachable recount over the full window: 53 taken, 1 RET)" ao lado.
- `notes.md`: linha 12 ("Strict taken count (CFG-reachable recount): 53
  (census taken: 3, unchanged — the census 3 are a subset of the 53); taken
  sites match the census: False …").
- `_evidence.json`: `taken_strict` 3 → 53, `taken_match_census` true → false.
- `calls[]` intacto (89/89), como prescrito.

## Verificação pós-aplicação

Script: `verify_fixups.py`, log: `verify_fixups.log` —
**todas as checagens passam** (re-medição fresca comparada arquivo a arquivo;
JSON válido nos 12 arquivos editados; `file_offset` presente e igual a
`target − 0x4000` em todas as entradas novas de `calls[]`; `calls[]`
ordenado por site; totais conferem com `len(calls[])`; `edge_verification`
declara o escopo CFG-alcançável e não mais afirma a recontagem do censo;
`proposed_verdict`/`status`/`state_in_queue` idênticos ao antes — nenhum filho
`done`).

**Varredura de valores antigos** (nos 4 arquivos novos de cada filho; `prior-*`
excluído por ser cópia verbatim): nenhum valor antigo sobrevive onde o fix-up
o substitui — "56 calls"/"56 total"/`fallthrough 81`/`"total": 56` etc. em b9;
"70 calls"/"70 total"/`fallthrough 52`/`"total": 70` etc. em bc;
`"taken_strict_count": 3`/`taken sites match the census: True` em d2.
Sobreviventes legítimos, todos de escopo do censo ou do prévio (não tocados):
b9/bc `linear_only_addresses` e notes.md:28 (definidos contra o grafo
alcançável do **censo**, não o CFG-alcançável — 0x21f8d0c e 0x21f9778–0x21f97ac
permanecem listados ali por definição); `reachable_instructions` 83/55
(escopo do censo); `jump_table.span_*` e `span_divergences` (escopo do span:
b9 37 BLs / prior 38, bc 60 BLs / 23 distintos); bc notes.md:53 (frase
verbatim do prévio, "23 distinct targets"); d2 `census_taken_count: 3`,
a parentética do censo "(102 instructions, 3 taken, 1 RET, 23 calls)" e os 3
registros `"kind": "taken"` do `flow_census`.

**Literal rejeitado:** `0x2d52630` ausente dos 12 arquivos novos; permanece
exatamente 1 ocorrência na cópia verbatim do prévio de 020013d2 (não tocada).

**Árvore:** comparado `tree_before.sha256` — nenhum outro arquivo sob
`children/` mudou ou foi apagado (nenhum outro filho tocado; `prior-*`
intactos). Nada lido ou executado em `~/workspace/avtrwolrdcraft`.

## Arquivos desta entrega (`fixups/reviewer-1/`)

- `RELATORIO.md` — este relatório.
- `remeasure_fixups.py` + `remeasure_fixups.log` — re-medição independente
  (todos os valores prescritos confirmados antes da aplicação).
- `apply_fixups.py` + `apply_fixups.log` — script aplicado.
- `verify_fixups.py` + `verify_fixups.log` — verificação pós-aplicação.
- `before/<cid>/{result,claim}.json, notes.md, _evidence.json` — snapshot
  pré-aplicação dos 3 filhos.
- `tree_before.sha256` — SHA-256 de todos os arquivos sob `children/` antes.
- `diffs/<cid>-<arquivo>.diff` — diff unificado por arquivo (12 diffs).

## Prontos para re-revisão

Os 3 filhos estão prontos para a re-revisão independente, que adjudica as
elevações de veredito (accept-partial → accept, se for o caso). Nada aqui
propõe elevação.
