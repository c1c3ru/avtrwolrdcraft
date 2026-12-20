# Re-revisão independente — Fix-up C1-D1, T024/VTABLE/census

**Veredito adjudicado: accept** (a revisão original era accept-partial; D1 era o
único item pendente e está resolvido).

**Revisor:** RE-revisor independente (não é o autor do fix-up nem da tentativa
original). Julgamento feito pelos **arquivos em disco**, com re-derivação própria
a partir dos bytes — script próprio (`/tmp/rereview_c1d1.py`, não importou
`t024_common.py` nem `child1_vtable.py`; leitor ELF próprio com PHDR + RELA
`R_AARCH64_RELATIVE`, leitor de metadata v31 próprio, decodificador próprio de
`Il2CppType`/`Il2CppGenericClass`). Nada alterado fora dos dois arquivos desta
re-revisão; nada escrito no GitHub; nenhuma branch/PR; nenhuma proposta de fila.

**Insumos re-verificados por SHA:** libil2cpp.so `b63661fa…` (74.680.624 B),
global-metadata.dat `1ea14cf5…` (16.072.324 B), metadata_methods.jsonl
`7d6a73ce…` (120.743 linhas) — todos conferem. Header re-derivado: interfaces
@12323216 (6.404), vtableMethods @12348832 (221.020), interfaceOffsets @13232912
(18.868), typeDefinitions @13383856 (16.859). RELA: 477.256 entradas. Array
runtime `types` @0x410CB80: 46.980/46.980 ponteiros com byte de tipo válido.

## Checks

