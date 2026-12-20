# Revisão independente — T024/REFLECTION/call-sites (Onda B)

**Filho:** T024/REFLECTION/call-sites · **Onda:** B · **Revisor:** independente (não é o autor)
**Base:** main índice rev 2372, contagens 741/11/171/20/1, total 944; fragmento T024 vivo SHA `cc08f371…`
**Veredito proposto pelo autor:** accept-partial
**Veredito adjudicado:** **accept-partial** (igual ao proposto)
**Defeitos:** 1 (D1, severidade baixa, só documentação — não altera o veredito)

## Método da revisão

Re-derivação própria, sem usar o relatório do trabalhador como prova:

1. **Recontagens independentes** (stdlib apenas, `review_check_part1.py`): todas as
   contagens de `reflection_call_sites.jsonl`, `reflection_apis.jsonl` e `result.json`
   refeitas por soma direta; censo A→B comparado campo a campo; `reflection_apis.jsonl`
   comparado byte a byte com a Onda A; delta vaddr→file_offset re-derivado dos
   segmentos LOAD do ELF.
2. **Re-análise por busca reversa** (`review_check_part2.py`, Capstone, implementação
   própria — não importa `analyzer.py` nem `t024b_common.py`): para cada site amostrado,
   a instrução no site é decodificada e o alvo conferido; `x0` (e `x1` nos partials) é
   resolvido por def-use reverso no desassembly, com decodificação própria de entradas
   de uso (regra de token) e de literais de string (layout `(comprimento, offset)`,
   tiling verificado). Amostra aleatória de **110 sites** (8 de mão + 62 GTFH + 25 partial
   + 15 outros) e varreduras totais: **10.602 GTFH** (argumento x0) e **139 partial**
   (nome x1 + família x0).
3. **Verificação à mão** dos casos-chave no desassembly: o único resolved (0x31fd078),
   um caso de cada causa de GetTypeFromHandle (bloco não-token, cadeia campo/RGCTX
   0x25b42b4, base perdida 0x24e7948), os 5 desacordos restantes da amostra e os 8
   desacordos restantes dos partials.
4. **Bloco não-token re-decodificado**: amostra de 300 + varredura completa das 6.389
   entradas, com o critério completo de token (high32==0, bit0==1, tag 1/2, índice válido).
5. **Serialização global**: todas as 137 resoluções tag 5 e 17 tag 1/2 presentes em
   `call_args` conferidas contra decodificação própria; busca por truncamento.

Insumos verificados antes do uso: `libil2cpp.so` SHA `b63661fa…`, `global-metadata.dat`
SHA `1ea14cf5…` (iguais aos registrados em notes.md).

## Checks

