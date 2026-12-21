# T022 — Trabalhador B: metadata-intervals (R3 + R4) — notes.md

> NOTA DE STAGING (proposta de fila T022, rev 2390–2395): esta cópia traz as correções do revisor aplicadas — ver `package_manifest.json`, seção `reviewer_corrections`. O arquivo original em `work/` está intacto.

Trabalhador B da reconciliação do T022 (repo público `c1c3ru/avtrwolrdcraft`).
Tarefa: recontar o universo completo de metadata (120.743 entradas) e mapear a
classificação de intervalos executáveis — o que existe, o que falta, o que é
unknown. **Nada escrito no GitHub. Só arquivos locais.**
Vereditos aqui são PROPOSTOS; a revisão independente vem depois, por outro agente.

Diretório de trabalho:
`~/workspace/avtrwolrdcraft-t026/t022-reconciliation/work/worker-b-metadata-intervals/`

## 1. Insumos (SHAs conferidos por leitura, todos conferem)

| insumo | caminho | SHA-256 | tamanho |
|---|---|---|---|
| `libil2cpp.so` | `~/workspace/avtrwolrdcraft-t026/t021-onda-a/inputs/libil2cpp.so` | `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728` | 74.680.624 B |
| `global-metadata.dat` | `~/workspace/avtrwolrdcraft-t026/t021-onda-a/inputs/global-metadata.dat` | `1ea14cf5829d5c31e5e967b1608b5701020ab0d24bd4ab69d9f1e2b243467bc6` | 16.072.324 B, magic `0xfab11baf`, v31 |
| `metadata_methods.jsonl` | `~/workspace/avtrwolrdcraft-t026/t021-onda-a/work/T021__METADATA__tables-verify/metadata_methods.jsonl` | `7d6a73ceae5f67589766b8bb7878caed08eb56d1619b1cd55302135482b20eeb` | 120.743 linhas |
| `assembly_csharp_methods.jsonl` | `~/workspace/avtrwolrdcraft-t026/t021-onda-a/work/T021__METADATA__tables-verify/assembly_csharp_methods.jsonl` | `30dbb43d44e8e984d1382c3afd6511c8ff09ecca99b1f78ec88896ad59da13d8` | 36.421 linhas |

Restrições respeitadas: sem clone do repo; sem baixar o repo; nada lido,
processado ou executado dentro de `~/workspace/avtrwolrdcraft` (nem `git`
lá); nenhum código do repo executado — só scripts próprios, stdlib Python,
neste workspace; nada essencial em `/tmp`; nenhum acesso ao GitHub.

## 2. Método e comandos

Script próprio `census.py` (stdlib apenas, 1.784 linhas), rodado de ponta a
ponta em 2026-12-20/21 (~8 s):

```
cd ~/workspace/avtrwolrdcraft-t026/t022-reconciliation/work/worker-b-metadata-intervals
python3 census.py
```

Passos: `step_inputs` (SHA dos 4 insumos) → `step_header` (31 pares do
header v31) → `step_attribute_types` → `step_images_table` (96 imagens) →
`step_types_table` (16.859 tipos, contagens empacotadas u16) →
`step_metadata_census` (R3, 120.743 linhas) → `step_raw_methods_table`
(tabela bruta de métodos, 36 B/registro) → `step_assembly_cross` (36.421
linhas + `.rela.dyn`) → `step_elf` + `classify_coverage` (R4) →
`step_eh_frame` (`.eh_frame` + `.eh_frame_hdr`) → `step_run_scan`
(bloco não-token, em ordem de mdi) → `step_dynsym` (hipótese `.dynsym`).

Validações independentes (fora do script):

```
readelf --debug-dump=frames-interp libil2cpp.so   # contagem FDE: 242.878
readelf --debug-dump=frames-interp libil2cpp.so | grep -c ' FDE cie='   # 242878
readelf --debug-dump=frames-interp libil2cpp.so | grep -B1 -A1 1b55b34  # FDE duplicada
```

Leitura manual dos bytes do primeiro CIE/FDE e do `.eh_frame_hdr` (para
debugar o parser `.eh_frame` — ver §3, bugs B2–B4).

