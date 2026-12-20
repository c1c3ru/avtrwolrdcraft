# Revisão independente — T024/VTABLE/census

**Veredito: accept-partial** (trabalhador propôs accept).
Revisor independente; arquivos do trabalhador só lidos, nada alterado; nada escrito no GitHub.

## Método da revisão

Insumos re-verificados por SHA (libil2cpp.so `b63661fa…`, global-metadata.dat `1ea14cf5…`,
metadata_methods.jsonl `7d6a73ce…`, 120.743 linhas). Header, linhas TypeDefinition v31 (88 B),
tabela vtableMethods e decodificação de slots re-derivados com script próprio
(`review/check_c1.py`, `check_c1b.py`, `ev_c1.json`, `ev_c1_iface.json`) — sem importar
código do trabalhador. Segmentos ELF lidos por PHDR próprio; ponteiros com mapa RELA
(R_AARCH64_RELATIVE, 477.256 entradas) construído pelo revisor.

## Checks

| Check | Resultado |
|---|---|
| Header: interfaces @12323216 (6.404), vtableMethods @12348832 (221.020), interfaceOffsets @13232912 (18.868), typeDefinitions @13383856 (16.859) | PASS |
| Tiling: vtable 16.114 intervalos soma 221.020, 0 gaps/overlaps; interfaces 6.404, 0/0; interfaceOffsets 18.868, 0/0 | PASS |
| Contagens: 16.859 tipos, 16.114 com vtable, 745 sem, 221.020 slots; tags {3: 215.759, 6: 3.846, 0: 1.415} | PASS |
| LevelItem (typedef 5880, 103 slots): 96/97/61 exatos, 98 = OnBeforeDestroyDueToItemsCountClamp, 0..3 Equals/Finalize/GetHashCode/ToString | PASS |
| Consistência censo × slots: resolved+unknown == vtable_count em 16.114/16.114; slots contíguos | PASS |
| Unknowns: 1.415/1.415 com raw `0x1`; nenhum mdi fora de faixa; MethodRef specs distintos 3.029 | PASS |
| Distribuição slots 0..3: 0 divergências em 1.361 chaves; totais 16.114 cada | PASS |
| Spot-check raw: 2.000/2.000 vs tabela de metadata | PASS |
| Interfaces: índices/offsets conferem; LevelItem 16/16 | PASS |
| Offsets == vtable_count (282 linhas): interfaces marcadoras sem métodos, valores conferem byte a byte — não-defeito | PASS |
| Nomes de interfaces genéricas instanciadas | **FAIL — D1** |

## Defeito

**D1 (material, corrigível) — 1.618 nomes de interface errados.**
`interface_offsets.jsonl`: 1.618/18.868 linhas (8,6%) com interface `"<Module><...>"`;
`vtable_census.jsonl`: 1.361 ocorrências nas listas `interfaces`. Afeta 1.082 tipos.
Todas as 1.618 são decodificáveis pelo revisor (RELA-aware): `IEnumerator`1` (541),
`IEquatable`1` (329), `IEnumerable`1` (183), `IComparable`1` (112), `ICollection`1` (66),
`INotifyValueChanged`1` (44), `IProperty`1` (40), `IList`1` (36), etc.
Ex.: types[8603] → `System.Collections.Generic.IEnumerator`1<System.Object>`.

Causa raiz — `child1_vtable.py`, `types_array_name`, ramo `typ == 0x15` (GENERICINST):
lê `+0` de `Il2CppGenericClass` com `elf.u32(gc)` como se fosse índice de typedef.
`+0` é um ponteiro (RELA; bytes 0 no arquivo) → `td = 0` → `type_full_name(0) = "<Module>"`.
É exatamente o erro de layout que o filho 2 encontrou e corrigiu (campo `+0` é ponteiro,
não índice). Os 13.404 `Il2CppType` GENERICINST têm `data == 0` nos bytes do arquivo e
ponteiro válido só via RELA.

**Fix-up:** no ramo GENERICINST, usar `tptr = elf.pointer(gc)` e decodificar o `Il2CppType`
em `tptr` (base) + argumentos da instância (`class_inst` em `gc+8`, como em
`decode_il2cpptype` dos filhos 2/3); re-gerar `interface_offsets.jsonl` e
`vtable_census.jsonl`. `result.json` não muda em contagens — slots, tipos e offsets
estão verificados e intactos.

## Observações

- O1: 745 tipos sem vtable não classificados individualmente — dentro do acceptance.
- O2: impacto do bloco não-token por slot não medido — registrado nas notes.

## Pendente para accept

D1 (re-geração dos nomes de interface genérica).
