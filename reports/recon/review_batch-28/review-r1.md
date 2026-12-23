# Revisão independente 1 — T026, lote 28 (grupos A e B)

**Revisor:** REVISOR INDEPENDENTE 1 · **Data:** 2026-12-23 · **Base:** índice rev 2425
(743/11/175/20/1, total 950); T026 rev 2289–2425, SHA `54c246614c2f…`;
`libil2cpp.so` SHA `b63661fa…`, 74.680.624 bytes.

**Método.** Re-derivação independente a partir dos arquivos em disco — nada foi
aceito do relatório dos trabalhadores sem re-medir: disassembly linear fresca com
capstone 5.0.7 de cada janela MoveNext a partir do `.so` verificado por SHA;
caminhada CFG a partir da entrada da janela (fallthrough + alvos de branch +
alvos BR das jump tables resolvidas; BL/BLR caem através; `ret` terminal);
`file_offset` re-derivado dos program headers ELF (delta RX `0x4000`, primeiro
LOAD `0x0`); citações `.cs` conferidas linha a linha em `inputs/cs/`; conjuntos
`blocking_unknowns[]` comparados entre `claim.json` / `result.json` / `notes.md`;
prévios comparados byte a byte (SHA-256) com as origens em
`batch-20-24/batch-21|22/`; nomes resolvidos conferidos no
`metadata_methods.jsonl` local (120.743 linhas, SHA `7d6a73ce…`).
Nada escrito no GitHub; nenhuma proposta montada; nada lido ou executado dentro
de `~/workspace/avtrwolrdcraft`.

**Resultado geral: 394 checks independentes — 384 PASS, 10 FAIL.**
Os 10 FAILs concentram-se em 3 filhos (020013b9, 020013bc, 020013d2), todos da
mesma classe: as contagens de `taken`/arestas cobrem só o prólogo alcançável
pelo censo, não o conjunto CFG-alcançável que inclui os corpos de estado das
jump tables já resolvidas pelos próprios trabalhadores; e 020013b9/020013bc
ainda omitem call sites alcançáveis do `calls[]`.

> Nota sobre os gates dos trabalhadores: o gate do grupo A
> (`work/group-a/gate_results.json`, 251 PASS / 0 FAIL / 7 N/A) comparou
> taken/calls contra o escopo do censo — por isso não capturou estes defeitos.
> O número "480 checks, 0 falhas" do grupo B, citado no handoff, **não foi
> localizado em nenhum arquivo entregue do lote 28** e não é usado aqui; a
> contagem independente do grupo B é 199 checks (cb 38 + cd 37 + d2 50 +
> dc 37 + df 37), 2 FAIL, ambos em 020013d2.

## Vereditos adjudicados

| Filho | Proposto | Adjudicado | Checks | Defeitos |
|---|---|---|---|---|
| 020013b0 | accept | **accept** | 37/37 | — |
| 020013b1 | accept | **accept** | 37/37 | — |
| 020013b9 | accept | **accept-partial** ⬇ | 36/40 | DEF-B9-1, DEF-B9-2 (moderados) |
| 020013bc | accept | **accept-partial** ⬇ | 33/37 | DEF-BC-1, DEF-BC-2 (moderados) |
| 020013ca | accept-partial | **accept-partial** | 39/39 | — (decisão de escopo pendente mantida) |
| 020013cb | accept | **accept** | 38/38 | — |
| 020013cd | accept | **accept** | 37/37 | — |
| 020013d2 | accept | **accept-partial** ⬇ | 48/50 | DEF-D2-1 (moderado) |
| 020013dc | accept | **accept** | 37/37 | — |
| 020013df | accept | **accept** | 37/37 | — |

**3 vereditos rebaixados** (b9, bc, d2: accept → accept-partial). Nenhum filho
foi para `pending` documentado: os defeitos são omissões/contagens erradas na
medição nova, não no contrato prévio parcial — e nenhum veredito propõe `done`
(claim máximo `pending_candidate`, respeitado em todos). Todos os 10 filhos
permanecem `pending` na fila.

## Defeitos com fix-ups prescritos

### DEF-B9-1 (moderado) — 020013b9: `calls[]` omite um BL alcançável no bloco de cauda