| # | Check | Resultado |
|---|---|---|
| C1 | Call sites: 11.078 (B e A) | PASS |
| C2 | Status: resolved 1, partial 139, unknown 10.938; `result.json` confere | PASS |
| C3 | `by_api_status` recontado == `result.json` (20 APIs, soma 11.078) | PASS |
| C4 | Soma de `unknown_reasons` == 11.077 (10.938 + 139); recontagem do jsonl == `result.json` (114 motivos distintos) | PASS |
| C5 | GetTypeFromHandle: 10.602, todos unknown | PASS |
| C6 | Famílias GTFH por soma independente: non_token 6.031, field_load 3.142, load_from_unk 1.318, call_result 106, outros 5 (addr_load 4 + load_from_const 1); soma 10.602 | PASS |
| C7 | `load_from_unk` total (motivo exato): 1.335 | PASS |
| C8 | Tail calls: 158; mnemônicos nos 11.078 sites: `bl` 10.920 + `b` 158; 0 `blr` | PASS |
| C9 | Funções com sites: 3.803 distintas; 0 sem intervalo de função | PASS |
| C10 | Sites em funções com `br`: 2.172 em 554 funções distintas; 0 resolved entre eles (rebaixamento p/ partial não alterou contagens) | PASS |
| C11 | APIs de reflexão: 91; vaddr nulo 19; lista em `result.json` confere; nenhuma API nula tem site | PASS |
| C12 | Censo A→B verbatim campo a campo por site+api (exceto `target`/`target_unknown_reason`, substituídos por desenho na Onda B) | PASS |
| C13 | `reflection_apis.jsonl` byte-idêntico ao da Onda A | PASS |
| C14 | Partial por API: GetMethod 95, GetProperty 24, GetField 13, MethodBase.Invoke 6, PropertyInfo.GetValue 1; todo partial traz `name` ou `method` conhecido | PASS |
| C15 | Único resolved: `Assembly.Load` site 0x31fd078, nome I18N completo | PASS |
| C16 | 0 sites com `site_not_decoded_in_function_analysis` / `function_range_not_found` / `call_not_a_reflection_api_in_analysis` | PASS |
| C17 | Sem sites duplicados (11.078 sites distintos) | PASS |
| C18 | `function_coverage`: coverage_ok 3.803; `has_indirect_branch` 554 | PASS |
| C19 | Delta vaddr→file_offset 0x4000 re-derivado dos LOADs do ELF; 200 sites aleatórios mapeiam p/ file_offset único | PASS |
| C20 | Tiling de literais de string: 22.102 literais, 22.101/22.101 juncoes `offset[i+1]==offset[i]+length[i]`, fim exato (583.835 == 583.836−1) | PASS |
| C21 | Bloco não-token (0x42e55f8..0x42f1da0, 6.389 entradas): 0 entradas com forma completa de token tag 1/2 — amostra de 300 e varredura completa; fronteira exata (primeira entrada após o bloco, 0x42f1da8, é token genuíno `0x2000a849`) | PASS |
| C22 | Resolved 0x31fd078 verificado à mão: `adrp x8` + `ldr x8,[x8,#0x578]` → slot `.got` 0x41e3578 → uso 0x434ae48 → tag 5 índice 7233 → literal `I18N, Version=4.0.0.0, Culture=neutral, PublicKeyToken=0738eb9f132ed756`; caminho reto, sem salto entre o load e o `bl` | PASS |
| C23 | Amostra aleatória de 110 sites: instrução do site confere 110/110; x0: 100 AGREE / 5 INCONCLUSIVE / 5 DISAGREE — os 5 desacordos verificados à mão como worker-correto (ver § Desacordos resolvidos) | PASS |
| C24 | Varredura total GTFH (x0): 10.139 AGREE / 443 DISAGREE / 20 INCONCLUSIVE (todos unknown no worker); dos 443: 101 non_token com grounding, 271 field_load com offsets presentes, 66 writeback (mesmo status), 5 outros verificados em substância | PASS |
| C25 | Varredura total partial (nome x1): 138/139 AGREE; o restante (0x3f292e0, `Raycast`) verificado à mão: uso 0x4353000 → tag 5 idx 11385 → `Raycast`; slot `.got` 0x422d650 | PASS |
| C26 | Varredura total partial (x0): 130/139 AGREE; 8 restantes verificados à mão (5 field_load com offsets, 0x3446a88, 0x384ea34, 0x3a02580); 1 inconclusivo (0x384678c, worker unknown) | PASS |
| C27 | Serialização global: 137 resoluções tag 5 + 17 tag 1/2 em `call_args` conferem com decodificação própria; 0 divergências; 0 strings truncadas (nenhum valor curto espúrio) | PASS |
| C28 | Hex citados em notes.md conferem: slot 0x41d58d0 → uso 0x42e67c0; sites 0x1e0b274/0x1e0b338/0x1e0b3fc, 0x1c7303c, 0x25b42b4, 0x24e7948 no jsonl; 0x1b7b940 como callee em 1.526 `call_args`; 0x3296aa0 é o vaddr de `Assembly.Load` (19 sites) | PASS |
| C29 | Tabela de famílias GTFH em notes.md vs dados entregues (D1) | **FAIL** |
| C30 | `load_from_unk (1.345 no total)` em notes.md vs dados (D1) | **FAIL** |

## Defeitos

### D1 — notes.md: tabela de famílias de GetTypeFromHandle e total de `load_from_unk` defasados em relação aos artefatos entregues

**Severidade:** baixa (só documentação; os dados entregues estão certos e autoconsistentes).
**Evidência (recontagem independente de `reflection_call_sites.jsonl` + `result.json`):**