## 3. Bugs encontrados e corrigidos (nesta sessão)

Todos os bugs abaixo afetavam números já reportados na sessão anterior; os
números finais neste documento são os da corrida corrigida.

- **B1 — índice posicional em `step_raw_methods_table` (e no run scan).**
  O script comparava `rows[i]` (posição no arquivo) com o registro bruto
  `i` (mdi), mas **a ordem do arquivo NÃO é ordem de mdi**
  (`file_order_equals_mdi_order: false`; primeiro desencontro no índice 23;
  `rows[100]` tem mdi 109). A ordem do arquivo segue os intervalos de
  métodos da tabela de tipos, não a tabela de métodos. Efeito: `token_mm`
  53.231, `paramcount_mm` 29.991 e `tiling_bad` 25.949 estavam ERRADOS, e
  os exemplos de `flags_mm` tinham rótulos de linha trocados. Correção:
  `rows_by_mdi = {mdi: row}` e comparações por mdi. Valores corretos após
  o conserto: token 0, tiling 0, paramcount 0, slot 0, flags 137.
  O run scan também passou a iterar em ordem de mdi (os "runs" só fazem
  sentido na ordem da tabela de métodos).
- **B2 — CIE versão 1 sem parse do dado de augmentation.**
  Os dois CIEs do arquivo são versão 1, augmentations `zR` e `zPLR`, com
  FDE encoding `0x1b` (pcrel|sdata4). O parser só lia o dado de augmentation
  para versão ≠ 1, deixando `fde_encoding = 0x00` (absptr) — todos os starts
  de FDE saíam lixo (`with_meta=0`, `covered=0`). Correção: ler o dado `z`
  para todas as versões (em v1, `return_address_register` é 1 byte).
- **B3 — dado de augmentation iterado como letras.**
  O laço antigo iterava sobre os bytes do dado de augmentation como se
  fossem as letras (`unknown CIE augmentation '\x1b'`). O correto: iterar
  as letras da STRING de augmentation (`zR`, `zPLR`) e consumir os valores
  do dado em ordem (`R` → 1 byte; `P` → encoding + endereço, pulado só
  pelos bits de formato via `skip_encoded`; `L`/`B`/`G` → 1 byte).
- **B4 — `.eh_frame_hdr`: datarel não suportado + tamanho de seção errado.**
  A tabela usa `table_enc = 0x3b` (datarel|sdata4) com base datarel =
  `sh_addr(.eh_frame_hdr)` (`0x1062db0`); o parser rejeitava datarel
  (`0x30`). Correção: `read_encoded(..., datarel_base=...)`.
  Correção adicional de registro: o tamanho da seção `.eh_frame_hdr` é
  **1.943.036 B** (lido do section header e confirmado pela aritmética
  pcrel do `eh_frame_ptr`), NÃO 1.937.916 B como constava no rascunho
  anterior. A tabela (242.877 × 8 + 12 = 1.943.028 B) cabe DENTRO da seção
  com 8 bytes de folga — a história de "tabela transbordando para o gap"
  do probe anterior era artefato do tamanho errado e está descartada.