- **Fato:** janela 0x21f87f8–0x21f8d10, 326 instruções, todas CFG-alcançáveis.
  O site `0x21f8d0c` é `bl #0x1b88980` (última instrução da janela), alvo de
  **7 `cbz`** dentro dos corpos de estado da jump table resolvida
  (0x21f89b4, 0x21f8bd4, 0x21f8c30, 0x21f8c58, 0x21f8c7c, 0x21f8ca0, 0x21f8cc0)
  — o alvo compartilhado de falha do null-guard. Registrado: 56 calls
  (19 censo + 37 span); alcançável: **57**. Os trabalhadores listaram
  0x21f8d0c como endereço linear-only (notes.md:28) e o excluíram.
  Alvo 0x1b88980 é helper de runtime, fora da tabela local.
- **Proveniência:** o prévio (batch-21) contava 38 BLs no span — o 38º era
  este BL de cauda (a lista de 17 alvos do prévio inclui 0x1b88980). A
  divergência registrada ("prior 38 → re-medido 37") está correta **para o
  span delimitado** (0x21f892c–0x21f8cf3), mas o 38º BL do prévio foi
  re-delimitado para fora do `calls[]`, não corrigido.
- **Fix-up:** `result.json` → `disassembly.calls`: acrescentar
  `{"site": "0x21f8d0c", "kind": "BL", "target": "0x1b88980",
  "file_offset": "0x1b84980",
  "file_offset_source": "derived_elf_delta_not_metadata_pinned",
  "metadata_target": null, "in_span": false, "in_census_reachable": false}`;
  `calls_summary`: total 56 → 57, `derived_delta` 56 → 57, com contabilidade
  do bloco de cauda; `claim.json`: "56 calls" → "57 calls"; `notes.md:42`:
  "...19 from the census reachable set, 37 from the jump-table span, 1 from
  the shared tail block at 0x21f8d0c"; `divergences[0]`: registrar que o 38º
  BL do prévio é o BL de cauda alcançável, re-delimitado para fora do span,
  agora restaurado no `calls[]`.

### DEF-B9-2 (moderado) — 020013b9: `taken_sites` / `edge_counts` só cobrem o prólogo do censo

- **Fato:** registrado `taken` = 2, `edge_counts` = {fallthrough 81, taken 2,
  BR 1, RET 1}. Recontagem CFG-alcançável (entrada + alvos BR 0x21f892c /
  0x21f8bcc / 0x21f8bfc / 0x21f8c24): **fallthrough 320, taken 27, BR 1,
  RET 1** (349 arestas / 326 instruções). Faltam 25 sites de branch dos
  corpos de estado, incluindo os 7 `cbz` para 0x21f8d0c. O texto de
  `edge_verification` ("Taken was recounted strictly from the disassembly")
  é falso para o disassembly alcançável completo. RET está correto e
  separado (0x21f8d08), nunca contado como taken.
- **Fix-up:** `taken_sites` := os 27 sites CFG-alcançáveis
  (0x21f8814, 0x21f890c, 0x21f8944, 0x21f8958, 0x21f8960, 0x21f89b4, 0x21f89d4,
  0x21f89ec, 0x21f89f4, 0x21f8a8c, 0x21f8aa0, 0x21f8aa8, 0x21f8b18, 0x21f8b30,
  0x21f8b38, 0x21f8bc8, 0x21f8bd4, 0x21f8bf8, 0x21f8c20, 0x21f8c30, 0x21f8c3c,
  0x21f8c58, 0x21f8c7c, 0x21f8c84, 0x21f8ca0, 0x21f8cc0, 0x21f8cf0);
  `edge_counts` := {fallthrough 320, taken 27, BR 1, RET 1};
  `edge_verification`: declarar o escopo da recontagem como o conjunto
  CFG-alcançável (entrada + alvos da jump table resolvida).

### DEF-BC-1 (moderado) — 020013bc: `calls[]` omite 3 BLs alcançáveis no bloco de cauda, 2 nomeáveis

- **Fato:** janela 0x21f90d0–0x21f97b0, 440 instruções, todas CFG-alcançáveis.
  O bloco de cauda em 0x21f9778 é alcançado por `0x21f9628 b.lt #0x21f9778`
  (dentro dos corpos de estado) e retorna com `0x21f97a8 b #0x21f9768`
  (epílogo). Seus 3 BLs faltam no `calls[]`: registrado 70 (10 censo + 60
  span); alcançável: **73**. Os trabalhadores listaram 0x21f9778–0x21f97ac
  como linear-only (notes.md:28) e os excluíram. A omissão é herdada do
  limite do span do prévio (0x21f9194–0x21f9768, 60 BLs, igual no batch-21)
  — mas o lote 28 entrega o `calls[]` incompleto do mesmo jeito.
