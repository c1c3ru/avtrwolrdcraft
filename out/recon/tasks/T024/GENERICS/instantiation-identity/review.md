# Revisão independente — T024/GENERICS/instantiation-identity

**Veredito: accept-partial** (trabalhador propôs accept-partial — mantido, com um defeito
a mais na contagem).
Revisor independente; arquivos do trabalhador só lidos; nada escrito no GitHub.

## Método da revisão

Insumos re-verificados por SHA. Contagens recontadas dos artefatos; ponteiros
re-derivados da tabela `genericMethodPointers` (0x403D3A8) com mapa RELA próprio;
`Il2CppGenericClass +0` re-verificado em amostra; canonização re-computada
(2.195 canônicos, conflitos); 7 joins do t025 re-verificados um a um
(`review/check_c2.py`, `ev_c2.json`).

## Checks

| Check | Resultado |
|---|---|
| Linhas: specs 97.827, gmf 75.923 (0 dup), insts 9.494, classes 13.115 | PASS |
| Aritmética pointer_source: 75.923 + 13.693 + 7.021 + 1.190 = 97.827 | PASS |
| generic_insts: argc 5.834/3.033/262/365; sharing 4.477 ref / 6.694 valor / 3.693 unknown | PASS |
| Canonização: 0 conflitos; 13.693/13.693 alvos canônicos diretos com ponteiro igual | PASS |
| Il2CppGenericClass +0 é ponteiro: 200/200 | PASS |
| gmf vs tabela genericMethodPointers: amostra 500/500 | PASS |
| gmf vs identity (ponteiro direto): 75.923/75.923 | PASS |
| 7 joins t025: 5 method joins (ponteiro + executável) + 2 field joins (nomes em metadata) | PASS |
| unknown_uncanonizable: 7.021/7.021 com arg não-canonizável (169 com VAR# aninhado) | PASS |
| generic_classes: 0 cached_class não-nulo; 0 sem class_inst | PASS |
| Contagem de resolvidos 89.616 (91,6%) | **FAIL — D1** |

## Defeito

**D1 (material, corrigível) — 243 specs contados como resolvidos têm ponteiro null.**

- 241 linhas `direct_row` têm `direct_method_pointer = null`. Confirmado no binário:
  `genericMethodPointers[0] == 0x0`; essas 241 entradas da tabela têm `method_index 0`,
  `invoker_index 0` (ex.: `ArrayPool`1.Rent`, `IJwtDecoder.Decode` — métodos sem
  implementação nativa direta). O null é fiel ao binário, não é erro de leitura.
- 2 linhas `shared_canonical` (specs 96781, 96782) apontam para canônicos 81057/81058,
  eles próprios `direct_row` com ponteiro null.

Números certos: direto não-nulo **75.682** (não 75.923); compartilhado não-nulo **13.691**
(não 13.693); com ponteiro **89.373 (91,35%)** (não 89.616 / 91,6%); sem ponteiro
**8.454 (8,64%)** (não 8.211). Causa: `child2_generics_identity.py` faz
`stats["method_specs_pointer_direct"] = stats["method_specs_with_direct_row"]` —
conta linhas, não ponteiros.

**Fix-up:** contar "resolvido" só com ponteiro não-nulo; reclassificar as 243 specs
como `unknown_null_pointer`; atualizar os três counts em `result.json` e os trechos
de `notes.md`. As linhas dos `.jsonl` **não** precisam mudar (o null já está lá).

## Observações

- O1: a razão original do accept-partial (correção do sharing em runtime) permanece.
- O2: os 241 nulls são entradas genuinamente nulas da tabela de registro.

## Pendente para accept

D1 + razão original do accept-partial (sharing em runtime).
