# Revisão independente — T024/VTABLE/census-residue (Onda B)

**Veredito adjudicado: `accept`.**

**Revisor:** revisor independente (não é o autor do trabalho). Julgamento feito
pelos **arquivos em disco**, com re-derivação própria a partir dos bytes —
script próprio (`/tmp/review_residue.py`, leitor ELF próprio com LOADs + RELA
`R_AARCH64_RELATIVE`, leitor de metadata v31 próprio; não importou
`t024_common.py` nem `t024_common_fixed.py`). Nada escrito no GitHub; nada
alterado fora dos dois arquivos desta revisão.

**Insumos re-verificados por SHA:** libil2cpp.so `b63661fa…`, global-metadata.dat
`1ea14cf5…` — ambos conferem. SHAs-fonte da Onda A conferem com os arquivos
aplicados (`vtable_slots` `2153ca40…`, `vtable_census` `f1f0f9e2…`,
`interface_offsets` `01098ba1…`).

## Checks

| Check | Resultado |
|---|---|
| Causa raiz (declaring_type_index como índice de typedef vs índice no array runtime `types`) | **PASS** — lida no módulo vigente (`t024_common.py:241-244`: guarda `decl < types.count` e faz `type_row(decl)`). Caso td 473: `decl`=16507 → typedef[16507] = `Google.Play.Integrity.StandardIntegrityTokenRequest` (errado); via array runtime: `Il2CppType` tipo 0x12, data=480 = `PazuCore.AndroidFileManager` (certo). O módulo vigente ainda só prefixa 1 nível, o que também erraria cadeias de profundidade 2–3 |
| Re-derivação V2 (tabela nestedTypes, via pura de metadata) — amostra | **PASS** — amostra determinística de 90 typedefs (60 aleatórios seed 20261220 + 20 primeiros + 2 casos STRING + 10 de profundidade ≥2): 90/90 conferem com `type_name_corrections.jsonl` |
| Re-derivação V2 — completa | **PASS** — 5.446/5.446 conferem. Tiling exato re-derivado: soma `nested_type_count` = 5.446 = tamanho da tabela nestedTypes (21.784 B). Profundidades 5.248/193/5 (1/2/3 níveis) conferem |
| Re-derivação V1 (declaring_type_index via array runtime `types`, ELF) — completa | **PASS** — 5.446/5.446 conferem com as correções, incluindo os 2 casos STRING (td 6407/6408: `decl`=30930 → `Il2CppType` tipo 0x0E, data=6409=0x1909=`System.String`). V1 == V2 em 16.859/16.859 (top-level coincide trivialmente nas duas vias). Ver nota de método abaixo |
| Módulo vigente erra 5.446/5.446 aninhados | **PASS** — `type_full_name` vigente reproduzido por conta própria difere do correto nos 5.446 aninhados e em 0 typedefs top-level; `type_current` do arquivo de correções reproduz o vigente em 5.446/5.446. A medida da re-revisão C1-D1 (1.003) era de fato a diferença entre dois geradores errados |
| Soma das linhas corrigidas 43.000 + 5.429 + 4.729 = 53.158 | **PASS** — diff linha a linha contra os arquivos aplicados da Onda A: slots 43.000, census 5.429, offsets 4.729; total 53.158 |
| Contagens intactas | **PASS** — recontadas dos arquivos corrigidos: 16.859 tipos (16.114 com vtable / 745 sem); 221.020 slots; 219.605 resolvidos (99,36%); 1.415 unknown; interface_offsets 18.868; 219.605 + 1.415 = 221.020 |
| Diff restrito ao campo `type` | **PASS** — nos 3 arquivos, o único campo que difere é `type` (43.000/5.429/4.729 ocorrências); `type_index` preservado em 100% das linhas; reconstrução byte a byte (trocar o valor de `type` de volta) reproduz a linha original em 53.158/53.158 linhas alteradas, 0 falhas |
| SHAs dos arquivos corrigidos == `result.json` | **PASS** — slots `301f1256…`, census `6e999c90…`, offsets `51e661f1…`, corrections `7cf14871…`, módulo fixo `7acccf97…` |
| Nomes corrigidos sem resíduos | **PASS** — 0 ocorrências de `<Module>`, `?` ou `<>` desbalanceado nos 3 arquivos corrigidos |
| Sanidade em tipos aninhados conhecidos | **PASS** — `Dictionary`2+Entry` (td 7863), `System.ArraySegment`1+Enumerator` (td 6447), `MiniJSON.Json+Parser+TOKEN` (td 388) — todos na forma .NET correta, re-derivados por V2 |
| V3 (owner do filho CLOSURES, outra origem) | **PASS** — 1.147/1.147 closures têm o owner na cadeia corrigida; 1.143 com owner imediato e 4 com owner no nível externo de cadeia de profundidade 2 (td 399, 4470, 4471, 5458) — exatamente como alegado |
| 17 typedefs corrigidos fora do censo | **PASS** — 17 typedefs corrigidos não estão em `vtable_census.jsonl` (sem vtable); cobertos pelo módulo corrigido em re-gerações futuras, como alegado |
| 382 top-level da deriva antes→atual | **PASS (consistente)** — `drift_verify.json` (artefato do trabalhador): top_drift 382, V1==atual 382; minha varredura do módulo vigente: 0 typedefs top-level com nome errado — ou seja, a forma antiga os prefixava errado e a vigente está certa, como alegado |
| Módulo corrigido vs original (`diff`) | **PASS** — diff restrito a: novo `_declaring_map` + reescrita de `type_full_name` (cadeia via nestedTypes); resto byte-idêntico ao original |
| Gates mecânicos | **PASS (N/A parcial)** — este item não cita endereços de código nem `file_offset`, então os gates de "endereço é instrução real" e "delta 0x4000" não se aplicam aqui. O único hex na prosa é `0x1909`, verificado mecanicamente nos bytes (data=6409 do `Il2CppType` STRING, td 6407/6408). Nenhum hex escrito à mão sem fonte mecânica. Metadados copiados verbatim: `type_index` e demais campos byte-idênticos (ver diff restrito acima) |

