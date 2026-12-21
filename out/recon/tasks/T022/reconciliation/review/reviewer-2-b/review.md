# Revisão independente 2 — Trabalhador B (metadata-intervals, R3/R4)

**Revisor:** Revisor Independente 2 · **Data:** 2026-12-20/21 · **Repo:** `c1c3ru/avtrwolrdcraft` (não tocado; sem clone, sem GitHub)
**Material revisado:** `~/workspace/avtrwolrdcraft-t026/t022-reconciliation/work/worker-b-metadata-intervals/`
**Nada escrito no GitHub.**

## Resumo do julgamento

| Proposto | Adjudicado | Itens |
|---|---|---|
| accept (10) | accept confirmado | R3.1–R3.6, R4.a, R4.b, R4.c3, R4.c4 |
| accept-partial (2) | accept-partial confirmado | R3.7, R3.8 (R3.8 com correção da claim) |
| pending (3) | **pending (1)** | R4.d |
| pending (3) | **accept (2) — elevados** | **R4.c1, R4.c2** |

As duas não-reproduções **não se sustentam**:

- **R4.c1 (bloco 6.389/6.390):** o bloco **existe** e foi reproduzido exatamente — no universo correto, a tabela de usos de metadata (`.got` → `.data`), não a tabela de métodos nem o `.dynsym`, onde o trabalhador procurou. A discrepância 6389/6390 é um off-by-one do próprio documento-fonte (o intervalo escrito termina um slot antes do bloco real).
- **R4.c2 (2.404 do T024):** o número **está explicado** — é um corte escopado (funções `.eh_frame` sem metadata que contêm call sites de reflexão), re-derivado exatamente do `reflection_call_sites.jsonl` do filho T024/REFLECTION. O censo global do trabalhador precisa de uma correção de −1 (contou registros, não starts distintos).

## 1. Método

Scripts próprios, stdlib apenas, sem reutilizar o `census.py` do trabalhador:

| Script | O quê | Checks |
|---|---|---|
| `review_census.py` | JSONL (120.743 linhas) + parser próprio do `global-metadata.dat` v31 (header, imagens, tipos, tabela bruta de métodos) + cross-check Assembly-CSharp + `per_image.csv` + re-derivação do 2.404 | 59, 0 FAIL |
| `review_elf.py` | Parser ELF próprio + parser `.eh_frame` próprio (validado contra `readelf`) + `.eh_frame_hdr` + `.dynsym` + `.rela.dyn` aplicado à `.got` + tabela de usos | 73, 0 FAIL |
| `review_runscan.py` | Run scan em ordem de mdi (nulo, slot, bits de flags, `d__`, `<`) | 22, 0 FAIL |
| `review_rela_attr.py` | `.rela.dyn` (R3.5) + `attributeTypes` 18.479 + coluna [3] por imagem | 18, 0 FAIL |

**Total: 172 checks independentes, 0 FAIL.** Insumos conferidos por SHA (todos batem com os declarados): `libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`, `metadata_methods.jsonl` `7d6a73ce…`, `assembly_csharp_methods.jsonl` `30dbb43d…`, `result.json` `3e29cc97…`.

## 2. Re-derivações (números-chave confirmados)