- **Os 3 sites omitidos (verificados na tabela local):**
  - `0x21f9780` → 0x21ef108 = `PWC.QA.Autoplay.QAAutoPlayLevel.RunGeneralCoroutine`
    (token 0x06006f05, file_offset 0x21eb108);
  - `0x21f9794` → 0x3ccbf8c = `UnityEngine.MonoBehaviour.StartCoroutine`
    (token 0x0600075c, file_offset 0x3cc7f8c) — **chamada de
    scheduler/driver, diretamente relevante ao unknown U3** (o que é iniciado
    continua não estabelecido, então U3 permanece aberto);
  - `0x21f97ac` → 0x1b88980 (helper de runtime, fora da tabela,
    file_offset 0x1b84980).
  - Os 3 alvos são novos alvos distintos (registrado 24 → alcançável 27).
- **Fix-up:** `result.json` → `disassembly.calls`: acrescentar as 3 entradas
  (as duas primeiras com `file_offset_source: metadata_pinned_verbatim` e o
  `metadata_target` correspondente; a terceira com
  `derived_elf_delta_not_metadata_pinned`); `calls_summary`: total 70 → 73,
  `metadata_pinned` 0 → 2, `derived_delta` 70 → 71, com contabilidade do
  bloco de cauda; `claim.json`: "70 calls" → "73 calls"; `notes.md:42`:
  "...10 from the census reachable set, 60 from the jump-table span, 3 from
  the tail block at 0x21f9778–0x21f97ac (incl. RunGeneralCoroutine and
  MonoBehaviour.StartCoroutine)"; registrar em U3 que o bloco de cauda chama
  `MonoBehaviour.StartCoroutine` (0x21f9794) — U3 segue aberto.

### DEF-BC-2 (moderado) — 020013bc: `taken_sites` / `edge_counts` só cobrem o prólogo do censo

- **Fato:** registrado `taken` = 3, `edge_counts` = {fallthrough 52, taken 3,
  BR 1, RET 1}. Recontagem CFG-alcançável (entrada + 19 alvos BR):
  **fallthrough 416, taken 59, BR 1, RET 1** (477 arestas / 440
  instruções). Faltam 56 sites, incluindo 0x21f9628 (`b.lt #0x21f9778`),
  0x21f9784 (`cbz x21, #0x21f97ac`) e 0x21f97a8 (`b #0x21f9768`). Mesmo texto
  de `edge_verification` superlativo que em 020013b9. RET correto e separado
  (0x21f9774).
- **Fix-up:** `taken_sites` := os 59 sites CFG-alcançáveis
  (0x21f90e8, 0x21f9174, 0x21f919c, 0x21f91a4, 0x21f91e4, 0x21f920c, 0x21f9218,
  0x21f9220, 0x21f9244, 0x21f9254, 0x21f9294, 0x21f92bc, 0x21f92c8, 0x21f92ec,
  0x21f92fc, 0x21f9308, 0x21f932c, 0x21f9338, 0x21f935c, 0x21f9368, 0x21f939c,
  0x21f93a8, 0x21f93e0, 0x21f93ec, 0x21f9400, 0x21f9428, 0x21f9434, 0x21f9464,
  0x21f9470, 0x21f9490, 0x21f9498, 0x21f94b0, 0x21f94c8, 0x21f94d0, 0x21f94d8,
  0x21f94e8, 0x21f9500, 0x21f9538, 0x21f953c, 0x21f9560, 0x21f959c, 0x21f95c8,
  0x21f960c, 0x21f9618, 0x21f9628, 0x21f962c, 0x21f9634, 0x21f9640, 0x21f9654,
  0x21f966c, 0x21f9690, 0x21f96d4, 0x21f96e0, 0x21f96f0, 0x21f972c, 0x21f9734,
  0x21f9738, 0x21f9784, 0x21f97a8); `edge_counts` := {fallthrough 416, taken
  59, BR 1, RET 1}; ajustar `edge_verification` para o escopo CFG-alcançável.