| família (GTFH) | notes.md | dados entregues |
|---|---|---|
| `non_token_block_6390` | 6.023 | **6.031** |
| cadeia de campo / RGCTX (`field_load:…`) | 3.140 | **3.142** |
| `load_from_unk` | 1.328 | **1.318** |
| resultado de chamada encadeado (`call_result:…`) | 106 | 106 ✓ |
| outros (`addr_load` 4 + `load_from_const` 1) | 5 | 5 ✓ |
| **total** | 10.602 | 10.602 ✓ |

- `result.json` (`unknown_reasons`) concorda com o jsonl: `non_token_block_6390` = 6.031,
  `load_from_unk` = 1.335 no total (1.341 contando motivos compostos que contêm o
  substring, ex. `type_load_from_unk`). O § "Resíduos" de notes.md afirma 1.345 — nenhum
  dos dois critérios dá 1.345.
- Origem provável: a tabela copiou o 6.023 do crosscheck do filho CLOSURES
  (`got_scan_summary.json`: `gtfh_sites_with_direct_slot_handle` = 6023 — contagem mais
  estrita, só handles diretos de slot) em vez da contagem final de motivos da Onda B
  (6.031), e as demais linhas parecem de um run anterior ao fix final: 10 sites migraram
  de `load_from_unk` para `non_token` (8) e `field_load` (2), compatível com o fix de
  `cbz`/`cbnz`/`tbz`/`tbnz` que deixou de invalidar registradores.
- Os 8 sites de diferença são reais no dado final: todos os 6.031 têm `call_args[0]` =
  `resolved_usage`/`non_token_block_6390` com `usage_vaddr` próprio; ex. 0x382fba8, cujo
  handle vem de `x28` carregado em 0x382eb28 (slot 0x41bda30 → uso 0x42e71c0), longe do
  site — fora do padrão "direto" do crosscheck, mas motivo `non_token` correto.

**Prescrição (fix-up, só notes.md — não tocar em jsonl/result.json):**
- corrigir a tabela para **6.031 / 3.142 / 1.318 / 106 / 5**;
- corrigir o total de `load_from_unk` para **1.335** (motivo exato) — ou 1.341 explicitando
  que a contagem inclui motivos compostos;
- registrar que 6.023 é a contagem do crosscheck CLOSURES (handles diretos de slot),
  não a contagem final de motivos.

## Desacordos resolvidos (amostra e varreduras — nenhum é defeito do trabalhador)

- **0x382fba8** (GTFH, non_token 0x42e71c0): `x28` é carregado uma única vez em
  0x382eb14/0x382eb28 (`adrp`+`ldr` → slot 0x41bda30 → uso 0x42e71c0); o site faz
  `ldr x0, [x28]` e chama. Meu resolvedor reverso não alcançou o definidor (a ~0x1000
  bytes, através de junções); o worker, com dominância, acertou. Grounding confirma:
  o uso 0x42e71c0 é carregado de slot `.got` na função.
- **0x2f7387c / 0x261a74c** (GTFH, field_load): cadeias conferidas instrução por instrução
  — ex. 0x2f7387c: `[[[x3+32]+192]+112]` (`ldr x9,[x20,#0x20]` → `ldr x9,[x9,#0xc0]` →
  `ldr x24,[x9,#0x70]`), exatamente a cadeia do worker. Orientado a dados (RGCTX),
  unknown correto.
- **0x316b728** (GTFH, `addr_load`) e **0x262a454** (GTFH, `load_from_const`): blocos de
  site alcançados por salto (alvos de `tbz`: 0x316b31c → 0x316b70c; 0x262a134 → 0x262a438);
  `x0` vem de `[x8+0x18]` com `x8` de predecessor por salto, sem nenhum load de uso
  `.got` no bloco do site. Status unknown correto; o sub-motivo é a leitura do analisador
  sobre a base — não afeta contagens relevantes (são 5 sites no total).
