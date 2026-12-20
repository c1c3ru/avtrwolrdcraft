# Revisão independente — T024/CLOSURES/candidates (Onda B)

**Veredito adjudicado: `accept-partial`** — igual ao proposto pelo autor.
Nenhum defeito material. As observações O1–O6 abaixo são não-bloqueantes
(prosa e ressalvas); nenhum fix-up é exigido antes do merge.

## Método da revisão

Re-derivação própria, sem reutilizar os geradores do autor
(`find_fields_table`, resolvedor de usos, analisador). Usei apenas os
leitores `Elf`/`Metadata` de `t024_common.py` (Onda A, já validado) e
escrevi meu próprio parse da tabela de fields, meu próprio decode da
tabela de usos e minha própria verificação por disassembly (Capstone).
Script de evidência: `review_rederive.py` neste diretório — **36/36
checks PASS**.

- Campos: amostra de **71 tdis / 160 campos** (todos os 39 field-only +
  tdis 14, 69, 530, 4859 + 1 a cada 37), re-parseados do par 11 e com
  tipos resolvidos pelo meu próprio decoder do array runtime `types`.
- Arestas: amostra de **45 arestas novas** (tdis 14, 530, 4859 + 1 a cada
  200) — instrução real no site + carga `.got` do mesmo tdi/mdi antes
  do site na mesma função; **todas as 123 arestas BL** verificadas
  (98 `bl` + 25 `b` tail-call, todas para o vaddr do método alimentado).
- Contagens refeitas por soma independente dos `.jsonl`.
- Header: somas de `field_count`/`parameter_count`, tamanhos de região e
  bytes altos de token amostrados nos pares 10 e 11.

## Checks

| # | Check | Resultado |
|---|-------|-----------|
| C1 | Censo recontado: 1.147 linhas; ordem e tdi idênticos ao censo | PASS |
| C2 | `real_closure`: 1.100 true / 39 unknown / 8 false | PASS |
| C3 | 39 unknown == exatamente os 39 com `methods == []` (fix-up D1 da Onda A aplicado) | PASS |
| C4 | 8 false == os mesmos 8 da Onda A (tdis 1258, 1386, 3871, 3886, 3887, 5011, 5015, 5060) | PASS |
| C5 | `callback_fed` estruturado (D2): 1.100 `known_static_feeders` / 47 `unknown` | PASS |
| C6 | Captures: 2.755 campos, tipo resolvido 2.755/2.755 (0 com `?`); 1.147 com ≥1 campo | PASS |
| C7 | Amostra fields (71 tdis / 160 campos): nomes, tokens e tipos conferem com o par 11 | PASS |
| C8 | Feeders: BL 123 + novas 6.906 = 7.029; por kind 1.098 allocation / 2.250 instance_use / 1.937 static_klass_reference / 1.621 method_reference | PASS |
| C9 | Com feeder 1.100; sem feeder 47 = 39 + 8 | PASS |
| C10 | `.got`: 6.427 cargas (2.975 tipo + 3.452 método) em 1.478 funções; tdis referenciados == exatamente os 1.100 reais | PASS |
| C11 | Tabela de usos re-decodificada: 66.841 entradas; tags exatas (1: 6.946, 3: 14.344, 4: 646, 5: 22.094, 6: 16.417, 7: 4, ponteiro resolvido: 1, não-token: 6.389) | PASS |
| C12 | `interesting_usage`/`interesting_slots`: 2.802, idênticos ao meu re-decode; 0 closure_field / 0 closure_method_spec | PASS |
| C13 | Amostra de 45 arestas novas verificada por disassembly | PASS |
| C14 | 123 arestas BL: site é `bl`/`b` para o vaddr do método alimentado | PASS |
| C15 | Header: par 10 = parameters (120.178×12 B, tokens 0x08 em +4); par 11 = fields (87.759×12 B, tokens 0x04 em +8, offset 11.131.224) | PASS |
| C16 | Par 9 = 66.216 B, não identificado — declarado honestamente como tal | PASS |
| C17 | Tabelas da Onda A não afetadas (vtableMethods soma 221.020; methods/types/images em posições fixas) | PASS |
| C18 | Sites citados: allocation tdi 14 (`ldr x0,[x22]` + `bl 0x1b88970`); delegate (`x2` = mdi 46 via slot 0x41acd00, `bl 0x34d8bd8` = `TrackEntryDelegate..ctor`, spine-csharp.dll) | PASS |
| C19 | Slots citados: 0x41acd00 → uso 0x43379f0 tag 3 mdi 46; 0x41accf8 → tag 1 idx 34973 → TrackEntryDelegate (tdi 13885); 0x41accf0 → idx 37728 → tdi 14 | PASS |
| C20 | `file_offset` re-derivado: delta 0x4000 (mdi 45 `.ctor` 0x1c55714 → 0x1c51714; mdi 46 = 0x1c55724) | PASS |
| C21 | Metadados verbatim do censo + `metadata_methods.jsonl` (nome, owner, token, métodos e vaddrs) | PASS |
| C22 | Crosscheck REFLECTION: 12/12 handles `GetTypeFromHandle` amostrados dentro do bloco não-token | PASS |
| C23 | tdi 530: 6 cargas `.got` na função 0x1ca4c20, 2 feeders `instance_use` — conforme notes.md | PASS |
| C24 | tdi 4859 (trampolim): 4 feeders; função 0x21d0fe0 tem `b #0x3f93338` para fora da função no bloco de entrada — conforme a descrição da correção | PASS |
| C25 | Hex da prosa com fonte mecânica (ver § Gates mecânicos) | PASS |
| C26 | `evidence: STATIC`, `game_executed: false`; SHAs dos insumos conferem (`libil2cpp.so` b63661fa…, `global-metadata.dat` 1ea14cf5…) | PASS |