### DEF-D2-1 (moderado) — 020013d2: `taken_strict` cobre só o prólogo do censo, não a janela disassemblada

- **Fato:** registrado `taken_strict_count` = 3, `taken_strict_sites` =
  [0x21fce58, 0x21fcf80, 0x21fd4f4]. O mesmo registro disassembla a janela
  completa (513 instruções, 89 call sites), mas a contagem "strict" omite 50
  sites de branch alcançáveis nos corpos de estado. Recontagem
  CFG-alcançável: **fallthrough 499, taken 53, BR 1, RET 1** (554 arestas /
  513 instruções). Os 3 sites registrados são genuinamente alcançáveis (sem
  falsos positivos) e o `claim.json` delimita o 3 ao escopo do censo — é uma
  recontagem rotulada errado/incompleta, não um número fabricado. `calls[]`
  está completo (89/89 alcançáveis, todos os `file_offset` re-derivados).
- **Achado principal de 020013d2 verificado e NÃO afetado:** o check (a) da
  revisão de exclusão **FALHA de forma direta** — 13 alvos BL novos / 20
  sites nomeados na tabela local, incluindo
  `PWC.CameraMovementClampper.TweenToXPosition` no alvo **0x206d4bc**
  (token 0x0600567e, 3 params, file_offset 0x20694bc; alvo é instrução real).
  Jump table 9/9 verificada dos bytes do `.so` (palavra adrp 0xd0ff4ac9 em
  0x21fcf88 → página 0xb56000, tabela 0xb56630, 9 entradas u16, alvos
  0x21fcfa0 + entrada×4, todos inícios reais de instrução). 16 alvos
  distintos (68 sites) seguem sem resolução + despacho BLR virtual (U1, U2).
- **Fix-up:** `remeasurement_batch28.taken_strict_count`: 3 → 53;
  `taken_strict_sites` := os 53 sites CFG-alcançáveis
  (0x21fce58, 0x21fcf80, 0x21fcfc0, 0x21fcfcc, 0x21fcfd8, 0x21fcfe0, 0x21fd060,
  0x21fd0a0, 0x21fd0b8, 0x21fd0bc, 0x21fd0c4, 0x21fd0d0, 0x21fd0f4, 0x21fd10c,
  0x21fd118, 0x21fd150, 0x21fd178, 0x21fd180, 0x21fd190, 0x21fd1a8, 0x21fd1fc,
  0x21fd208, 0x21fd224, 0x21fd244, 0x21fd250, 0x21fd2a0, 0x21fd2b0, 0x21fd2d4,
  0x21fd314, 0x21fd32c, 0x21fd33c, 0x21fd374, 0x21fd380, 0x21fd384, 0x21fd390,
  0x21fd3b4, 0x21fd3f8, 0x21fd408, 0x21fd470, 0x21fd488, 0x21fd4a8, 0x21fd4b8,
  0x21fd4d8, 0x21fd4ec, 0x21fd4f4, 0x21fd508, 0x21fd544, 0x21fd550, 0x21fd564,
  0x21fd580, 0x21fd594, 0x21fd5a0, 0x21fd5b0). Alternativa aceitável: renomear
  o campo atual de 3 sites para `census_taken_*` (já existe
  `census_taken_count`) e acrescentar `reachable_taken_count` /
  `reachable_taken_sites` = 53 / lista acima, para os dois escopos nunca mais
  se confundirem. `claim.json`: a frase do escopo do censo está correta como
  escrita; acrescentar a contagem taken do escopo alcançável (53) ao lado.

## Julgamento do literal rejeitado `0x2d52630` (020013d2)

**ACEITÁVEL como exceção documentada de cópia verbatim — nenhum fix-up.**
O literal ocorre exatamente uma vez em todo o diretório do filho, dentro de
`prior-batch-22/020013d2/result.json` (o carry verbatim do batch-22), no
registro do próprio prévio documentando seu misread corrigido: "table vaddr
0x2d52630 was a misread of capstone's adrp output… table vaddr 0xb56630".
Não aparece em **nenhum** arquivo novo do lote 28 (`result.json`,
`claim.json`, `notes.md`, `_evidence.json` limpos — check R1 PASS nos 10
filhos). A re-medição do lote 28 usa a tabela corrigida 0xb56630,
re-verificada aqui a partir dos bytes do `.so`. Apagar o literal do arquivo
do prévio falsificaria o registro transportado; a cópia verbatim deve
mantê-lo intacto.

