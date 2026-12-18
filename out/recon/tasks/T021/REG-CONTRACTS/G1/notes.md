# G1 — notas (T021/REG-CONTRACTS/G1, Onda B)

Veredito proposto: **accept**. Divergências: **0**. Todos os endereços abaixo saíram
dos scripts em `work/G1/` (nunca escritos à mão); os valores foram lidos de
`libil2cpp.so` / `global-metadata.dat` via ELF + relocações `R_AARCH64_RELATIVE`.

## Insumos (SHAs re-conferidos pelo script)

- `libil2cpp.so` — `b63661fa…`, 74.680.624 B
- `global-metadata.dat` — `1ea14cf5…`, 16.072.324 B, magic `0xfab11baf`, versão 31
- `metadata_methods.jsonl` — `7d6a73ce…`, 120.743 linhas
- `assembly_csharp_methods.jsonl` — `30dbb43d…`, 36.421 linhas
- Mapa, code-registration, metadata-registration e tables-verification da Onda A
  (lidos como referência; nada foi re-escrito no GitHub).

## 1. Contrato do módulo (layout v31, 17 qwords = 136 bytes)

O layout "clássico" (pares count/ptr, 104 bytes) **não** vale para este build: o
campo em +40 tem relocação (é ponteiro) e nenhum qword do struct vale 6305.
O layout correto é o versionado de Cpp2IL
(`Il2CppCodeGenModule.cs`, v31), confirmado por âncoras independentes:

- +40 `invokerIndices` → `0xbf1594`: array de 36.421 u32 que termina
  **exatamente** em `0xc14ea8` (= `pRgctxRanges`); todos os valores < 16.451
  ou zero — ver §3.
- +120/+128 `metadataRegistration`/`codeRegistration` NULL no arquivo, igual ao
  registrado pelo filho de registrations.
- +24/+32 `adjustorThunkCount`/`adjustorThunks` = 177 / `0x42c7488`.

Struct em `0x3fccf10` (`.data.rel.ro`, file offset `0x3fc4f10`, delta `0x8000`):

| campo | offset | valor resolvido | checagem |
|---|---|---|---|
| `moduleName` | +0 | `0xb45802` → `"Assembly-CSharp.dll"` | nome e vaddr conferem com o mapa |
| `methodPointerCount` | +8 | 36.421 | = mapa, = soma dos `method_count` dos tipos |
| `methodPointers` | +16 | `0x4280260` | = `method_pointers_vaddr` do mapa |
| `adjustorThunkCount` / `adjustorThunks` | +24/+32 | 177 / `0x42c7488` | 177 entradas de 16 B `{token MethodDef 0x06…, 0, ptr}`; tokens ordenados, distintos, todos com ptr relocado p/ segmento exec |
| `invokerIndices` | +40 | `0xbf1594` | 36.421 u32, adjacente a `pRgctxRanges` |
| `reversePInvokeWrapperCount` / `Indices` | +48/+56 | 0 / NULL | coerente (count 0) |
| `rgctxRangesCount` / `pRgctxRanges` | +64/+72 | 111 / `0xc14ea8` | 111 entradas de 12 B; 1º u32 sempre token TypeDef (`0x02…`) ou MethodDef (`0x06…`) |
| `rgctxsCount` / `rgctxs` | +80/+88 | 582 / `0x3fcaab0` | 582 entradas de 16 B dentro de `.data.rel.ro` |
| `debuggerMetadata` / `moduleInitializer` / `staticConstructorTypeIndices` | +96/+104/+112 | NULL | observado, sem divergência |
| `metadataRegistration` / `codeRegistration` | +120/+128 | NULL | NULL no arquivo (runtime ou não usado) |

**Tipos — ponto de atenção documentado, não divergência:** o layout v31 **não tem**
campo `typeDefinitions`/`typeDefinitionsCount` (era do layout antigo, pré-v27).
A contagem foi verificada pelo lado do metadata: linha de imagem
`type_start` 0 / `type_count` 6.305; 6.305 linhas na tabela de tipos; soma dos
`method_count` = 36.421; ranges de métodos contíguos cobrindo `[0, 36421)` sem
gaps (5.848 tipos com métodos, 457 com zero). `first_method_index` = 0.

## 2. Slot em `codeGenModules`

Array em `0x4276ef8`, 96 slots (CodeRegistration `0x3f9a2d0`): exatamente **um**
slot aponta para o módulo — **slot 0** — e 0 == `image_index`. Os 96 slots são
distintos e o conjunto é idêntico ao dos 96 `module_vaddr` do mapa.

## 3. Verificação por item (36.421 / 36.421 OK, 0 falhas)

Para cada entrada: token, nome, `declaring_type` (nome completo
namespace+nome), `parameter_count`, `flags`/`iflags`/`slot`/`genericContainerIndex`
re-derivados da linha de método (`<7I4H`, 36 B) e conferidos contra
`metadata_methods.jsonl` **e** `assembly_csharp_methods.jsonl`; ponteiro
`methodPointers[method_definition_index - first_method_index]` lido via
relocação e comparado ao `vaddr`; `file_offset` re-derivado pelo mapa ELF
(LOAD exec, delta `0x4000` verificado **por entrada**); `first_16_bytes`
conferidos contra o arquivo.

