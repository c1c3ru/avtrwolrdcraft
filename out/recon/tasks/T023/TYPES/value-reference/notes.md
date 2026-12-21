# T023/TYPES/value-reference — notes

**Veredito proposto: accept.**

## Contagens finais

- Tipos declarados nos .cs: **16.859** (16.449 chaves (nome, aridade) distintas).
- **Value: 3.428. Reference: 13.021. Mixed: 1.** Convenção do bucket do mixed: a chave mixed é contada no bucket **value** — value 3.428 = 3.427 puros + 1 mixed; reference 13.021 = 13.021 puros.
- Declarações por kind: class 12.642; enum 1.414; struct 2.152; interface 651.
- Typedefs classificados: 16.855. Typedefs unknown: **4** (2 com campos, 2 com zero campos).
- `cs_no_td` = 0 (nenhum tipo .cs sem typedef correspondente).

## Regra de classificação

- Pela declaração .cs do DiffableCs: struct / enum / record struct = value; class / interface / record / delegate = reference.
- **Nunca por nome.** Mesmo nome base com aridades diferentes são tipos distintos (ex.: `KeyValuePair` classe estática aridade 0 vs struct genérico aridade 2).
- Aridade ≥ 10 deturpada pelo Cpp2IL (`Action`10.cs` declara `Action0`) corrigida pelo nome do arquivo.

## Mixed = 1 (não é conflito real)

`Unity.Collections.LowLevel.Unsafe.BurstLike.SharedStatic`, aridade 0, assembly UnityEngine.CoreModule — `class` em `BurstLike.cs:7` e `struct` em `BurstLike.cs:15` no mesmo arquivo. O struct é genérico (`SharedStatic<T>`) mas declarado sem `<T>` (homônimo genérico; ver unknowns). Documentado, não é conflito de classificação.

**Convenção do bucket:** a chave mixed é contada no bucket **value**: value 3.428 = 3.427 puros + 1 mixed; reference 13.021 = 13.021 puros (3.427 + 13.021 + 1 = 16.449 chaves distintas).

## Unknowns (4 typedefs)

Mesma causa raiz nos 4: homônimo genérico cujo .cs declara o tipo sem a lista `<T>` (Cpp2IL omite-a quando há homônimo não-genérico no mesmo escopo); só o typedef não-genérico casa:

| tdi | tipo | aridade | imagem | campos |
|---|---|---|---|---|
| 8719 | `UnityEngine.UIElements.StylePropertyAnimationSystem.Values` | 1 | UnityEngine.UIElementsModule.dll | 5 |
| 11468 | `Unity.Collections.LowLevel.Unsafe.BurstLike.SharedStatic` | 1 | UnityEngine.CoreModule.dll | 1 |
| 14838 | `UnityEngine.ResourceManagement.Util.BinaryStorageBuffer.ISerializationAdapter` | 1 | Unity.ResourceManager.dll | 0 |
| 16110 | `Unity.Properties.TypeUtility.ITypeConstructor` | 1 | UnityEngine.PropertiesModule.dll | 0 |

Lista completa no result.json (`unknown_typedefs_sample`, 4 entradas — a amostra contém todos).

## Método

- Mesma passada do dicionário (`_t023a_scripts/extract_all.py` + `cs_parse.py`): 11.413 arquivos .cs, blob SHA-1 verificado contra o manifesto (HEAD `80f4ba81c1c6aa46b29861dca661a83d5e09a243`).
- Match typedef↔.cs por nome normalizado (namespace + cadeia de declarantes + nome base, aridade), tier 1 exato + tier 2 (nome único na metadata). Declarantes resolvidos pelo inverso de `byval_type_index`.
- Chaves duplicadas (nome, aridade): 96 chaves / 502 typedefs (maioria `<Module>` e `<PrivateImplementationDetails>`, um por imagem) — atribuídos por imagem via tabela images.

## Artefatos

- `result.json` — classificação, reconciliação, unknowns com motivo, declarações por kind.
- Intermediário: `_t023a_intermediate/types.jsonl` (por tipo: aridade, match, kind, value/reference).
- Scripts: `_t023a_scripts/cs_parse.py`, `_t023a_scripts/extract_all.py`, `_t023a_scripts/meta_offsets.py`.