## Itens verificados e confirmados (amostra do que passou)

- **Janelas e bytes:** SHA-256 e tamanho de todas as 10 janelas conferem com
  a extração fresca do `.so`; contagens de instruções conferem
  (b0 842, b1 222, b9 326, bc 440, ca 537, cb 188, cd 73, d2 513, dc 119,
  df 194).
- **Jump table 020013b9:** span 0x21f892c–0x21f8cf3 com **37 BLs e 15 alvos
  distintos** confirmados (prévio 38/17) — a divergência registrada está
  correta para o span delimitado; ver DEF-B9-1 sobre o 38º BL.
- **Float `.rodata` 0.3 (020013cb):** bytes `9a99993e` lidos no offset
  0xb30110 (primeiro LOAD, delta 0x0), float32 LE 0.3. Confirmado.
- **Citações `.cs` corrigidas:** cd 267–305 (linha 306 em branco, fecho em
  305); d2 com 9 correções (classe 17–56; `.ctor` 40; `MoveNext` 42;
  `Reset` 51; `Dispose` 54; `get_Current` [45, 48]; `Run` 64; atributo
  `RunCoroutine` 66; closure 5–14); dc 6–17; df 6–18 — todas conferidas
  contra os arquivos `.cs` inalterados.
- **Despacho async:** re-medido instrução por instrução nos 10 filhos e
  idêntico ao registrado (incl. a sequência adrp/add/adr/ldrh/add/br da
  jump table de d2).
- **`file_offset`:** presente em **todas** as entradas `calls[]` dos 10
  filhos e re-derivado corretamente (delta ELF 0x4000; tabelas 0xb56xxx com
  delta 0x0); entradas metadata-pinned conferidas nome/token/imagem/
  file_offset na tabela local; BLR com `file_offset` nulo.
- **RET vs taken:** 1 RET por janela, nomeado separadamente, nunca contado
  como taken, em todos os 10 filhos.
- **Stubs inalcançáveis corretamente excluídos:** b1 (2 endereços), dc (4),
  df (12) — landing pads duplicados (`b #alvo` em sequência) sem aresta de
  entrada normal; as contagens taken/calls dos trabalhadores coincidem com o
  conjunto CFG-alcançável nesses filhos.
- **Conjuntos de bloqueio:** `blocking_unknowns[]` idênticos em claim /
  result / notes nos 10 filhos; `scheduler_unknown` idêntico e dentro do
  conjunto; nenhuma exclusão silenciosa (bloqueio + excluídos = todos os ids
  prévios, cada exclusão justificada); ids U\<n\> únicos e semanticamente
  distintos.
- **Prévios verbatim:** todos os arquivos transportados byte-idênticos
  (SHA-256 + tamanho) aos valores registrados e às origens em
  `batch-20-24/batch-21|22/`; vereditos prévios todos `partial`. A
  discrepância fila-viva (trabalho prévio existe apesar de `attempts=[]` /
  `review=null`) está registrada, não corrigida, em todos os filhos.
  O refetch `prior-batch-22-fresh22/` de 020013ca está documentado
  (notes.md:52, `prior_work.review_refetch_files`) e é byte-idêntico ao
  prévio transportado.
- **020013ca:** decisão de escopo pendente do usuário (subscrição de
  `TryOverrideGetPointerPositionForDragAction`, review_batch-22 §6.4)
  corretamente mantida — segue **accept-partial**, NÃO promovido.

## Escopo e arquivos desta revisão

- Escopo do revisor 1: os 10 filhos acima (grupos A e B). Grupos C e D
  (020013e3–020013f4) fora de escopo.
- Entregáveis em `~/workspace/avtrwolrdcraft-t026/batch-28/review/`:
  `review-r1.json` (+ cópia idêntica `review.json`), `review-r1.md` (este
  arquivo), `checks_raw.json` (saída bruta por check, 394 checks),
  `review_checks.py` (verificador independente: ELF, capstone, CFG,
  consistência, SHA de prévios, tabela de metadados), `cfg_walk.py`
  (caminhada CFG usada para delimitar taken/calls).
  (`review.md` neste diretório pertence ao revisor independente 2, grupos
  C+D — não tocado por esta revisão.)
- Nenhuma escrita no GitHub; nenhuma proposta montada.
