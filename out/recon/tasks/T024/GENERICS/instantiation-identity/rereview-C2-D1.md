# Re-revisão independente — fix-up C2-D1 (T024/GENERICS/instantiation-identity)

**Veredito final adjudicado: accept.**
Re-revisor independente (não é o autor do fix-up nem da tentativa original).
Julgado pelos arquivos em disco, não pelo relatório do trabalhador.
Nada escrito no GitHub; nada fora destes dois arquivos foi alterado.

## Método da re-revisão

Script próprio (`/tmp/rereview_c2d1.py`, stdlib, sem importar código do
trabalhador nem do repo): insumos re-verificados por SHA; tabela
`genericMethodPointers` re-derivada do `.so` com leitor ELF próprio
(PT_LOAD + RELA `R_AARCH64_RELATIVE`); `generic_method_functions.jsonl`
conferido linha a linha contra a tabela bruta do `.so`; varredura completa
de `method_specs_identity.jsonl` (97.827 linhas) sob a regra nova;
contagens de `result.json` recontadas dos artefatos; nomes de método e
argumentos de instância conferidos contra `metadata_methods.jsonl` e
`generic_insts.jsonl`. A canonização em si não foi recomputada: o caminho
de código da canonização não mudou entre v1.0 e v1.1 (só a 2ª passada de
classificação e as estatísticas), e o grupo A já a havia recomputado em
v1.0 (0 conflitos); o que foi verificado aqui são as consequências
visíveis nos artefatos (alvos canônicos, `methodDef`, conflitos).

## Checks

| Check | Resultado |
|---|---|
| Insumos por SHA: `libil2cpp.so` b63661fa…, `global-metadata.dat` 1ea14cf5…, `metadata_methods.jsonl` 7d6a73ce… (120.743 linhas) | PASS |
| `genericMethodPointers[0] == 0x0`, única entrada nula da tabela de 75.683 | PASS |
| `generic_method_functions.jsonl` == tabela bruta do `.so` (75.923/75.923) | PASS |
| `method_pointer` da gmf == `genericMethodPointers[method_index]` (75.923/75.923) | PASS |
| gmf: 241 `method_pointer` null, todos com `method_index 0` e `invoker_index 0` | PASS |
| Distribuição `pointer_source`: direct 75.682, shared 13.691, null 243, uncanonizable 7.021, no-reg 1.190 (soma 97.827) | PASS |
| Varredura de classificação sob a regra nova: 0 inconsistências em 97.827 linhas | PASS |
| `unknown_null_pointer`: 241 direct + 2 shared, exatamente os specs 96781/96782 → canônicos 81057/81058, eles próprios direct null | PASS |
| Alvos canônicos conferem: ponteiro e `methodDefinition_index` do canônico (13.691 + 2) | PASS |
| Identity `direct_method_pointer` == gmf (75.923/75.923); `has_direct_row` 75.923/21.904 | PASS |
| Resolvidos 89.373; sem ponteiro 8.454 | PASS |
| `generic_insts`: argc 5.834/3.033/262/365; sharing 4.477 ref / 6.694 valor / 3.693 unknown | PASS |
| `generic_classes`: 13.115; 0 `cached_class` não-nulo; 0 sem `class_inst` | PASS |
| `result.json`: todos os counts conferem com os arquivos; `canonicalization_conflicts` []; versão `generics-identity-1.1` | PASS |
| 5 method joins do t025 re-verificados dos arquivos (HashSet 3 + Dictionary.Clear 2) | PASS |
| Nomes/imagens de método (97.827/97.827 vs `metadata_methods.jsonl`) e args de instância vs `generic_insts.jsonl` | PASS |
| SHAs atuais dos 7 arquivos == SHAs do relatório do fix-up | PASS |

## Defeito D1 — resolvido e verificado a partir dos bytes