## Achado transversal (header) — confirmado, com uma ressalva

- **Par 10 = parameters, par 11 = fields: PROVADO.** Soma dos
  `parameter_count` = 120.178 e região do par 10 = 120.178×12 B, com
  tokens amostrados de byte alto 0x08 (ParamDef, token em +4, layout
  `ParameterDefinition`). Soma dos `field_count` = 87.759 e região do
  par 11 = 87.759×12 B, tokens 0x04 (FieldDef, token em +8). Offset do
  par 11 = 11.131.224, como citado.
- **Par 12 = genericParameters: SUSTENTADO EM TAMANHO, não confirmado em
  nível de entrada** (ver O4). **Par 13 = constraints: SUSTENTADO**
  (2.623×4 B, todos os `typeIndex` amostrados < 46.980).
- As tabelas usadas na Onda A não dependem dos rótulos dos pares e
  seguem validadas por tiling (C17).

## Gates mecânicos

- Todos os 14 hexadecimais de `notes.md` têm fonte mecânica. 13 estão
  nos `.jsonl`/scripts; `0x41accf8` não está nos `.jsonl` (TrackEntryDelegate
  não é closure, logo fora do conjunto interessante) mas está no binário:
  verificado pelo meu disassembly (`ldr x0,[x0,#0xcf8]` em 0x1c55620 e
  `ldr x20,[x20,#0xcf8]` em 0x1c556b8) e pelo meu decode do slot
  (→ uso 0x42f94a8, tag 1, idx 34973).
- `0x1b88970` é uma cadeia de thunks (`b 0x1bd86d0` → `b 0x1bd89e8`) para
  uma rotina de alocação (cheque de flag de inicialização do klass +
  alocação); o nome `il2cpp_codegen_object_new` vem das constantes
  documentadas de `t024b_common.py`, não de um símbolo (binário sem
  símbolos para esse endereço; só `il2cpp_object_new` é exportado, em
  0x1b932d8) — ver O3.

## Defeitos

Nenhum defeito material. Nada a corrigir antes do merge.

## Observações (não-defeitos)

### O1 — MENOR (prosa): site da allocation citado como o par ldr+bl

