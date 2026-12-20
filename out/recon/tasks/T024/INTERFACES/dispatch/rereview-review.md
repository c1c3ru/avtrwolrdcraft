# Re-revisão independente — T024/INTERFACES/dispatch, Onda B, fix-ups D-B1–D-B5

**Veredito adjudicado: accept-partial — SUSTENTADO** (o veredito proposto pelo
autor da corrida 6). Todos os cinco fix-ups foram re-derivados e verificados
nos arquivos aplicados, com código próprio (nada do gerador executado, nada
do relatório do trabalhador tomado como prova). O join entregue está correto
onde foi entregue; o resíduo restante (6.277 sites, 31,9%) é limitação
estática quantificada com causa por site, não defeito a corrigir nesta
etapa — por isso o veredito permanece accept-partial e não sobe para accept.

## Método da re-revisão

- Diff por site corrida 5 → corrida 6 nas 83.719 linhas (mesma ordem, mesmo
  conjunto de sites), com tabela de transições completa; recontagem
  independente de classes, `by_other_kind`, joins, conjuntos e
  implementações, conferida contra `result.json`/`notes.md`/`fixup.md`.
- Varreduras de `"implementations"` e `unknown_reason` (obsoleto e por
  classe/join) nos dois `.jsonl`; checagem de consistência join total
  (13.423 linhas joined × `interface_join_sets.jsonl`, por
  `join_key` = `interface_types_index:method_index`).
- HPB (`0x2058174`) comparado campo a campo corrida 5 → 6.
- Amostragem independente **por bytes** em `libil2cpp.so` (SHA verificado
  `b63661fa…`, capstone 5.0.7, meu próprio parser ELF + disassembler):
  14 sites distintos dos 191 novos `no_interface_got` (12 aleatórios,
  semente 20261220, + os 3 amostrados pela revisão), 5 dos 62 novos joined,
  e os 7 novos delegates — BLR real, loop, definidor do registrador-interface
  e corroboração conferidos na instrução.
- Leitura integral do diff do gerador (`run_onda_b_fixed.diff`, 126 linhas)
  e verificação da decisão `t024_common.py` por grep nos geradores e nos
  scripts de revisão (rótulos, leitores por rótulo, asserções dependentes).

## Checks

| # | Check | Resultado |
|---|-------|-----------|
| R1 | Inventário 83.719 linhas; mesma ordem e mesmo conjunto de sites corrida 5 → 6 | PASS |
| R2 | Classes corrida 6: virtual 30.639 / delegate 5.802 / other 27.578 / interface 19.700 | PASS (exatas; Δ = +253 interface, +7 delegate, −260 other) |
| R3 | Transições por site: exatamente 5.360 mudanças, 8 linhas de transição, nenhuma fora do previsto | PASS (ver D-B1/D-B2) |
| R4 | D-B1: 5.353 `ldr_from_ptr_no_offset` → 253 interface (62 joined + 191 `no_interface_got`) + 5.100 other (5.061 `slot_base_definer_ldr`, 31 `slot_base_definer_ldp`, 6 `slot_base_mov_no_definer`, 1 `slot_base_no_definer`, 1 `slot_base_from_bl`); 0 restantes | PASS |
| R5 | D-B1: os 3 amostrados pela revisão (0x2dfd358, 0x192e144, 0x2611ca8) agora `interface`/`no_interface_got`; `b.eq` partilhado 0x3e589a4 inalterado em `other/interface_chain_but_no_loop_beq_shared` | PASS |
| R6 | D-B1 via `mov` (`classify_site_at`): nenhuma transição fora das 8 linhas — consistente com "0 sites mudaram por essa via" (o ramo existe no diff; nada o contradiz nos arquivos) | PASS com ressalva de observabilidade (ver nota N1) |
| R7 | D-B2: exatamente os 7 sites previstos viraram `delegate` (0x192b278, 0x192b894, 0x194d494, 0x194dab0, 0x194e114, 0x2b38bb4, 0x3ce21c4); nenhum outro site mudou de classe por D-B2; `delegate_uncorroborated` 80 → 73 | PASS |
| R8 | D-B2 por bytes (7/7): definidor `ldr [base,#0x18]`; cargas corroborantes `#0x40`/`#0x28` 1–2 instruções após o definidor, 18–21 antes do BLR (fora da janela antiga de 14, dentro da nova de 24); base intacta entre elas | PASS |
| R9 | D-B3/D-B4: `"implementations"` 0 ocorrências em `blr_classification.jsonl` (83.719 na corrida 5; 1.160 em `interface_join_sets.jsonl`, onde pertence) | PASS |
| R10 | D-B3/D-B4: `unknown_reason` nulo em 13.423/13.423 joined e em 64.019/64.019 virtual/delegate/other; não-nulo em 6.277/6.277 do resíduo; texto obsoleto `"vtable census absent"` 0 ocorrências | PASS |
| R11 | D-B3/D-B4: causa do resíduo antigo (6.086 sites) byte-idêntica à da corrida 5; as 191 novas `no_interface_got` trazem causa nova | PASS |
| R12 | D-B5: `slow_path_helpers` em `result.json` (0x1b7ba44: 19.696; 0x1b88d1c: 1; null: 3) idêntico ao derivado do arquivo; `notes.md` diz "quase único" | PASS |
| R13 | Join corrida 6: joined 13.423 (+62), `no_interface_got` 4.390 (+191), `no_join` 1.789 (1.775 não-token + 6 tag + 8 M fora do intervalo), `joined_empty` 98; resíduo 6.277; soma 19.700 | PASS |
| R14 | Conjuntos: 1.160 (41 chaves novas, 0 removidas); implementações 51.060 (+670); todos os 1.160 conjuntos referenciados por ≥1 joined | PASS |
| R15 | Consistência join total: 13.423/13.423 joined batem com os join sets (`join_key`, `implementation_count`, nome da interface, `interface_method_count`) — **0 divergências** | PASS |
| R16 | Joined novos (62): M=0 em 13, M>0 em 49; `got_origin_kind` direct em 62/62. M dos joined: M=0 8.064, M>0 5.359, máx 70 | PASS |
| R17 | `method_index` em registrador: 5 (3 antigos + 2 novos), todos em `no_interface_got` | PASS |
| R18 | HPB 0x2058174: única chave divergente corrida 5 → 6 é `implementations` (removida); segue `no_join`/`unknown_non_token_block`, irrecuperável estaticamente | PASS |
| R19 | MD5 dos artefatos conferem com `fixup.md`: `blr_classification.jsonl` `2f3f27c3…`, `interface_join_sets.jsonl` `68afca5c…`, `result.json` `d386bdde…` | PASS |
| R20 | `by_other_kind` soma 27.578 = total `other`; `slow_path_only` 0; `method_index_discrepancy` 0; `used_skipdata` 1; `decode_failed`/`caller_range_too_large` 0; `"<Module>"` 0 em `blr_classification.jsonl` | PASS |
| R21 | Diff do gerador: D-B1 nos dois caminhos, D-B2 ancorada + janela 24 + checagem de reescrita + `find_mem_operand`, D-B3/D-B4 pós-processo, D-B5 contador — o código faz exatamente o que `fixup.md` alega; `OUT` reapontado para `fixups/INTERFACES`, originais intactos | PASS |
| R22 | Desvio +62 vs ~173: explicação sustenta-se por amostragem independente por bytes (ver seção própria) | PASS |
| R23 | Decisão `t024_common.py` NÃO portado: sólida e registrada com impacto exato (ver seção própria) | PASS — decisão julgada, não re-decidida |