- As 241 linhas `direct_row` com ponteiro null correspondem às 241
  entradas da gmf com `method_index 0, invoker_index 0`; o ponteiro lido
  do binário é `genericMethodPointers[0] == 0x0`, e a varredura completa
  da tabela (75.683 entradas, com RELA aplicado) confirma que é a única
  entrada nula. Amostra nominal confere com a revisão original
  (`System.Buffers.ArrayPool`1.Rent`, `IJwtDecoder.Decode` entre os 241).
  O null é fiel ao binário, não erro de leitura.
- As 2 linhas `shared_canonical` (specs 96781, 96782) apontam para os
  canônicos 81057/81058, eles próprios `direct_row` de ponteiro null —
  reclassificação correta sob a regra nova.
- Contagens certas: direto não-nulo **75.682**, compartilhado não-nulo
  **13.691**, com ponteiro **89.373 (91,35%)**, sem ponteiro **8.454
  (8,64%)**. Percentuais exatos re-derivados: 91,3582% e 8,6418%
  (ver O1: o relatório do fix-up traz 91,3558%/8,6442%, errados na 4ª
  casa decimal; os valores a 2 casas usados nos artefatos estão certos).
- A causa raiz apontada (v1.0 fazia
  `stats["method_specs_pointer_direct"] = stats["method_specs_with_direct_row"]`)
  confere com o código lido; a v1.1 conta "resolvido" só com ponteiro
  não-nulo e introduz `method_specs_pointer_unknown_null_pointer` = 243.

## Escopo do fix-up — respeitado

Mudaram apenas `child2_generics_identity.py`, `method_specs_identity.jsonl`,
`result.json` e `notes.md` (esperado). Os SHAs atuais de
`generic_classes.jsonl`, `generic_insts.jsonl` e
`generic_method_functions.jsonl` são os mesmos que o relatório do fix-up
declara como pré-fix-up, e o conteúdo dos três foi re-derivado dos
insumos em full (gmf 75.923/75.923 contra a tabela bruta do `.so`;
contagens de insts/classes). Limite: não há snapshot pré-fix-up guardado
em `fixups/C2-D1/` (só o relatório), então a byte-identidade não pôde ser
re-verificada por diff direto — mas qualquer alteração de conteúdo teria
sido apanhada pela re-derivação. O mesmo vale para
`method_specs_identity.jsonl`: a alegação "só o `pointer_source` mudou"
é sustentada pelos cross-checks de conteúdo (ponteiros, canônicos,
nomes, args), não por diff contra a v1.0.
`notes.md` e `result.json` trazem os números corrigidos em todos os
trechos verificados (cabeçalho, Resultados, Unknowns).

## Adjudicação: accept (não accept-partial)

O fix-up resolveu D1, o único defeito. Resta decidir se a razão original
do accept-partial — "a correção do compartilhamento em runtime segue
desconhecida" — sustenta manter accept-partial. **Não sustenta**, pelas
seguintes razões:

1. Não é um defeito no trabalho: nenhum erro, contagem ou classificação
   errada resta; é uma limitação declarada da classe de evidência
   (STATIC), inerente ao método deste filho.
2. Não é corrigível dentro deste filho: observação em runtime exige
   executar o jogo / instrumentação dinâmica — outro workstream, não um
   fix-up deste inventário estático. Um veredito que mantivesse o filho
   pendente sem nenhum passo acionável dentro dele não é uma adjudicação
   útil.
3. Precedente na mesma onda: os dois filhos `accept` da Onda A
   (`GENERICS/invokers-rgctx`, `DELEGATES/indirect-call-census`) são
   estáticos e foram aceitos sem validação em runtime. O padrão de
   `accept` do projeto tolera evidência só-estática quando o trabalho
   está correto e os limites estão declarados.
4. A hipótese está corroborada, não apenas afirmada: 0 conflitos de
   canonização em 75.923 linhas, 7/7 joins provados do t025
   re-verificados, e os 243 casos de ponteiro null agora classificados
   como unknown em vez de resolvidos. O artefato é honesto sobre
   exatamente quais specs estão resolvidos e quais não estão.
5. O unknown está registrado explicitamente (`result.json` → `unknowns`,
   `notes.md` → "Unknowns restantes", e por spec nas classes
   `unknown_*`) — nenhum consumidor a jusante é induzido em erro.

Contra-argumento considerado: a identidade canônica é o cerne do
entregável e repousa numa hipótese não provada em runtime; métodos que
usam o tipo exato (`typeof(T)`, casts) poderiam não compartilhar. Pesa
contra ele que, no IL2CPP, o compartilhamento de instanciações por
referência é o comportamento por desenho (o dado de tipo exato chega
via RGCTX; o ponteiro de código compartilhado continua sendo a
implementação) — o risco recai sobre os dados de tipo, não sobre os
ponteiros entregues — e que nenhum contra-exemplo foi encontrado em
75.923 linhas. O resíduo é, portanto, incerteza documentada, não
defeito material.

Divergência registrada: o trabalhador propôs `accept-partial` (antes e
depois do fix-up) e a revisão do grupo A listou o sharing em runtime
como pendente para `accept`. Esta re-revisão discorda nesse ponto
específico, com a fundamentação acima. Se o coordenador preferir manter
`accept-partial` por esse motivo, o resíduo a carregar é exatamente a
frase "correção do sharing em runtime desconhecida", sem fix-up
prescritível dentro deste filho.

## Observações

- **O1 (trivial, não é defeito):** o relatório do fix-up traz os
  percentuais "exatos" 91,3558% e 8,6442%; os valores corretos são
  91,3582% e 8,6418%. Os valores a 2 casas decimais usados nos
  artefatos do filho (91,35% / 8,64%, truncados) estão certos, e
  `result.json`/`notes.md` não carregam as casas erradas — nenhuma
  correção nos artefatos é necessária.
- **O2 (limite de verificação):** sem snapshot pré-fix-up, a
  byte-identidade dos 3 `.jsonl` não afetados e a alegação "só o
  `pointer_source` mudou" foram verificadas por re-derivação de
  conteúdo, não por diff direto (ver "Escopo do fix-up").
- **O3 (resíduo carregado, não bloqueante):** `T024/generic_sharing_correctness_unknown`
  permanece como unknown documentado; validação em runtime, se um dia
  for feita, pertence a outro trabalho, não a este filho.

## Resíduos

Nenhum resíduo material. D1 corrigido e verificado nos arquivos
aplicados. Pendente para `accept`: nada.