## Nota de método (transparência, não-defeito)

Minha primeira hipótese de layout para a V1 (struct `Il2CppType` de 16 B
diretamente no array) falhou: o byte de tipo lido não era válido. Após ler o
`drift_verify.py` do trabalhador, corrigi o layout — o array `types` é um
array de **ponteiros** de 8 B para structs `Il2CppType` (`p =
pointer(base + decl*8)`; tipo em `(u32(p+8)>>16)&0xFF`; data =
`pointer(p)`) — e re-executei a V1 com meu próprio leitor ELF/metadata. O
acordo 5.446/5.446 da V1 corrigida, somado à V2 (via pura de metadata, sem
ELF, 5.446/5.446) e à V3 (outra origem, 1.147/1.147), sustenta a correção; a
V1 não é, portanto, uma derivação 100% independente no layout, mas é
independente na execução e confirmada por duas vias que não dependem dela.

## Defeitos

Nenhum defeito material. Observação (não-defeito, já documentada pelo autor
em `notes.md`): o módulo compartilhado vigente
(`t024-onda-a/work/shared/t024_common.py`) **não** foi alterado — o fix vive
em `scripts/t024_common_fixed.py` neste diretório. Re-gerações futuras com o
módulo compartilhado reproduzirão a deriva até que o fix seja portado para
ele. Isso é decisão do coordenador, não bloqueio deste item: o entregável
aqui são os 3 `.jsonl` corrigidos (drop-in) + o módulo corrigido.

## Sobre o enquadramento (resíduo de filho `done` como item próprio da Onda B)

Sustento o `accept` como item próprio. O resíduo R1 foi documentado na
re-revisão C1-D1 como deriva pré-existente fora do escopo do fix-up; esta
Onda B o fecha com re-derivação mecânica completa (não amostral), três vias
concordantes, contagens intactas e diff restrito ao campo `type`. Não é
re-execução do censo nem reabertura do filho: o censo em si não foi
re-rodado, só o campo `type` foi corrigido, e os arquivos são substituição
drop-in dos aplicados da Onda A. Registrar como item próprio da Onda B é o
enquadramento adequado; não há nada a reclassificar.

## Veredito final

**accept.** Deriva real (5.446/5.446 aninhados), causa raiz exata e verificada
nos bytes, correção re-derivada por três vias concordantes, 53.158 linhas
corrigidas com diff restrito ao campo `type`, contagens intactas, zero
defeitos materiais. Nada pendente para `accept` neste item.