| Check | Resultado |
|---|---|
| Resíduos `"<Module><...>"` nos três .jsonl | **PASS** — 0 em `interface_offsets.jsonl`, 0 ocorrências em `vtable_census.jsonl` (eram 1.618 linhas / 2.979 ocorrências), 0 em `vtable_slots.jsonl` |
| Resíduos `"<...>"`, `?`, `<>`, `<`/`>` desbalanceados nos nomes de interface | **PASS** — 0 em todos os três arquivos |
| Re-derivação independente de **todas** as 1.618 linhas corrigidas | **PASS** — 1.618/1.618 conferem byte a byte com a decodificação própria a partir dos bytes (RELA-aware); 0 divergências |
| `types[8603]` (exemplo da revisão) | **PASS** — `System.Collections.Generic.IEnumerator`1<System.Object>`, 410 linhas; decodificação própria idêntica |
| Amostras aleatórias (seed 20261219) | **PASS** — 200/200 linhas de `interface_offsets.jsonl` e 200/200 listas `interface_offsets` de `vtable_census.jsonl` re-derivadas, 0 divergências |
| Distribuição das bases corrigidas | **PASS** — idêntica à da revisão original: `IEnumerator`1` 541, `IEquatable`1` 329, `IEnumerable`1` 183, `IComparable`1` 112, `ICollection`1` 66, `INotifyValueChanged`1` 44, `IProperty`1` 40, `IList`1` 36 |
| Contagens | **PASS** — 16.859 tipos; 16.114 com vtable / 745 sem; 221.020 slots; 219.605 resolvidos (**99,36%**); 1.415 desconhecidos; tags {3: 215.759, 6: 3.846, 0: 1.415} recontadas do arquivo |
| Consistência censo × slots | **PASS** — `slots_resolved + slots_unknown == vtable_count` em 16.114/16.114 tipos |
| Escopo do fix-up (`orig-regen` → atual) | **PASS** — `interface_offsets.jsonl`: 1.618 linhas, **só** no campo `interface`; `vtable_census.jsonl`: 1.082 linhas, **só** em `interfaces` (939) e `interface_offsets` (1.082); `vtable_slots.jsonl`: byte-idêntico à re-geração com o gerador original v1.0 (SHA `2153ca40…` nos dois casos) |
| `result.json` antes → depois | **PASS** — só diferem `generator.version` (1.0 → 1.1) e o registro `fixup_c1_d1`; contagens, `slot_value_tags`, `levelitem_revalidation` e `slot_0_3_distribution` idênticos |
| Gerador (`child1_vtable.py` antes → depois) | **PASS** — diff restrito a: bump de versão, novo `decode_type_name` e reescrita do ramo GENERICINST (`gc = elf.pointer(p); tptr = elf.pointer(gc)`; base + args via `class_inst` em `gc+8`). Nada mais mudou |
| Deriva pré-existente de `type` (fora do escopo) | **PASS (resíduo documentado R1, abaixo)** — deriva antes→atual é **idêntica** à deriva antes→`orig-regen` (15.279 / 1.003 / 1.409 linhas nos três arquivos): pré-existente, não causada pelo fix-up |

## Defeito D1 — resolvido

As 1.618 linhas com `"<Module><...>"` foram todas decodificadas corretamente. A
re-derivação independente (decodificador próprio, sem reutilizar código do
trabalhador) confirma cada uma: base via `elf.pointer(gc)` + argumentos via
`class_inst` em `gc+8`, com `argc`/`argv` lidos dos bytes. Nenhum caso de
`class_inst` ausente, recursão ou base desconhecida apareceu — 0 resíduos `?`.

## Resíduo R1 (fora do escopo C1-D1 — documentado, não bloqueia o accept)

A deriva de `type_full_name` em `t024_common.py` (campo `type` nos três .jsonl)
é real e pré-existente: re-gerar com o gerador **original v1.0** reproduz as
mesmas diferenças contra os arquivos de antes (15.279 linhas em
`vtable_slots.jsonl`, 1.003 em `vtable_census.jsonl`, 1.409 em
`interface_offsets.jsonl`; contagens idênticas antes→atual e antes→orig-regen).
Os 15.279 valores atuais de `type` conferem 15.279/15.279 com a minha
implementação independente de `type_full_name` via `declaring_type_index` — os
arquivos atuais são autoconsistentes com o módulo compartilhado vigente.

Natureza da deriva (forma do nome, não identidade): o gerador antigo prefixava
o tipo declarante por outra via, sem namespace (ex.:
`"SelectionEvent+BoundProperty`1"`); o atual usa `declaring_type_index`, que
para esses typedefs não traz o prefixo declarante e devolve namespace sem
aninhamento (ex.: `"SimpleUI.BoundProperty`1"`). Só 3.220/15.279 linhas são
explicáveis por simples queda de prefixo; nas demais, a forma antiga e a nova
carregam prefixos diferentes. A identidade do typedef **não** se perde
(`type_index` intacto em todas as linhas), e nomes de interface, offsets,
slots e contagens não são afetados. As 4 ocorrências `IAllocator` →
`UnityEngine.Audio.AudioPlayableOutput+IAllocator` fazem parte dessa mesma
deriva (presentes também na `orig-regen`). Alinhar o campo `type` (ou o módulo
compartilhado) é decisão fora de C1-D1 — fica como resíduo documentado para o
coordenador, não como defeito deste filho.

## Nota menor (não-defeito)

O relatório do trabalhador cita "40 bases, 906 nomes distintos". A contagem
estrita do fix-up é **39 bases / 905 nomes distintos** nas 1.618 linhas
corrigidas (união dos dois arquivos); 40/906 inclui o rename `IAllocator` da
deriva pré-existente. A alegação material — 1.618/1.618 linhas corrigidas —
está exata e foi re-derivada aqui; a divergência é só de escopo da contagem.

## Veredito final do filho

**accept.** D1 resolvido (1.618/1.618, 0 resíduos materiais); contagens, offsets
e slots intactos e re-verificados; escopo do fix-up exato; deriva pré-existente
documentada como R1, fora do escopo e sem impacto neste veredito. Nada mais
pendente para `accept` neste filho.