## Desvio +62 vs ~173 — verificação independente

A revisão estimou ~173 joins aplicando a taxa de join observada (68,7%)
aos 253 novos sites. O medido é +62 (taxa de 24,5% nos 253). A explicação
do trabalhador — 191/253 caem em `no_interface_got` porque o valor da
interface vem de retorno de helper de runtime ou carga de campo, não de
GOT slot — **sustenta-se nos bytes**:

- Re-derivação dos 191 a partir do arquivo: kind `other` 189, `param` 2
  (exato); por detalhe: 187 com base do GOT definida por `ldr` de campo,
  2 `param`/sem definidor, 2 `ldp` de `[sp]` (restore).
- Amostra por bytes (14 sites distintos, BLR + loop confirmados em 14/14):
  em **14/14** o definidor do registrador-interface é `mov xN,x0`
  imediatamente após `bl 0x1b7b940` (13×) ou `bl 0x1b887e0` (0x192e144) —
  retorno de helper de runtime. **0 GOT perdido** (nenhum definidor `adrp`,
  nenhuma cadeia GOT no método). Incluídos os 3 amostrados pela revisão.
- O `diag_no_got_fixed.log` é internamente consistente com o arquivo:
  `mov xN,x0` de `bl` 4.063 + `ldr` de campo 316 + `mov` de campo 9 + sem
  definidor 2 = 4.390; `cmp_op0` `ldur` 4.372 + 18 = 4.390.
- Nota de leitura (não-defeito): as duas descrições do trabalhador traçam
  níveis diferentes — o `origin_kinds` ("base do GOT definida por `ldr`
  de campo") descreve a origem do **argumento do helper** (o klass passado
  ao `bl`), enquanto o diagnóstico por forma descreve o **valor da
  interface** (retorno do helper). Não há contradição; o valor que chega
  ao `cmp` do loop não é um GOT slot em nenhum dos 14 amostrados.
- Conclusão: a estimativa ~173 era uma projeção explícita, não um número
  verificado; o número verificado é +62, e nada nos 191 indica bug do
  gerador. O desvio está explicado, não é resíduo de fix-up.

## Decisão `t024_common.py` NÃO portado — julgamento

A decisão de **não portar** o fix de rótulos (par 10 = parameters, par 11
= fields) nesta etapa é **sólida e está registrada com o impacto exato**.
Verificado por re-derivação própria:

- **Fato confirmado:** `HEADER_LABELS` no módulo compartilhado tem par 9 =
  `parameters`, par 10 = `fields`, par 11 = `genericParameters`, par 12 =
  `genericParameterConstraints`; o módulo `t024_common_fixed.py` do VTABLE
  tem `HEADER_LABELS` idêntico (o fix de rótulos nunca foi portado para
  lugar nenhum).
- **Impacto zero neste filho, confirmado:** `run_onda_b_fixed.py` usa de
  `t024_common` apenas `verify_inputs`, `Elf`, `Metadata`,
  `load_method_index`, `ELF_PATH`/`META_PATH`, e só `meta.type_row`
  (tabela `types`, validada por tiling). Zero ocorrências de
  `header_pairs`/`region_bytes`/`"fields"`/`"parameters"` no gerador.
- **Risco de portar, confirmado:** renomear muda as chaves de
  `region_bytes`; o script de revisão do CLOSURES
  (`review/T024__CLOSURES__candidates/review_rederive.py`, linhas 35–36)
  afirma `region_bytes["fields"] == 120178*12` e
  `region_bytes["genericParameters"] == 87759*12` sob os rótulos atuais e
  quebraria sem atualização. Os únicos leitores de `header_pairs` por
  rótulo nos geradores da Onda A/B são `nestedTypes`, `vtableMethods`,
  `stringLiteral` e `stringLiteralData` — pares não afetados — mas a
  re-verificação de dependentes é um passo coordenado próprio.
- **Indeterminação residual, confirmada:** o par 9 tem apenas uma asserção
  de tamanho no script do CLOSURES (`region_bytes["parameters"] == 66216`,
  linha 38); tamanho não estabelece identidade — a cautela do trabalhador
  ("par 9 sem identidade mecânica confirmada; par 12 provisório") procede.
- `fixup.md` registra a decisão com impacto exato e os pré-requisitos
  (a)–(d) para portar depois. **Julgamento: decisão correta; nada a
  re-decidir aqui.** O módulo compartilhado não foi alterado (verificado:
  nenhum arquivo fora de `fixups/INTERFACES/` foi tocado por este trabalho).

## Notas (não-defeitos)

- **N1 — observabilidade do caminho `via mov`:** a alegação "0 sites
  mudaram por `classify_site_at`" é consistente com a tabela de transições
  (nenhuma transição fora das 8 linhas previstas), mas não é diretamente
  observável nos arquivos — é uma alegação sobre o caminho de código, e o
  ramo existe no diff. Não afeta o veredito.
- **N2 — `ldp_addr` guarda endereço de `ldr` nos sites D-B1:** nome de chave
  mantido por estabilidade de esquema, documentado em `fixup.md` e
  `notes.md`. Cosmetico, sem impacto nos números.
- **N3 — `method_index: null` em 2 dos 191 novos `no_interface_got`:**
  são os 2 com `method_index_param` (w21 etc.) — o M é dinâmico e o GOT
  também não resolveu; a abstenção está correta.

## Resíduos restantes (após os fix-ups)

| Resíduo | Sites | Causa |
|---|---|---|
| `no_interface_got` | 4.390 | interface vem de retorno de helper de runtime (4.063), carga de campo (316), `mov` de campo (9) ou sem definidor (2) — sem GOT slot no método; irrecuperável estaticamente |
| `no_join` — bloco não-token | 1.775 | GOT slot resolve para entrada da tabela de usos no bloco `0x42e55f8..0x42f1da0`; inclui HomePlayButton |
| `joined_empty` | 98 | interface resolvida, 0 implementadores no censo |
| `no_join` — tag inesperada | 6 | token tag 3/5/6, não `TypeInfo` |
| `no_join` — M fora do intervalo | 8 | 7× `ITransform` (M=22, 23, 44) + 1× `IEnumerator` (M=5); method_count 3 |
| **Total** | **6.277 / 19.700 (31,9%)** | causa documentada por site em `unknown_reason` |

## Adjudicação do veredito

**accept-partial.** Os cinco fix-ups foram executados e verificados
integralmente por re-derivação independente: D-B1 (moderado) e D-B2–D-B5
(menores) estão corrigidos nos arquivos aplicados, com contagens exatas,
join consistente em 13.423/13.423 linhas, HPB intacto salvo a remoção do
campo obsoleto, e o desvio +62 explicado nos bytes. O resíduo de 6.277
sites é limitação estática documentada (valor de runtime, bloco não-token,
censo vazio, tag/M inválidos), não trabalho incompleto — e nenhuma validação
em runtime existe, como o próprio `result.json` declara (`evidence:
STATIC`, `game_executed: false`). Nada do que foi entregue precisa ser
refeito; nada impede o aceite parcial. O `accept` pleno segue bloqueado
pela cobertura de 68,1% e pela ausência de validação em runtime, não por
defeito remanescente dos fix-ups.

## Artefatos da re-revisão

- `review.md` (este arquivo), `review.json`.
- Scripts próprios (não entregues como artefato do filho, mantidos em
  `/tmp` — descartáveis): `/tmp/rereview_interfaces.py` (diff e contagens),
  `/tmp/rereview_sample.py` (amostragem por bytes com capstone).

Proposta de fila **não** montada; nada tocado na fila.