- **B5 — teste de delegate estreito demais.**
  O teste `declaring_type.endswith("Delegate")` contava 96 dos 137
  mismatches de flags; os outros 40 são métodos delegate (`.ctor`/`Invoke`/
  `BeginInvoke`/`EndInvoke`, xor `0x30000`, valores de flags idênticos aos
  dos `*Delegate`) de tipos delegate sem o sufixo (`EasingFunction`,
  `ApplyTween`, `TransformationGetter`, `TryLoadDelegate`1`, …).
  Correção: teste pelo padrão de método + xor. Resultado final: 136
  delegate-pattern + 1 xor `0x1000000` = 137, `all_explained: true`.

## 4. Resultados medidos (corrida final corrigida)

### 4.1 Header de `global-metadata.dat` (v31, 31 pares)

Par 5 methods: 120.743 × 36 B. Par 10 parameters: 120.178 × 12 B —
**confirmado**: soma de `parameter_count` no JSONL = 120.178 exatamente.
Par 11 fields: 87.759 × 12 B. Par 19 types: 16.859 × 88 B. Par 20 images:
96 × 40 B. Par 25 attributeTypes: 347.544 B = 43.443 × 8 B (entradas de
8 B confirmadas: 91 violações de ordem de token vs 14.481 para 12 B).
A leitura anterior de "33 pares / par extra em 18" estava errada: o layout
clássico tem 31 pares; par 18 É `interfaceOffsets` (18.868 × 8 B).

### 4.2 Tabela de imagens (96) e de tipos (16.859)

- Imagens: soma `type_count` = 16.859. Campos [8]/[9] = (start, count) na
  tabela attributeTypes: as imagens particionam as entradas [0, 43442);
  entrada 43442 descoberta (sentinela, token `0x20000000`, offset 777029
  em attributesInfo); multi-cobertura 0. Campo [7] desconhecido: 1 em 95
  imagens, 0 só em `__Generated`.
- Tipos (contagens empacotadas u16 — todas as somas conferem exatamente):
  methods lo[16] = 120.743; properties hi[16] = 19.175; fields lo[17] =
  87.759; events hi[17] = 758 (implica entradas de evento de 24 B);
  nested lo[18] = 5.446; vtable hi[18] = 221.020; interfaces lo[19] =
  6.404; interfaceOffsets hi[19] = 18.868.
- Partições exatas: métodos 14.208 intervalos, 0 gaps, 0 overlaps, fim
  120.743; fields 12.812 intervalos, 0 gaps/overlaps, fim 87.759. Mas a
  tabela de tipos **NÃO está em ordem de método**: 5.011 violações de ordem
  (métodos), 4.882 (fields). Ex.: VideoPacksCreator é o tipo 13,
  methodStart 23, count 7 (mdi 23..29), antes dos métodos do tipo 11
  `<Start>d__32` (mdi 30..35). É por isso que o arquivo JSONL não está em
  ordem de mdi (bug B1).

### 4.3 R3 — censo de `metadata_methods.jsonl` (120.743)

| medida | valor |
|---|---|
| total de linhas | 120.743 |
| vaddr nulo (JSON null) | 10.336 |
| vaddr não-nulo | 110.407 |
| vaddr distintos não-nulos | 110.407 |
| **ponteiros duplicados** | **0 — não há aliases/corpos compartilhados por ponteiro** |
| imagens distintas no arquivo | 92 |
| tokens distintos (strings) | 36.421 |
| pares (imagem, token) distintos | 120.743 (duplicados 0) |
| regra rid por imagem (`rid == mdi - mdi_min + 1`, tabela `0x06`) | 0 mismatches |
| atribuição de imagem vs tabela de tipos | 0 mismatches |
| mdi contíguo 0..120742 | sim |
| ordem do arquivo == ordem de mdi | **não** (primeiro desencontro no índice 23) |
| soma `parameter_count` | 120.178 (= par 10 do header) |
| métodos com entrada em attributeTypes (casamento correto por imagem) | 18.479 |
| imagens com tipos mas zero métodos no arquivo | 4: `UnityEngine.dll`, `UnityEngine.TilemapModule.dll`, `UnityEngine.GridModule.dll`, `UnityEngine.SpriteShapeModule.dll` |

Padrões de nome (do JSON): nome começa com `<`: 3.748; nome contém
`MoveNext`: 995; `declaring_type` contém `d__`: 3.810; nomes
`.ctor`/`cctor`: 16.018; acessores `add`/`remove`: 24.288;
`Invoke`/`BeginInvoke`/`EndInvoke`: 655; nome contém `Wrapper` ou
`Invoker`: **17**.

Top 10 imagens por nº de métodos (detalhe em `per_image.csv`, 92 linhas):

| imagem | métodos | nulos | não-nulos |
|---|---|---|---|
| Assembly-CSharp.dll | 36.421 | 590 | 35.831 |
| mscorlib.dll | 12.599 | 1.884 | 10.715 |
| Unity.Mathematics.dll | 9.338 | 0 | 9.338 |
| UnityEngine.UIElementsModule.dll | 7.488 | 1.474 | 6.014 |
| System.Xml.dll | 6.663 | 269 | 6.394 |
| System.dll | 5.065 | 361 | 4.704 |
| Newtonsoft.Json.dll | 4.181 | 426 | 3.755 |
| Unity.Burst.dll | 3.677 | 42 | 3.635 |
| System.Core.dll | 3.371 | 652 | 2.719 |
| System.Data.dll | 3.326 | 148 | 3.178 |

As outras 84.322 entradas (120.743 − 36.421) são definições de método
ordinárias das outras 91 imagens (framework + engine), quantificadas por
imagem em `per_image.csv`. Nulos por imagem: mscorlib 1.884,
Unity.Collections 1.482, UIElementsModule 1.474, System.Core 652,
Assembly-CSharp 590, Newtonsoft.Json 426; 33 imagens têm 0 nulos.

### 4.4 Tabela bruta de métodos — layout v31 medido empiricamente

`Il2CppMethodDefinition` (36 B): [0] nameIndex, [1] declaringType,
[2] returnType, [3] **DESCONHECIDO** (`0x08000000` em 120.450 linhas; 293
linhas variantes com 292 valores distintos, delta 3..18.250; imagens:
Newtonsoft.Json 251, Assembly-CSharp 11, System.dll 11,
UnityEngine.Purchasing.Stores 8, mscorlib 4; 35 genéricos; NÃO é índice em
attributeTypes por casamento de token, 0/293; NÃO é parameterStart, 0/293), [4] parameterStart (−1 sse 0 parâmetros;
tiling provado: bad=0, endpoint 120.178, neg1_ok 53.137), [5]
genericContainerIndex (1.840; 0 mismatches vs arquivo assembly; 89 em
Assembly-CSharp), [6] token (0 mismatches vs JSONL), [7] flags (137
mismatches vs arquivo assembly — ver abaixo), [8] slot (u16 baixo, 0
mismatches) | parameterCount (u16 alto, 0 mismatches).

- **Não existe invokerIndex/delegateWrapperIndex na definição de método
  v31**: wrappers/invokers/thunks não podem ser distinguidos a partir de
  metadata. Piloto mdi 21741 (OnClick): raw9 `[67845, 3720, 33025,
  134217728, 4294967295, 4294967295, 100685038, 196, 5]`; token `0x060054ee`;
  flags 196; slot 5; paramCount 0.
- Flags: 137 mismatches vs assembly, todos explicados — 136 com xor
  `0x30000` (métodos delegate `.ctor`/`Invoke`/`BeginInvoke`/`EndInvoke` de
  34 tipos delegate; 96 em tipos terminados em `Delegate`, 40 em outros
  nomes) + 1 com xor `0x1000000` (mdi 1989,
  `UnitySourceGeneratedAssemblyMonoScriptTypes_v1::Get`, raw 16777361,
  assembly 145). Exemplos: mdi 1231–1234 `EaseTypeDelegate`
  (`.ctor`/`Invoke`/`BeginInvoke`/`EndInvoke`).

### 4.5 Cruzamento com `assembly_csharp_methods.jsonl` (36.421)

Conjunto mdi idêntico às linhas Assembly-CSharp do metadata; mismatches de
campo {} (7 campos comparados, 36.421 linhas); first_16_bytes: match
35.831, mismatch 0, null 590. Ponteiros via `.rela.dyn` (bytes do arquivo
no slot são 0; o reloc RELATIVE carrega o endereço em r_addend): relocs
RELATIVE totais 477.256; na tabela de ponteiros 35.831; reloc ok=35.831,
bad=0; linhas nulas com reloc 0; addend 0 na tabela 0; addends estranhos 0.
Piloto: slot `0x4280260`, reloc tipo 1027 (R_AARCH64_RELATIVE), addend
`0x1c51210`. Tabela de ponteiros começa em `0x4280260`
(= method_pointers_vaddr 69730912). Nulos em Assembly-CSharp: 590;
distintos não-nulos 35.831; generic container 89.

### 4.6 R4 — ELF e cobertura

- Máquina 183 (AArch64); 14 phdrs; 8 LOADs; 2 exec LOADs: idx2 vaddr
  `0x1914d6c`..`0x3f95d80`, offset `0x1910d6c`..`0x3f91d80`, filesz
  40.374.292 (R E); idx6 vaddr `0x4730000`..`0x4731000`, offset
  `0x471c000`..`0x471d000`, filesz 4096 (R E). `e_entry` = `0x1914d6c`
  (início de .text). DT_INIT = `0x4730000` — o stub idx6 **É** a função
  DT_INIT. DT_INIT_ARRAY `0x41ac858`, INIT_ARRAYSZ `0xc0` (24 entradas),
  FINI_ARRAYSZ `0x10`.
- Seções: .text `0x1914d6c` tamanho 3.392.676; il2cpp `0x1c51210` tamanho
  36.972.432; .plt `0x3f939a0` tamanho 9.184; .eh_frame `0x123d3b0`
  tamanho 7.158.204; .eh_frame_hdr `0x1062db0` tamanho **1.943.036**
  (corrigido — ver B4).
- Stub idx6: 80 bytes usados (70 não-zero, último offset não-zero `0x4f`),
  resto zeros; 16 palavras de instrução + 16 bytes ASCII `K0G0ApLw1HSyDnx6`
  em `0x40`..`0x4f`. Decodificado com confiança: BTI J; mov x6,#0; mov
  x7,#0x40; mov x2,#1; mov x3,#0; adrp x0→`0x4730000`; adrp x1→`0x0`;
  adrp x16→`0x4728000`; add x1,x1,x3; stp x1,x2,[sp,#-16]!; add x0,x0,x7;
  add x1,sp,#0xc; blr x16; ldp x16,x17,[sp],#16; ret. Palavra LDR
  `0xf8666a11` NÃO decodificada (sem desassemblador AArch64 na VM).
- Cobertura: todos os 110.407 não-nulos dentro de exec LOAD filesz
  (110.407 no idx2, 0 no idx6); todos na seção il2cpp (0 em .text, 0 em
  .plt); nulos 10.336; file_offset re-derivado confere 110.407/110.407,
  mismatches 0; 0 fora de exec.

### 4.7 `.eh_frame` — parser corrigido e validado (bugs B2–B3)

- CIEs: 2, augmentations `zPLR` e `zR`, FDE encoding `0x1b` (pcrel|sdata4)
  nos dois.
- **FDE count 242.878 — confere exatamente com o readelf**
  (`grep ' FDE cie='` = 242.878; 960.444 linhas totais). Primeiros FDEs do
  readelf: pc `0x1914d6c` (início de .text). Meu `fde_starts_mine.txt`
  começa em `0x1914d6c` e termina em `0x3f9323c`.
- FDE starts com entrada de metadata: **110.407 (todos os vaddrs
  não-nulos; `metadata_vaddr_without_fde_start = 0`)**.
- **FDE starts SEM entrada de metadata: 132.470** — 76.165 na seção il2cpp,
  56.305 em .text, 0 em outro lugar. Todos os 76.165 de il2cpp caem
  DENTRO do span de metadata (`[min, max]` = `0x1c51210`..`0x3f9323c`),
  i.e., intercalados entre os métodos com metadata; 0 abaixo do primeiro
  ou acima do último vaddr de metadata.
- **FDE duplicada: 1.** Start `0x1b55b34` aparece em 2 registros:
  `.eh_frame` offset `0x64d490` (range 0 — FDE de comprimento zero) e
  offset `0x64d4a8` (range 248). Confirmado independentemente pelo readelf
  (`pc=0000000001b55b34..0000000001b55b34` e
  `pc=0000000001b55b34..0000000001b55c2c`).
- `.eh_frame_hdr`: version 1, `eh_frame_ptr_enc 0x1b`, `fde_count_enc
  0x03`, `table_enc 0x3b` (datarel|sdata4, base `0x1062db0`).
  `fde_count` = 242.877; tabela decodificada 242.877 entradas, todas em
  exec, ascendente, todos os 242.877 `fde_ptr` dentro de `.eh_frame`,
  folga de 8 bytes dentro da seção. **O conjunto da tabela == conjunto
  dos starts de FDE** (`hdr_table_set_matches_fde_starts: true`); a
  comparação por LISTAS dá falso só por causa da duplicata. A diferença
  242.878 (registros) vs 242.877 (tabela) é EXATAMENTE a FDE duplicada de
  range 0.
- Cobertura dos intervalos FDE: 2 intervalos fundidos,
  `0x1914d6c`..`0x1c510dc` e `0x1c51210`..`0x3f93240`, cobrindo
  40.362.912 / 40.378.388 bytes de exec (99,9617%). Não cobertos: 15.476 B
  = .plt 9.184 (sem FDEs) + página do stub DT_INIT 4.096 (sem FDEs) +
  gaps intra-idx2 2.196 (308 B no fim de .text + 1.888 B no fim de il2cpp).
  Nenhum start de FDE em .plt ou no stub idx6.
- `metadata_vaddr_inside_fde_range_not_at_start` = 110.406: artefato da
  fusão de intervalos adjacentes (os métodos de il2cpp são contíguos, cada
  FDE termina onde a próxima começa), NÃO evidência de métodos aninhados.
  Todos os 110.407 vaddrs de metadata SÃO starts de FDE.
- `.dynsym` vs FDE: todos os 1.568 valores distintos de STT_FUNC têm start
  de FDE (`stt_func_without_fde_start = 0`).

### 4.8 `.dynsym` — hipótese testada e rejeitada (bloco 6.390)

`.dynsym`: 2.465 entradas; por tipo: NOTYPE 4, OBJECT 635, FUNC 1.826;
por shndx: 1.734 FUNCs em .text, 92 indefinidos (valor 0). STT_FUNC
não-zero: 1.734; distintos não-zero: 1.568 (166 valores duplicados —
aliases). Cruzamentos: STT_FUNC sem entrada de metadata: 1.568; vaddr de
metadata sem símbolo STT_FUNC: 110.407 (nenhum vaddr de metadata tem
símbolo `.dynsym` — os FUNCs do `.dynsym` são funções nativas de .text,
ex. `il2cpp_image_get_name` em `0x1b935d8`, `il2cpp_object_unbox` em
`0x1b932f8`); STT_FUNC sem start de FDE: 0; starts de FDE sem símbolo
`.dynsym`: 241.309. **Nenhuma contagem é 6.389 ou 6.390.**

### 4.9 Run scan — bloco não-token (6.390): reproduzido na tabela de usos de metadata (correção do revisor 2 — o run scan procurou nos universos errados)

Runs medidos em ordem de mdi (nenhum run em [6000, 7000] em nenhum flag):

| flag | total | maior run (mdi) |
|---|---|---|
| null_vaddr | 10.336 | 410 (93210..93619) |
| slot_65535 | 87.077 | 2.953 (96042..98994) |
| flags bit `0x1000000` | 9.818 | 706 (69055..69760) |
| has_attribute_types_entry | 18.479 | 1.113 (97160..98272) |
| declaring_type `d__` | 3.810 | 210 (28535..28744) |
| token_rid_mismatch | 0 | — |
| dup_vaddr | 0 | — |
| vaddr_outside_exec | 0 | — |
| mdi_outside_own_image_method_range | 0 | — |
| generic (genericContainer) | 1.840 | — (nenhum run ≥100) |
| col3_variant | 293 | — (nenhum run ≥100) |
| flags bit `0x30000` | 910 | — (nenhum run ≥100) |
| name starts `<` | 3.748 | — (nenhum run ≥100) |

Contagens candidatas que NÃO são 6.389/6.390: métodos com/sem entrada de
atributo por token apenas (78.620/42.123 — método errado, confunde
imagens; o correto por imagem é 18.479), tipos declarantes distintos
(12.624 pares imagem+tipo; 12.156 nomes). A contagem de 6.389/6.390 não foi reproduzida pelo run scan (ordem de arquivo nem de mdi) nem pelo `.dynsym` — porque o bloco não vive nesses universos: ele foi reproduzido exatamente na tabela de usos de metadata (`.got` → `.data`, 6.390 entradas consecutivas em `0x42e55f8..0x42f1da8`).

### 4.10 attributeTypes (contexto)

Tokens distintos por tabela: `0x02`: 2.669 tipos; `0x04`: 10.408 fields;
`0x06`: 9.549 métodos; `0x08`: 1.801 params; `0x14`: 6 eventos; `0x17`:
2.905 properties; `0x20`: 2 assemblies. Total distintos 27.340 vs 43.443
entradas (tokens repetem).

## 5. Divergências (o que não bate com ondas anteriores)

1. **Bloco não-token 6.390 (correção do revisor 2, R4.c1 — era “6.389 (duas ondas) / 6.390 (doc RECON): NÃO reproduzido”): EXISTE.** Reproduzido exatamente na tabela de usos de metadata (`.got` → `.data`, com `.rela.dyn` aplicado): 6.390 entradas não-token consecutivas em `0x42e55f8..0x42f1da8`, histograma idêntico ao doc-fonte. O run scan e o `.dynsym` procuraram nos universos errados. A discrepância 6389/6390 é off-by-one do próprio documento-fonte (o intervalo escrito termina um slot antes do bloco real). Veredito adjudicado: `accept`. O que continua unknown é só a natureza/decodificador do bloco — filho unknown de follow-up para isso, não para a existência.
2. **2.404 funções `.eh_frame` sem entrada (T024 Onda A): EXPLICADO (correção do revisor 2, R4.c2).** 2.404 = funções `.eh_frame` sem metadata que contêm ≥1 call site direto a uma das 91 APIs de reflexão (7.503 sites), re-derivado exatamente de `reflection_call_sites.jsonl` do filho T024/REFLECTION. Censo global em starts distintos: 132.470 (76.165 em il2cpp + 56.305 em .text). Veredito adjudicado: `accept`. A população onde instanciações genéricas / wrappers / thunks vivem é os 76.165 FDEs de il2cpp sem metadata, mas eles não estão identificados individualmente aqui.
3. **Off-by-one 6.389 vs 6.390 no doc RECON:** real — o intervalo escrito no doc (`0x42e55f8..0x42f1da0`) contém 6.389 slots; o bloco real vai até `0x42f1da8` (6.390 entradas).
4. **Ordem do arquivo JSONL ≠ ordem de mdi** (primeiro desencontro no
   índice 23): propriedade do arquivo, não divergência de conteúdo. A
   ordem segue os intervalos de métodos da tabela de tipos.
5. **Tamanho da seção `.eh_frame_hdr`:** 1.943.036 B (section header +
   aritmética pcrel), não 1.937.916 B do rascunho anterior. A tabela cabe
   na seção (folga 8 B); não há "spill para o gap".
6. **Coluna [3] da definição de método:** 293 variantes sem explicação
   (não é índice em attributeTypes, não é parameterStart).
7. **Flags 137:** explicados integralmente (136 delegate-pattern +
   1 xor `0x1000000`); o teste estreito por sufixo `Delegate` (96) era
   insuficiente.
8. **FDE duplicada em `0x1b55b34`** (range 0 + range 248): explica a
   diferença 242.878 vs 242.877 entre `.eh_frame` e `.eh_frame_hdr`.

## 6. O que falta para a saída declarada do pai T022 (R4.d)

A saída declarada (`methods.jsonl` + classificação de intervalos
executáveis) **não existe** — 404 no repo (verificado pelo coordenador) e
ausente neste workspace. Este trabalho mapeia os universos e os cruza, mas
NÃO produz `methods.jsonl`. Para produzi-lo falta:

- Uma linha por intervalo executável (universo FDE: 242.878 registros /
  242.877 starts distintos), com token/definição → ponteiro → VA → offset
  → intervalo — incluindo os 132.470 FDEs sem entrada de metadata, os
  10.336 métodos nulos (sem corpo), as 56.305 funções nativas de .text e
  os intervalos sem FDE (.plt, stub DT_INIT, gaps).
- Identificação individual de wrappers/invokers/thunks e instanciações
  genéricas entre os 76.165 FDEs de il2cpp sem metadata — precisa de saída
  do Cpp2IL ou `.symtab`, nenhum presente neste workspace.
- Decisão sobre o bloco 6.390 e o corte 2.404 (divergências §5.1–5.2) — ambos resolvidos pelo revisor 2 (ver correções acima).

## 7. O que NÃO foi verificado / depende de insumo ausente

- Saída do Cpp2IL (não presente neste workspace).
- Qualquer coisa no repo GitHub (sem acesso usado; sem clone;
  `~/workspace/avtrwolrdcraft` não tocado).
- Execução do jogo / comportamento em runtime.
- Os tipos das 4 imagens com zero métodos no arquivo
  (`UnityEngine.dll`, Tilemap, Grid, SpriteShape) além da presença na
  tabela de header.
- A palavra LDR `0xf8666a11` do stub DT_INIT (sem desassemblador AArch64
  na VM: sem llvm-objdump, sem objdump aarch64, sem capstone).

## 8. Arquivos produzidos (neste diretório)

| arquivo | conteúdo | SHA-256 |
|---|---|---|
| `census.py` | script próprio (stdlib), 1.784 linhas | `dbd0fb12914867ad759908bb36ed304d9e415bc0d292feb1b216532d4acdf2d5` |
| `census_r3.json` | inputs, header, attributeTypes, images, types, R3, raw_methods_table, assembly_cross | `766a76bb79cd3afbe04a90ce2c4500ae1fbac775c0446c36008afc4b7373ab5c` |
| `census_r4.json` | elf, coverage, eh_frame, run_scan, dynsym | `ddae656e3f7d4f47f6eb1884a89778fb068fb376abf3da1d7a9ad79c71d948db` |
| `per_image.csv` | 92 imagens: contagem, nulos, mdi_min/max, tokens, tipos, param_sum | `30eb5b3a0be1093d6e05f0058f8587a17dc21b7fd536a28fc4679b5d3fac263b` |
| `fde_starts_mine.txt` | 242.878 starts de FDE, ordenados (corrigido — começa em `0x1914d6c`) | `9067cef6292696219c738c89a605e142901099d19558624f0f57106912ef46f8` |
| `result.json` | vereditos propostos por item (10 accept, 2 accept-partial, 3 pending) | — |
| `notes.md` | este arquivo | — |

Os insumos de 74 MB NÃO foram copiados; são referenciados por caminho+SHA
(§1). Nada essencial em `/tmp`.

## 9. Resumo executivo (para o pai)

- Universo de metadata recontado: **120.743** entradas, 110.407 ponteiros
  distintos, **0 duplicados**; 10.336 nulos; 92 imagens com métodos
  (4 imagens têm tipos mas zero métodos); Assembly-CSharp 36.421 com
  **0 mismatches** de campo e 35.831/35.831 ponteiros resolvidos via
  `.rela.dyn`.
- Cobertura executável: **110.407/110.407** dentro de exec LOAD, todos em
  il2cpp, 0 fora; file_offset re-derivado 110.407/110.407.
- Universo executável real é maior que o de metadata: **242.878 FDEs**
  (validados contra o readelf), dos quais **132.470 sem entrada de
  metadata** (76.165 em il2cpp + 56.305 em .text); todos os 110.407
  vaddrs de metadata SÃO starts de FDE. A tabela `.eh_frame_hdr`
  (242.877) cobre exatamente o conjunto de starts distintos; a diferença
  de 1 é uma FDE duplicada de range 0 em `0x1b55b34` (confirmada pelo
  readelf).
- **Bloco 6.390: EXISTE** (reproduzido na tabela de usos de metadata, `0x42e55f8..0x42f1da8`) — `accept`; a natureza/decodificador segue unknown e precisa de follow-up.
- **2.404 do T024: EXPLICADO** (corte escopado por reflexão, 7.503 sites; censo global 132.470/76.165/56.305) — `accept`.
- `.dynsym` examinado pela primeira vez: 1.568 FUNCs distintos, nenhum
  explica 6.389; todos têm FDE; nenhum vaddr de metadata tem símbolo
  `.dynsym`.
- Saída declarada do pai (`methods.jsonl` + classificação) continua
  ausente; os universos medidos aqui são os insumos para construí-la.