- **Universo:** 120.743 linhas; mdi contíguo 0..120742; ordem do arquivo ≠ ordem de mdi (primeiro desencontro no índice 23); soma `parameter_count` 120.178 (= par 10 do header); 92 imagens; 36.421 tokens distintos; 0 pares (imagem, token) duplicados; regra rid 0 mismatches.
- **Imagens/tipos (parser próprio do `.dat`):** 96 imagens, soma `type_count` 16.859; registros de tipo 88 B (counts empacotados em byte 64 — determinado empiricamente: só o base 64 reproduz as 8 somas conhecidas); intervalos de métodos dos tipos particionam `[0, 120743)` — 14.208 intervalos, 0 gaps, 0 overlaps; contagens por imagem 0 mismatches vs JSONL; 4 imagens com tipos mas zero métodos (UnityEngine, Tilemap, Grid, SpriteShape).
- **Ponteiros:** 10.336 nulos (todos com `file_offset` nulo), 110.407 distintos não-nulos, 0 duplicados.
- **Assembly-CSharp:** conjunto mdi idêntico; 0 mismatches nos 8 campos compartilhados; `first_16_bytes` confere 35.831/35.831 (lido do `.so`); `.rela.dyn`: 477.256 RELATIVE no total, 35.831 slots resolvidos com `addend == vaddr` em 35.831/35.831; 590 nulos sem reloc; bytes do slot são 0 no arquivo; tabela de ponteiros contígua de 36.421 slots a partir de `0x4280260`.
- **Tabela bruta (36 B):** token 0 mismatches; tiling de `parameterStart` bad=0 (endpoint 120.178, neg1 53.137); slot 0; paramCount 0; genericContainer 0; coluna [3]: 120.450 × `0x08000000`, 293 variantes, 292 valores distintos, delta 3..18.250 (Newtonsoft.Json 251).
- **ELF/cobertura:** 14 phdrs, 8 LOADs, 2 exec (idx2 `0x1914d6c..0x3f95d80`, idx6 `0x4730000..0x4731000`); `e_entry` `0x1914d6c`; DT_INIT `0x4730000` (confirmado por `readelf -d`), INIT_ARRAY `0x41ac858`, INIT_ARRAYSZ 192. Cobertura: 110.407/110.407 dentro de exec LOAD, todos em il2cpp; `file_offset` re-derivado 110.407/110.407. Stub DT_INIT conferido por amostragem: último byte não-zero `0x4f`, 70 bytes não-zero, ASCII `K0G0ApLw1HSyDnx6` em `0x40..0x4f`, palavra LDR `0xf8666a11` presente.
- **`.eh_frame` (parser próprio):** 242.878 registros, 242.877 starts distintos — confere exatamente com `readelf --debug-dump=frames-interp` (242.878). FDE duplicada `0x1b55b34` (range 0 em offset `0x64d490` + range 248 em `0x64d4a8`), confirmada pelo readelf. `.eh_frame_hdr`: 242.877 entradas, ascendente, conjunto == starts distintos, 8 bytes de folga na seção (1.943.036 B, lido do section header). Cobertura FDE 40.362.912/40.378.388 (99,9617%); não cobertos 15.476 B = `.plt` 9.184 + stub DT_INIT 4.096 + gaps 308 + 1.888; 2 intervalos fundidos. `fde_starts_mine.txt` == meu parser (multiset, ordenado, primeiro `0x1914d6c`, último `0x3f9323c`).
- **`.dynsym`:** 2.465 entradas (NOTYPE 4, OBJECT 635, FUNC 1.826); STT_FUNC não-zero 1.734, distintos 1.568, duplicados 166; todos os 1.568 têm start de FDE; nenhum vaddr de metadata tem símbolo `.dynsym`; nenhuma contagem é 6.389/6.390.
- **Run scan:** runs mais longos confirmados (nulo 410 em 93210..93619; slot 2.953 em 96042..98994; flag `0x1000000` 706 em 69055..69760; `d__` 210 em 28535..28744); nenhum run em [6000, 7000] em nenhum dos flags verificáveis.
- **`attributeTypes`:** 43.443 entradas de 8 B, partição por imagem soma 43.442 + sentinela 43442 (token `0x20000000`); 18.479 métodos com entrada, re-derivado por casamento **por imagem** (o casamento global ingênuo por token dá 78.620 — confirma o alerta do trabalhador de que ele confunde imagens).

## 3. Investigação 1 — o bloco de 6.389/6.390 ("não-token")

**Veredito: o bloco existe; a não-reprodução está refutada.**

### Onde o trabalhador procurou (e por que não achou)

O trabalhador testou flags na tabela de métodos (120.743 linhas, ordem de arquivo e de mdi) e contagens do `.dynsym`. Nenhum desses universos contém o bloco — e nem deveria: o bloco não é uma propriedade da tabela de métodos. Ele é uma propriedade da **tabela de usos de metadata**: os alvos da `.got` na `.data`, documentados em `t024-reconciliation/docs-review/RECON_IL2CPP_USAGE_TABLE_2026-11-24.md`.

### O que o bloco é (re-derivado independentemente)

Resolvi os slots da `.got` aplicando `.rela.dyn` (RELATIVE → addend; GLOB_DAT → símbolo + addend — os valores brutos no arquivo são 0) e li os valores de 8 bytes nos alvos em `.data`. Com a regra do documento-fonte (token IL2CPP 2022.3: valor de 32 bits, `high32 == 0`, `bit0 == 1`, `tag = (low >> 29) & 7`):

