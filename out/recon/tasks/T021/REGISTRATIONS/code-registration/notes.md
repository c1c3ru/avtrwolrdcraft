# T021/REGISTRATIONS/code-registration — notas de execução (Trabalhador C, Onda A)

## Veredito proposto: accept

CodeRegistration localizada e decodificada integralmente, com reconciliação
módulo-vs-registration conferindo (96/96).

## O que foi verificado e como

Script próprio, Python stdlib apenas:
`work/scripts/decode_registrations_final.py` (v1.0.0). Nenhum código do repo
foi executado ou importado. Insumos com SHAs verificados em runtime
(libil2cpp.so `b63661fa…`, base.apk `c7edf76f…`, metadata extraída
`1ea14cf5…`). Unity **2022.3.70f1**, metadados v31 (versão lida dos bytes de
`.rodata`, 25+ ocorrências da string). Layout de referência: header
2022.3.70f1 (nneonneo/il2cppversions, lido como referência — não é código do
repo).

### Localização — cadeia de proveniência byte-level

1. Array `codeGenModules`: 96 slots contíguos em `.data`, `0x4276ef8`
   –`0x42771f8` (file offset `0x426aef8`), cada slot com relocação
   `R_AARCH64_RELATIVE` para uma struct de módulo do mapa do filho 3.
2. Um único slot aponta para o início do array: `0x3f9a350` (em
   `.data.rel.ro`, relocação → `0x4276ef8`) — esse slot é o campo
   `codeGenModules` da struct.
3. Base = slot − 128 bytes = **`0x3f9a2d0`** (file offset `0x3f922d0`),
   struct de 17 qwords (136 bytes) conforme o header 2022.3.70f1.
   Os 16 bytes imediatamente anteriores pertencem a outra estrutura (dois
   ponteiros idênticos para `0x435fe10`; não são (count, pointer) desta
   struct — o count seria um implausível `0x435fe10`).

Validação independente do layout: o padrão de índices
count/ponteiro de `_strict_codereg` (il2csharp) casa exatamente
(counts em qwords 0/2/5/7/11/13; ponteiros em 1/3/4/6/8/9/10/12/14;
qword 15 = 96; qword 16 = array). `codeGenModules` é
`Il2CppCodeGenModule**` (array de ponteiros) — por isso os módulos estão
espalhados em `.data.rel.ro` e não num array contíguo de structs.

### Campos decodificados (17/17)

| # | campo | valor |
|---|---|---|
| 0 | reversePInvokeWrapperCount | 71 |
| 1 | reversePInvokeWrappers | `0x3fba570` |
| 2 | genericMethodPointersCount | 75683 |
| 3 | genericMethodPointers | `0x403d3a8` |
| 4 | genericAdjustorThunks | `0x3fcd838` (sem contador no struct) |
| 5 | invokerPointersCount | 16451 |
| 6 | invokerPointers | `0x3f9a358` |
| 7 | unresolvedIndirectCallCount | 2701 |
| 8 | unresolvedVirtualCallPointers | `0x3fba7a8` |
| 9 | unresolvedInstanceCallPointers | `0x3fbfc10` (sem contador) |
| 10 | unresolvedStaticCallPointers | `0x3fc5078` (sem contador) |
| 11 | interopDataCount | 638 |
| 12 | interopData | `0x4277200` (entradas de 56 B) |
| 13 | windowsRuntimeFactoryCount | 0 |
| 14 | windowsRuntimeFactoryTable | NULL |
| 15 | codeGenModulesCount | 96 |
| 16 | codeGenModules | `0x4276ef8` |

Correções de nomes em relação ao layout antigo (5 pares) que uma primeira
leitura sugeriu: o campo em qword 11/12 é **interopData** (não
customAttribute — `Il2CppInteropData` tem 7 ponteiros, 56 B/entrada); o
count em qword 7 é **unresolvedIndirectCallCount** (não
unresolvedVirtualCallCount); o count em qword 15 é **codeGenModulesCount**.

### Validação dos arrays (todos os ponteiros via relocação)

- reversePInvokeWrappers: 71/71 no LOAD executável, 71/71 com relocação.
- genericMethodPointers: 75682/75683 no LOAD executável + 1 nulo.
- invokerPointers: 16451/16451 no LOAD executável, 16451/16451 com relocação.
- unresolvedVirtualCallPointers: 2108 no LOAD executável + 593 nulos (= 2701).
- genericAdjustorThunks: ponteiros densos de 8 B; máximo índice
  referenciado pela genericMethodTable = 15600 (15601 índices distintos,
  todos resolvendo para ponteiros executáveis).
- interopData: 638 entradas × 56 B; 127 com delegatePInvokeWrapperFunction;
  0 entradas com ponteiro fora de seção executável/dados; 0 entradas
  totalmente nulas.
- windowsRuntimeFactory: count 0, tabela NULL (esperado no Android).

### Reconciliação com o mapa do filho 3 (cross-check)

- `codeGenModulesCount` = 96 = imagens no mapa; 96/96 slots apontam para
  structs de módulo conhecidas; 96 distintos; cada módulo do mapa aparece
  exatamente uma vez no array; conjunto de nomes idêntico ao do mapa.
- A ordem do array NÃO é a ordem das imagens (começa 0, 52, 60, 53, 79,
  26, …) — permutação registrada integralmente em
  `code_registration.json` (`validations.codeGenModules.array_order_image_indices`).
- **Divergências: nenhuma.**

## Unknowns explícitos (por campo)

- `genericAdjustorThunks`: contagem total desconhecida — não há campo de
  contagem no struct (2022.3.70f1); piso de 15601 entradas a partir do
  máximo índice referenciado pela genericMethodTable.
- `unresolvedInstanceCallPointers`: extensão desconhecida — sem contador;
  124 qwords zero seguem o ponteiro, depois dados não relacionados.
- `unresolvedStaticCallPointers`: extensão desconhecida — sem contador;
  padrão esparso nulo/ponteiro-executável observado nas primeiras 64
  entradas (8 executáveis, 56 nulos).
- Back-pointers dos módulos (`Il2CppCodeGenModule` +120/+128,
  metadataRegistration/codeRegistaration): NULL no arquivo nos 96 módulos
  — não corroboram as bases (preenchidos em runtime ou sem uso neste
  build). A identificação repousa na cadeia de relocação + layout do
  header, não nesses campos.

## Limites / não verificado

- Referência de código DIRETA existe (correção do revisor 2, 2026-12-18 —
  ver revisão): um ADRP em `.text` (`0x198c8d8`, `ADRP x0, 0x3f9a000`)
  seguido de `ADD x0, x0, #0x2d0` forma exatamente a base da struct
  (`0x3f9a2d0`); a mesma função carrega MetadataRegistration via GOT
  (`0x41e1638`). A afirmação anterior de "nenhum ADRP mira a página" estava
  errada; a identificação fica mais forte, não mais fraca. Nenhuma
  relocação RELATIVE aponta para a base da struct (verificado pelo revisor 2:
  zero addends iguais a `0x3f9a2d0`).
- Nenhuma escrita no GitHub; nada clonado; o clone parcial em
  `~/workspace/avtrwolrdcraft` não foi tocado.

## Artefatos

- `code_registration.json` — localização, 17 campos com proveniência
  (qword crua + addend da relocação por campo), validações e reconciliação.
- `result.json` — veredito proposto: **accept**.