- `notes.md` descreve a allocation do tdi 14 como "`ldr x0, [x22];
  bl 0x1b88970`" com site `0x1c55658`. O `ldr` está em **0x1c55654** e o
  `bl` em **0x1c55658**. A convenção de `site` = call site está correta
  nos dados (a aresta aponta o `bl`); só a prosa comprime o par numa
  única linha. Sugestão: "ldr em 0x1c55654; bl em 0x1c55658". Não afeta
  nenhuma contagem.

### O2 — MENOR (prosa): "O tipo vem do slot 0x41accf8" é ambíguo

- Na verificação do `method_reference`, "O tipo" refere-se ao **tipo do
  delegate** (`TrackEntryDelegate`, tdi 13885, via idx 34973) — correto
  e verificado — e não ao tipo do closure, que vem do slot **0x41accf0**
  (idx 37728 → tdi 14, cargas em 0x1c5560c e 0x1c55638). Quem ler "o
  tipo" como o tipo do closure conclui errado. Sugestão: "O tipo do
  delegate vem do slot 0x41accf8…; o tipo do closure vem do slot
  0x41accf0 (idx 37728)". Fato correto sob a leitura certa; dado intacto.

### O3 — MENOR (ressalva): nome de 0x1b88970 sem prova por símbolo

- Ver § Gates mecânicos. A identificação como
  `il2cpp_codegen_object_new` é atribuída a partir das constantes
  documentadas e do comportamento observado (thunk → rotina de alocação
  com cheque de init do klass), não de um símbolo. A substância das
  1.098 arestas `allocation` (klass chega a essa rotina) está verificada
  por disassembly; só o nome carrega a ressalva.

### O4 — MENOR (ressalva): generalização "rótulos 9–12 deslocados de um"

- Par 12: tamanho exato de 4000 entradas × 16 B; soma dos `type_argc`
  dos 2.663 generic containers = 4000; `genericParameterStart` cobre
  0..3999; nomes `T1`/`T2`/`T3` legíveis nas primeiras entradas. Isso
  sustenta par 12 = genericParameters em tamanho e conteúdo parcial,
  mas meu parse do layout de 16 bytes não confirmou todas as entradas
  amostradas sob o layout óbvio (`owner, name, type, extra` — 65/109
  válidas; alguns `nameIndex` fora da tabela de strings). Pode ser outro
  desdobramento de campos ou uma segunda sub-tabela. A generalização
  fica como **provisória para o par 12**; não afeta este filho, que só
  depende do par 11 (provado).

### O5 — MENOR (convenção): tipos primitivos renderizados como rótulos IL2CPP

- Campos de tipo primitivo aparecem como `STRING`, `BOOLEAN`, `I4`,
  `R4` (193× `STRING`, 155× `BOOLEAN`, 118× `I4`) em vez de
  `System.String`, `System.Boolean`, `System.Int32`. Convenção
  consistente do resolvedor do autor; todos os 2.755 tipos estão
  resolvidos (0 com `?`). Não é defeito.

### O6 — Resíduos declarados (não re-derivados, direção conservadora)

- **47 sem feeder** (39 field-only `unknown` + 8 `false`): a ausência de
  referência estática decodificável está provada pelo re-decode completo
  da tabela de usos (0 entradas tag 1/2/3/4/6 para esses tdis) — mas, como
  o próprio autor registra, isso não prova ausência de instanciação em
  runtime (bloco não-token, RGCTX, reflexão). O veredito `unknown` (não
  `false`) é a conclusão correta.
- **Offsets de campo: pending** nos 1.147 — declarado; não bloqueia o
  `accept-partial`, mas fica como resíduo quantificado.
- **199/1.478 funções com blocos inalcançáveis; LSDA e chamadas
  não-retornantes não modeladas; `path_ok` (ex. tdi 530)** — detalhes
  internos do analisador, não re-derivados por mim (exigiriam re-executar
  o analisador); a direção é conservadora (usos não reivindicados), logo
  não infla o resultado. O resultado verificável — 2 feeders
  `instance_use` no tdi 530 — confere.

## Conclusão

Captures resolvidos nos 1.147 (2.755/2.755 tipos resolvidos, amostra de
160 campos re-derivada sem divergência); feeders estendidos de 79 para
1.100 por referência estática, com 6.906 arestas novas cuja amostra
verifica; os 39 field-only permanecem `unknown` com o motivo exato e os
8 não-reais permanecem `false`; o achado do header (par 10 = parameters,
par 11 = fields) está provado e as tabelas da Onda A não são afetadas.
**Veredito adjudicado: `accept-partial`.** Merge pode prosseguir com as
observações O1–O2 como ajustes opcionais de prosa.
