# T024/GENERICS/instantiation-identity — notas

**Veredito proposto: accept-partial.** Identidade estatica completa das
tabelas localizadas; ponteiros resolvidos para 89.373/97.827 specs (91,35%);
8.454 ficam sem ponteiro; a correcao do compartilhamento em
runtime segue desconhecida (sem observacao em runtime).

**Fix-up C2-D1 (2026-12-19, gerador v1.1):** 243 specs contados como
resolvidos tinham ponteiro null — 241 `direct_row` com
`direct_method_pointer = null` (`genericMethodPointers[0] == 0x0`, unica
entrada nula da tabela de 75.683) e 2 `shared_canonical` (specs 96781,
96782) cujos canonicos 81057/81058 sao eles proprios `direct_row` null.
Reclassificados como `pointer_source = "unknown_null_pointer"`; os
ponteiros continuam null (fieis ao binario). Contagens corrigidas:
direto nao-nulo 75.682, compartilhado nao-nulo 13.691, sem ponteiro 8.454.

## Metodo (script `child2_generics_identity.py`, stdlib, implementacao propria)

- Tabelas re-validadas por contagem + SHA-256 contra
  `t025_generic_bindings_investigation.json` (10/10 conferem).
- `methodSpecs` (97.827): (methodDef, classInst, methodInst) ->
  nome do metodo via `metadata_methods.jsonl`; instancias via
  `genericInsts` (9.494): argv de `Il2CppType` decodificados (16 B:
  data + type em +10).
- `generic_method_functions` (75.923): (spec, methodIndex, invokerIndex,
  adjustorThunkIndex) -> ponteiro nativo via
  `genericMethodPointers[methodIndex]`. 0 specs duplicados.
- `genericClasses` (13.115): ponteiros para `Il2CppGenericClass`.
- Canonizacao (generic sharing estatico): tipos por referencia -> 
  `System.Object`; tipos por valor mantidos com chave estrutural recursiva;
  VAR/MVAR/PTR/BYREF/FNPTR -> nao canonizavel (unknown).

## Duas correcoes encontradas durante a execucao (divergencias reais)

1. **`Il2CppGenericClass` v31: o campo +0 e um ponteiro, nao um indice.**
   O layout classico (`typeDefinitionIndex: u32` em +0) le 0 e produz
   `"<Module>"` como base. Evidencia: o campo +0 tem relocacao
   R_AARCH64_RELATIVE (ponteiro) para um `Il2CppType` da definicao
   generica (ex.: `LRUCache`2+Key`, valuetype); +8 = class_inst,
   +16 = method_inst, +24 = cached_class (null no arquivo). Com o layout
   errado, tipos-valor genericos aninhados (ex.: `LRUCache+Key<uint,object>`)
   eram classificados como referencia e colidiam canonicamente.
2. **Chave canonica de tipos-valor precisa do typedef, nao so do nome.**
   A primeira versao usava `("val", None, name)` (o registro de instancia
   nao carregava o typedef) e colidia tipos distintos de mesmo nome curto
   (duas `IndexEvent` diferentes). Corrigido: chave `("val", typedef, nome)`
   recursiva; conflitos 15.077 -> 482 -> **0**.

## Resultados

- methodSpecs: 97.827. Ponteiro direto nao-nulo (linha propria): 75.682
  (241 linhas `direct_row` tem ponteiro null — ver fix-up C2-D1 abaixo).
  Ponteiro canonico compartilhado nao-nulo: 13.691 (2 linhas
  `shared_canonical`, specs 96781/96782, apontam para canonicos 81057/81058
  de ponteiro null). Sem ponteiro: 8.454 — 7.021 por argumentos nao
  canonizaveis (VAR/MVAR/PTR/BYREF/FNPTR), 1.190 sem instancia registrada
  e 243 com ponteiro null (`unknown_null_pointer`).
- genericInsts: 9.494 (argc 1: 5.834; 2: 3.033; 3: 262; 4+: 365).
  Argumentos: 4.477 referencia, 6.694 valor, 3.693 sharing desconhecido.
- genericClasses: 13.115, todas com class_inst; **nenhuma com
  cached_class** (ponteiros null no arquivo — preenchidos em runtime,
  como os back-pointers dos modulos).
- generic_method_functions: 75.923 linhas, 75.923 specs distintos.
- **Conflitos de canonizacao: 0** — a hipotese de compartilhamento
  (referencia -> Object) e consistente com todas as 75.923 linhas.
- Os 7 joins provados do t025 conferem 7/7, incluindo os alvos
  `0x2b5a3bc`/`0x2b5b5a0`/`0x2b5aab0` (HashSet) e `0x28f3898`/`0x28f9eec`
  (Dictionary.Clear), com as specs canonicas 31746/31753/31759 e
  15142/15252.

## Unknowns restantes

- `T024/generic_sharing_correctness_unknown`: 0 conflitos e evidencia
  forte, nao prova de runtime; metodos que usam o tipo exato
  (`typeof(T)`, casts) podem nao compartilhar — nao distinguivel aqui.
- 8.454 specs sem ponteiro (ver acima): unknown explicito por spec.
- **Fix-up C2-D1 aplicado (2026-12-19):** defeito D1 da revisao
  independente (grupo A) — 243 specs com ponteiro null contados como
  resolvidos. Causa: o gerador v1.0 fazia
  `stats["method_specs_pointer_direct"] = stats["method_specs_with_direct_row"]`
  (contava linhas, nao ponteiros). Correcao no gerador v1.1: "resolvido"
  so com ponteiro nao-nulo; as 243 specs viraram
  `pointer_source = "unknown_null_pointer"` em `method_specs_identity.jsonl`
  (241 `direct_row` + specs 96781/96782). Verificacao: total 97.827
  inalterado; `unknown_null_pointer` = 243; resolvidos = 89.373 (91,35%);
  sem ponteiro = 8.454; 0 inconsistencias de classificacao; ponteiros
  diretos conferem com `generic_method_functions.jsonl` em 75.923/75.923.
  `generic_classes.jsonl`, `generic_insts.jsonl` e
  `generic_method_functions.jsonl` re-gerados byte-identicos (nao afetados).
  Conflitos de canonizacao seguem 0; 7 joins provados seguem 7/7.
  Relatorio: `fixups/C2-D1/fixup-report.md`.
- `T024/non_token_block_6390`: nenhum `Il2CppType` decodificado caiu no
  bloco de forma identificavel; se houver, esta entre os unknown.
- `T024/rgctx_not_inventoried`: filho 3 (invokers-rgctx).
- `T024/runtime_validation_absent`, `T024/t022_inventory_incomplete`,
  `T024/t023_unreconciled`: fora deste filho.

## Artefatos

- `method_specs_identity.jsonl` (97.827 linhas)
- `generic_insts.jsonl` (9.494), `generic_classes.jsonl` (13.115),
  `generic_method_functions.jsonl` (75.923)
- `result.json`, `notes.md` (este arquivo), `child2_generics_identity.py`
