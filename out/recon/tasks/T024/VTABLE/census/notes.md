# T024/VTABLE/census — notas

**Veredito proposto: accept.** Censo estatico completo das vtables a partir de
metadata v31 + indice de metodos + tabela runtime `types`.

## Metodo (script `child1_vtable.py`, stdlib, implementacao propria)

- Tabelas de metadata: `vtableMethods` (header pos 144, 221.020 entradas u32),
  `interfaces` (pos 136, 6.404), `interfaceOffsets` (pos 152, 18.868 pares).
  Posicoes corrigidas contra `tables_verification.json` (rotulos deslocados a
  partir do par 120 — ver abaixo) e validadas por **tiling exato** (0 gaps, 0
  overlaps) de cada tabela contra os `*_start`/`*_count` dos 16.859 tipos.
- Linha TypeDefinition v31 (88 B): `methodStart`=I9, `propertyStart`=I11,
  `nestedTypesStart`=I12, `interfacesStart`=I13, `vtableStart`=I14,
  `interfaceOffsetsStart`=I15; `method_count`=H16, `vtable_count`=H21.
  `eventStart` nao existe na linha v31 (o layout classico de 92 B perdeu um
  u32); `fieldStart` (I10) nao foi validado aqui.
- Decodificacao de slot: `tag = v >> 29`; tag 3 = MethodDef,
  `mdi = (v & 0x1FFFFFFF) >> 1`; tag 6 = MethodRef,
  `spec = (v & 0x1FFFFFFF) >> 1` -> `methodSpecs[spec]` =
  (methodDef, classInst, methodInst). Nomes via `metadata_methods.jsonl`
  (por mdi).
- Interfaces/interfaceOffsets guardam **indices no array runtime `types`**
  (MetadataRegistration.types, 46.980), nao type-definition indices —
  descoberto empiricamente: os valores 21.973 etc. decodificam via
  `Il2CppType` (data=typedef, type=0x12) para interfaces reais
  (`ILevelEntity`, `IHasPersistentData`, ...). `interfaceOffsets` inclui
  interfaces herdadas (LevelItem: 16 pares para 8 interfaces declaradas —
  8 EventSystem herdadas + 8 PWC proprias).

## Correcao de rotulo encontrada (tables_verification.json)

- Par 120 rotulado `nestedTypes` = na verdade `genericContainers`
  (confirmado por T021 Onda B/G6); as tabelas deslocam um par:
  nestedTypes@128, interfaces@136, vtableMethods@144, interfaceOffsets@152.
  O filho T021/METADATA/tables-verify rotulou `vtableMethods` com 6.404
  entradas (na verdade `interfaces`) — o censo aqui usa a tabela correta
  (221.020 entradas), validada por tiling e pelos 3 slots do LevelItem.

## Resultados

- Tipos: 16.859; com vtable: 16.114; sem vtable: 745.
- Slots: 221.020; resolvidos 219.605 (99,36%) — 215.759 MethodDef +
  3.846 MethodRef (3.029 specs distintos); desconhecidos 1.415 (0,64%),
  todos com valor bruto `0x1` (tag 0, indice 0) = marcador de slot vazio.
  Nenhum slot com tag diferente de 3/6/0; nenhum mdi fora do indice.
- LevelItem re-validado: slots 96/97/61 conferem exatamente com a prova
  herdada; slot 98 = `OnBeforeDestroyDueToItemsCountClamp` (irmao citado no
  doc); slots 0..3 = UnityEngine.Object.Equals / System.Object.Finalize /
  UnityEngine.Object.GetHashCode / UnityEngine.Object.ToString.
- Slots 0..3 (16.114 tipos com vtable_count>=4): Finalize de System.Object
  em 15.965; Equals/GetHashCode/ToString de System.Object em ~8.460 cada;
  overrides UnityEngine.Object em ~3.210 cada; ValueType.ToString em 1.924.
  A ordem Object 0..3 vale para a maioria, com overrides documentados por
  tipo no `vtable_slots.jsonl` (nao presumidos).

## Divergencias / unknowns restantes

- `T024/non_token_block_6390`: o censo nao depende do bloco; o impacto por
  slot nao foi medido (a medicao herdada 9.364/35.831 nao foi re-executada).
- Runtime cross-check pendente: a tabela `Il2CppClass` em runtime nao foi
  localizada (endereco da typeInfo table nao estabelecido); comparar
  `vtable_count`/entradas vivas exige dump ou a rotina de montagem.