- **6.390 entradas não-token consecutivas** em `0x42e55f8..0x42f1da8` (fim exclusivo), primeiro grupo da região contígua `[0x42e55f8, 0x4367ec0)` — 66.841 alvos, todos presentes.
- **Histograma reproduzido exatamente:** tag 1: 6.946; tag 3: 14.344; tag 4: 646; tag 5: 22.095; tag 6: 16.417; tag 7: 4; não-token: 6.390 (zero: 4 medidos vs 2 no doc — ver D5).
- **Assinatura do bloco confirmada:** 6.389/6.390 metades baixas distintas, **1.407 metades altas distintas**, bit0=1 em ~48%.
- **Seguido de 6.946 entradas tag 1**, exatamente como o doc descreve.
- **A discrepância 6389/6390 é off-by-one do próprio doc:** o intervalo escrito no doc (`0x42e55f8..0x42f1da0`) contém **6.389** slots; o bloco real vai até `0x42f1da8`. O trabalhador mediu 6.389 alvos dentro do intervalo escrito — e concluiu (errado) que o bloco não se reproduz, sem testar o slot seguinte.

### O que continua unknown (de verdade)

A **natureza** do bloco (cifrado/ofuscado por proteção do app, ou outra estrutura) e o **decodificador** — que já eram unknown no documento original de 2026-11-24, e continuam. Os resultados negativos do trabalhador (nenhum flag na tabela de métodos; nenhum count `.dynsym`) estão confirmados como negativos, mas são irrelevantes para a existência do bloco.

**Não re-verificado:** a cifra de impacto 26,1% (9.364/35.831 métodos de Assembly-CSharp usando o bloco). O próprio doc diz que o script corrigido nunca foi re-executado por inteiro (só `--limit 300`); a varredura completa levaria ~25 min de desassembly. Continua aberta.

## 4. Investigação 2 — o "2.404" do T024

**Veredito: explicado; é um corte escopado, não um censo global.**

Origem encontrada em `t024-onda-a/work/T024__REFLECTION__call-sites/result.json` (e `notes.md`): no filho T024/REFLECTION/call-sites, os call sites cujo chamador não é um método de metadata são atribuídos a uma função `.eh_frame` (via `shared/eh_frame_ranges.jsonl`). Re-derivado diretamente de `reflection_call_sites.jsonl` (11.078 linhas):

- 7.503 call sites em funções `.eh_frame` sem método de metadata;
- **2.404 starts distintos** dessas funções;
- **nenhum dos 2.404 está em metadata.**

Ou seja: 2.404 = funções `.eh_frame` sem entrada de metadata **que contêm pelo menos um call site direto (BL) a uma das 91 APIs de reflexão**. É por isso que nenhum corte global (132.471 / 76.165 / 56.306 / 0) o reproduz — o corte é escopado ao universo dos call sites de reflexão. O trabalhador estava certo sobre os cortes globais e errado ao concluir que o número não se reproduz: ele não procurou o filho que o produziu.

**Correção do censo global (D2):** em starts **distintos**, o total sem metadata é **132.470** (76.165 em il2cpp + **56.305** em `.text`), não 132.471/56.306. O trabalhador contou **registros** (242.878) e a FDE duplicada de range 0 em `0x1b55b34` (`.text`, fora de metadata — verificado) foi contada duas vezes. Aritmética: 242.877 starts distintos − 110.407 metadata = 132.470. A população 76.165 continua sendo onde vivem instanciações genéricas / wrappers / thunks, sem identificação individual (precisa Cpp2IL/`.symtab`, ausentes).

## 5. Divergências (todas registradas, por menores que sejam)

- **D1 — material (R4.c1):** bloco existe; não-reprodução refutada. Detalhes na §3. Total do doc-fonte 66.844 vs 66.846 medido (o doc incluiu o token5 em `0x4367ec0` e 2 dos 4 zeros fora da região).
- **D2 — menor, off-by-one (R4.c2):** 132.470 / 56.305 em starts distintos, não 132.471 / 56.306 (registros). Ver §4.
- **D3 — menor, enquadramento (R3.8):** os "137 mismatches de flags" são artefato de largura — flags u16 (largura do JSONL) vs raw u32 dão **0** mismatches. Os bits altos são reais (136 × xor `0x30000` delegate-pattern + 1 × xor `0x1000000`, mdi 1989) e foram re-derivados, mas não são divergências entre fontes independentes. O teste B5 (delegate-pattern) foi construído sobre esse artefato; a observação dos bits é válida. O veredito accept-partial se mantém pela coluna [3].
- **D4 — cosmética (R3.7):** `census_r3.json` `name_is_accessor_add_remove` = 24.288 conta na verdade `get_`/`set_`/`add_`/`remove_` (4 prefixos). Número certo, rótulo errado.
- **D5 — menor (R4.c1, origem):** o doc-fonte totaliza 66.844 entradas, mas a região tem 66.841 alvos e o total medido é 66.846 (4 zeros, não 2). Ruído de 2–3 entradas; a substância é exata.
- **D6 — menor, consistência interna (R4.c2/R4.c3):** `census_r4.json:eh_frame` conta **registros** (`fde_starts_all_by_section` soma 242.878; without_metadata 132.471), enquanto o cross-check `.eh_frame_hdr` é em starts **distintos** (242.877). Internamente consistente como registros, mas a distinção não é sinalizada nas notes §4.7 — é a origem de D2.
- **D7 — confirmação (R3.7):** `attributeTypes` 18.479 re-derivado por casamento por imagem; o casamento global ingênuo dá 78.620, confirmando o alerta do trabalhador.