- **0x3446a88** (GetProperty partial, `type_uninitialized`): `x0 = x24 = [sp,#8]`; o slot
  contém um registrador callee-saved espilhado no prólogo (valor vindo do chamador, não
  rastreado) — reproduzido rodando o analisador: `SET x24 <- ('unk','uninitialized')`
  no `ldr` de 0x3446a20. Partial correto (nome `Item` conhecido, tipo desconhecido).
- **0x384ea34** (GetProperty partial, `type_runtime_type_of_object:function_parameter`):
  `x0` é o resultado de `Object.GetType` (bl 0x339ac34, mdi 40441) sobre `x23`, que carrega
  o parâmetro `x4` através do laço. Tipo desconhecido correto.
- **0x3a02580** (GetMethod partial, `type_load_from_unk`): `x0 = [x8,#0x10]` com
  `x8 = csel x0, xzr, eq` após `blr` e caminhada em tabela de interface — genuinamente
  orientado a dados. Unknown correto.
- **66 sites writeback** (GTFH): o worker registra `load_from_unk` onde minha leitura
  mantém a cadeia `field_load` através de base com writeback (`ldr …, […]!`). O analisador
  marca a base como `writeback_ptr` (desconhecida) — leitura conservadora e defensável;
  o status é unknown nos dois lados e a cadeia não termina em uso decodificável, então
  nenhuma resolução é perdida. Diferença de taxonomia de motivo, não de veredito.
- **20 sites GTFH inconclusivos** (meu método para em `b` que desvia): todos unknown no
  worker; verificação passou pelo grounding.
- **0x3f292e0** (`Raycast`, único nome não confirmado pela varredura): verificado à mão
  (ver C25).

## Observações (não-defeitos)

- **O1 — o critério ingênuo de token engana.** Aplicar só os bits baixos (bit0==1,
  tag 1/2) às 6.389 entradas do bloco não-token encontra 867 "tag 1/2" — mas todas têm
  high32 ≠ 0 (hashes de 64 bits, ex. `0xbc77073557a7722f`). Tokens genuínos fora do bloco
  têm high32 == 0 e índice < 46.980 (ex. `0x000000002000a849`, idx 21540). Com a forma
  completa, são **0** tag 1/2 no bloco. A alegação do trabalhador está correta; o 867 não
  a contradiz — fica registrado para que ninguém "refute" o veredito com o critério errado.
- **O2 — 6.023 vs 6.031.** O crosscheck CLOSURES conta handles diretos de slot; o dado
  final conta motivos. A diferença de 8 é de definição, não de erro nos dados (ver D1).
- **O3 — limites do meu método.** Minha busca reversa é em linha reta, sem CFG nem modelo
  de pilha: não reproduz definidores que atravessam saltos que desviam nem valores
  espilhados em slots de pilha. Onde ela não alcançou, a verificação foi feita por
  grounding (uso referenciado na função / offsets da cadeia presentes) e inspeção manual.
  Isso limita a força da confirmação nesses ~4% de sites, sem apontar erro do trabalhador.
- **O4 — o único `resolved` não depende de tipo.** `Assembly.Load` com o nome completo do
  assembly é a única resolução possível sem decodificar o bloco não-token; nenhum outro
  site tem argumento-resolvido que o trabalhador tenha deixado passar: a varredura total
  confirma 0 resolved em GetTypeFromHandle e 0 resolved fora do site 0x31fd078.

## Veredito adjudicado

**accept-partial.** A análise de strings/argumentos foi feita por item nos 11.078 sites
(1 resolved verificado à mão, 139 partial com nomes verificados, 10.938 unknown com motivo
exato e causas estruturais confirmadas por re-derivação independente). O resíduo dominante
(bloco não-token, 6.031 sites) é estrutural: o handle só existe em tempo de execução —
re-decodificação independente das 6.389 entradas confirma 0 tokens tag 1/2. Nenhum alvo foi
forçado; nada foi inventado; nenhuma resolução foi perdida nos checks. O único defeito (D1)
é de documentação em notes.md e não muda nenhuma contagem entregue; o fix-up é trivial.

## Arquivos desta revisão

- `review.md` (este arquivo) e `review.json`
- `review_check_part1.py` — recontagens independentes (38 checks)
- `review_check_part2.py` — re-derivação por busca reversa + varreduras totais + grounding