- `T024/t022_inventory_incomplete`, `T024/t023_unreconciled`: deps do pai,
  fora deste filho.
- 745 tipos sem vtable nao tiveram os slots examinados (nao existem);
  interfaces sem implementacao e tipos abstratos estao nesse conjunto —
  nao classificados individualmente aqui.

## Artefatos

- `vtable_census.jsonl` (16.114 linhas, 1 por tipo com vtable)
- `vtable_slots.jsonl` (221.020 linhas, 1 por slot)
- `interface_offsets.jsonl` (18.868 linhas, 1 por par interface/offset)
- `result.json`, `notes.md` (este arquivo), `child1_vtable.py`

## Fix-up C1-D1 (2026-12-19, autorizado por Cicero 19:33) — D1 resolvido

**Defeito:** 1.618/18.868 linhas de `interface_offsets.jsonl` (8,6%) com interface
`"<Module><...>"`; 1.361 ocorrencias nas listas `interfaces` de `vtable_census.jsonl`
(2.979 ocorrencias no total, somando as duas listas). Causa: o ramo GENERICINST
(`typ == 0x15`) de `types_array_name` em `child1_vtable.py` lia `+0` de
`Il2CppGenericClass` com `elf.u32(gc)` como indice de typedef; `+0` e um ponteiro
(RELA; bytes 0 no arquivo) — `td = 0` — `"<Module>"`.

**Correcao (gerador `vtable-census-1.0` -> `vtable-census-1.1`):** ramo GENERICINST
reescrito — `gc = elf.pointer(p)`, `tptr = elf.pointer(gc)`, base decodificada via
novo `decode_type_name(tptr)` e argumentos da instancia via `class_inst` em `gc+8`
(`argc` + `argv`, cada argumento decodificado recursivamente). `decode_type_name`
e o `decode_il2cpptype` do filho T024/GENERICS/instantiation-identity, restrito a
nomes. Nada mais no gerador mudou; `t024_common.py` nao foi tocado.

**Resultado da re-geracao (contagens intactas):** tipos 16.859, com vtable 16.114,
sem vtable 745; slots 221.020, resolvidos 219.605 (99,36%), desconhecidos 1.415;
tags {3: 215.759, 6: 3.846, 0: 1.415}; LevelItem re-validado (all_match).
- `interface_offsets.jsonl`: 1618/1.618 linhas corrigidas; restantes
  `"<Module><...>"`: 0; restantes `"<...>"`: 0; residuos `?`/`<>`: 0.
- `vtable_census.jsonl`: 1082 linhas corrigidas (os 1.082 tipos afetados);
  restantes `"<Module><...>"`: 0; restantes `"<...>"`: 0; residuos: 0.
- `vtable_slots.jsonl`: 0 linhas alteradas pelo fix-up (byte-identico a re-geracao
  com o gerador original v1.0).
- Exemplo conferido: `types[8603]` -> `System.Collections.Generic.IEnumerator`1<System.Object>`
  (era `"<Module><...>"`). Bases mais frequentes corrigidas: IEnumerator`1 (541),
  IEquatable`1 (329), IEnumerable`1 (183), IComparable`1 (112), ICollection`1 (66),
  INotifyValueChanged`1 (44), IProperty`1 (40), IList`1 (36) — identicas a
  distribuicao da revisao independente.

**Residuos:** nenhum nome de interface generica instanciada resta indecodificavel.
0 ocorrencias de `"<Module><...>"`, `"<...>"`, `?` ou `<>` nos nomes de interface
dos dois arquivos.

**Deriva pre-existente (fora do escopo C1-D1, nao causada pelo fix-up):** re-gerar
com o gerador ORIGINAL v1.0 reproduz as mesmas diferencas de campo `type` contra
os arquivos de antes — 15279 linhas em `vtable_slots.jsonl`, 1003
em `vtable_census.jsonl`, 1409 em `interface_offsets.jsonl` (nomes de
tipos aninhados: `type_full_name` em `t024_common.py` mudou desde a geracao
original e hoje usa `declaring_type_index`). Efeito colateral visivel: 4 nomes
`IAllocator` passam a `UnityEngine.Audio.AudioPlayableOutput+IAllocator` (nome
completo, correto). `result.json` antes == re-geracao original v1.0 (contagens
identicas); contra o fix-up, so muda `generator.version` (1.0 -> 1.1) + o registro
`fixup_c1_d1`. Detalhe e provas em `fixups/C1-D1/fixup-report.md`.