## 6. Verificação dos 5 bugs (§3 das notes do trabalhador)

Todos confirmados como **aplicados** no `census.py` final (leitura do código):

- **B1:** `rows_by_mdi` usado nas comparações (linha 567+); a ordem do arquivo ≠ ordem de mdi é tratada.
- **B2:** dado de augmentation `z` lido para todas as versões, com comentário explícito de que CIEs v1 o carregam.
- **B3:** iteração sobre as **letras da string** de augmentation, consumindo valores do dado em ordem.
- **B4:** `datarel` suportado em `read_encoded` (ramo `0x30`) e `.eh_frame_hdr` com `datarel_base = sh_addr(.eh_frame_hdr)`; nenhum literal de tamanho fixo no código — o tamanho da seção vem do section header (correção estrutural).
- **B5:** teste delegate pelo padrão de método + xor `0x30000`, não pelo sufixo `Delegate`.

## 7. Integridade dos artefatos finais

- SHAs de `census.py`, `census_r3.json`, `census_r4.json`, `fde_starts_mine.txt`, `per_image.csv` conferem com `result.json`; SHA de `result.json` (`3e29cc97…`) confere com o declarado na tarefa.
- `fde_starts_mine.txt` == meu parser (multiset, ordenado); `per_image.csv` == meu censo do JSONL; `census_r3.json`/`census_r4.json` consistentes com minhas re-derivações (exceto a distinção registros-vs-distintos, D2/D6).
- O histórico de exec com exit 1 e SIGTERM do trabalhador **não deixou rastro detectável** nos artefatos finais: todos os JSONs parseiam e todas as contagens cruzadas batem.
- `methods.jsonl` **ausente** neste workspace (busca em `t022-reconciliation`: nenhum). O 404 no repo é verificação do coordenador, não re-checada aqui (sem acesso ao GitHub, conforme a tarefa).

## 8. O que eu NÃO consegui verificar

- 9.364/35.831 (26,1%) métodos usando o bloco não-token (ver §3).
- Identificação individual de wrappers/invokers/thunks/instâncias genéricas entre os 76.165 FDEs de il2cpp sem metadata (Cpp2IL/`.symtab` ausentes).
- Os tipos das 4 imagens com zero métodos além da presença na tabela de header (`typeCount > 0` verificado; conteúdo/nomes não checados).
- Decode completo das instruções do stub DT_INIT (palavras raw + ASCII verificados; sem desassemblador AArch64 na VM; o trabalhador também deixou a palavra LDR `0xf8666a11` sem decodificar).
- 404 de `methods.jsonl` no repo (coordenador, não re-checado).
- `metadata_vaddr_inside_fde_range_not_at_start` = 110.406 (artefato de fusão, não re-derivado; consistente com os 2 intervalos fundidos).
- Alternativa de 12 B para entradas `attributeTypes` (a verificação assumiu 8 B com token primeiro; o match 18.479 + a sentinela a confirmam, mas a alternativa não foi testada).

## 9. Arquivos desta revisão

`~/workspace/avtrwolrdcraft-t026/t022-reconciliation/review/reviewer-2-b/`:

| Arquivo | Conteúdo |
|---|---|
| `review.json` | Vereditos adjudicados (15), checks, divergências, não-verificados |
| `review.md` | Este relatório |
| `review_census.py` + `census_checks.json` | Re-derivação R3 + 2.404 (59 checks) |
| `review_elf.py` + `elf_checks.json` | Re-derivação R4 + bloco de uso (73 checks) |
| `review_runscan.py` + `runscan_checks.json` | Run scan (22 checks) |
| `review_rela_attr.py` + `rela_attr_checks.json` | `.rela.dyn` + `attributeTypes` + col3 (18 checks) |