- Com ponteiro: 35.831; sem ponteiro: 590; vaddrs não-nulos únicos: 35.831.
- Regra do índice local (`mdi - first_method_index`) **confirmada**, não assumida:
  35.831/35.831 ponteiros batem e 590/590 slots nulos batem.
- Cross-check independente: `invokerIndices[local] == 0` em **exatamente** as 590
  entradas sem ponteiro — o conjunto é idêntico ao dos slots nulos (e nenhum
  método com ponteiro tem índice 0; não há sentinel `0xffffffff`).

## 4. Classificação das 590 entradas sem ponteiro (0 sem explicação)

| categoria primária | n | critério |
|---|---|---|
| `abstract_or_interface_method` | 370 | `flags & 0x400` (ex. `IMovementCtrl`) |
| `has_generic_instantiations` | 114 | na `genericMethodTable` (`0xd34124`, 75.923 entradas, ordenada, sem erro de range); `genericMethodPointers[idx]` e `invokerPointers[idx]` não-nulos conferidos |
| `generic_method_definition` | 89 | `genericContainerIndex != -1` na linha de método |
| `runtime_impl_no_il_body` | 4 | `iflags & 0x3 == 3` (ex. métodos de `TryLoadDelegate`1`) |
| `method_of_generic_type_without_codegen` | 13 | tipo declarante genérico (`genericContainerIndex` do tipo válido) sem codegen compartilhado — ver abaixo |
| `UNEXPLAINED` | 0 | — |

Os 13 (`MultiKeyDictionary`3` 3×; `<Enumerate>d__10` 2×; `FixedArray3`1.Enumerate`
1×; `UnitySingleton`1` 4×; `<>c__DisplayClass80_0`1` 3×): **nenhum** método dos 5
tipos declarantes tem ponteiro no módulo (`with_pointer` 0 em todos). Os tipos
têm instanciações parciais via `genericMethodTable` (6/8, 8/9 e 3/7 métodos) ou
nenhuma (3/3 e 3/3) — ou seja, o código só existe como instanciação genérica em
`genericMethodPointers` (`0x403d3a8`, 75.683) ou não existe; não há versão
compartilhada no módulo. `invoker_index` 0 nas 13. Nenhum é `pinvoke`, `abstract`
ou `runtime`.

## 5. Campos não identificados (observação, não divergência)

- Linha de método, campo I3: `0x08000000 | pequeno` (36.410/36.421 exatamente
  `0x08000000`; resto com low bits 0x151a–0x474a); campo I4: -1 em 21.551,
  resto pequeno não-negativo (compatível com `customAttributeIndex`, não provado).
  Não usados pelo contrato.
- Linha de tipo, campos I2/I5: I2 == I5 em 5.963/6.305; I5 = 22702 compartilhado
  por 339 enums (compatível com `elementTypeIndex` do tipo subjacente, não
  provado). I6 = `genericContainerIndex` do tipo (provado pelo split
  genérico/não-genérico). I7 = `0x100000 | pequeno` (codificação não identificada).
  `bitfield` (idx 24): 0xc00 (5.400), 0xc08 (421), 0xc13 (342), 0xc01 (118),
  0xc11 (11), 0xc04 (5), 0x1051 (8) — não separa interface de classe
  (`IMovementCtrl` e `BoneInfo` têm ambos 0xc00); a classificação usa o flag
  `abstract` do método, não o bitfield.
- Linha de imagem, campos 8/9: par (start, count) cumulativo provado
  (`f8[k+1] == f8[k] + f9[k]`, total 43.442; imagem 0: start 0, count 16.394);
  tabela-alvo não identificada (candidato: custom attributes v29+; não provado).
  Não afeta o contrato (campos usados: nome, `type_start`, `type_count`).
- `declaring_type` do jsonl é o nome com namespace, sem qualificação pelo tipo
  externo (ex. `<Enumerate>d__10` aparece sem prefixo); 0 divergências com
  `namespace + "." + nome`. O tipo `<Enumerate>d__10` (230) não consta como
  nested de nenhum tipo na tabela `nestedTypes` (o único nested de
  `FixedArray3`1` é `<>c`, 4589) — registrado, sem impacto.

## Artefatos (`~/workspace/avtrwolrdcraft-t026/t021-onda-b/work/G1/`)

- `result.json` — agregados e veredito.
- `module_contracts.json` — contrato completo do módulo (17 campos).
- `divergences.json` — `[]` (vazia).
- `null_pointer_classification.json` — as 590 entradas classificadas, uma por uma.
- `verify_g1.py` — script principal (re-derivação); `explore*.py` — explorações
  que fixaram o layout v31 e a classificação; `verify_g1.log` — saída da rodada.
