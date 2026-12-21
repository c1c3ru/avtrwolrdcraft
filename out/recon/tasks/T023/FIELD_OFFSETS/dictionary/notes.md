# T023/FIELD_OFFSETS/dictionary — notes

**Veredito proposto: accept.**

## Contagens finais

- Arquivos DiffableCs parseados: **11.413** (0 missing; todos com blob SHA-1 verificado contra o manifesto, HEAD pinado `80f4ba81c1c6aa46b29861dca661a83d5e09a243`).
- Entradas de field offset: **72.682** linhas em `field_offsets.jsonl` (46.294.803 B).
- Tipos declarados nos .cs: **16.859** (16.449 chaves (nome, aridade) distintas).
- Por kind: instance 42.159; static-block 6.366; thread-static-block 21; const-placeholder 22.446; instance-zero-placeholder 1.687; unknown-sentinel 3.
- Por status: real 42.159; static-block 6.366; thread-static-block 21; unknown 24.136.
- `field_like_no_offset` = 0 (toda declaração de campo tem comentário de offset). `fields_no_type` = 0. `cs_no_td` = 0.

## Reconciliação com o manifesto (acceptance)

- Manifesto: 11.413 arquivos, 19.377.262 B, Assembly-CSharp 4.197 — todos conferem (bytes lidos verificados: 19.377.262).
- "12.357 entradas" da acceptance são entradas da árvore git (blobs + subdiretórios), não linhas `//Field offset:`. Medido em `out_tree.json`: **12.358** (11.413 blobs + 944 subárvores = 12.357; + a entrada DiffableCs = 12.358). Delta de 1 entrada registrado no result.json, não ajustado em silêncio.
- Total de linhas `//Field offset:` medido: 72.682 (a acceptance não fixa esse número).

## Regra de offset 0x0 (e sentinelas)

- const → placeholder unknown (sem armazenamento).
- static (não-const) → offset real do bloco static_fields, nunca de instância.
- static com bit 31 setado (0x80000000+, 21 entradas) → `[ThreadStatic]`: offset real relativo ao bloco thread-static.
- 0xFFFFFFFF (3 entradas) → unknown-sentinel: offset não resolvido (-1) no Cpp2IL e na tabela de metadata.
- instância ≠ 0 → real.
- instância == 0 → real só se for o PRIMEIRO campo de instância de um struct; instância == 0 em classe → placeholder unknown (cabeçalho de objeto ocupa 0x10); instância == 0 após o primeiro campo de struct → unknown (ex.: `FixedArray3<T>` Item1/Item2 — offsets dependem de T, Cpp2IL emite 0x0).
- Constantes string multilinha (3 entradas, flag `multiline_decl`): o comentário de offset fica na última linha do valor; o nome é resolvido na linha de abertura (ex.: `UgsUninitializedMessage`, `CarriageReturnLineFeed`, `CrLf`).

## Cobertura dos 16.859 typeDefs

- Com declaração .cs: **16.855**. Sem declaração: **4** (todos homônimos genéricos — o .cs declara o tipo sem a lista `<T>` porque há homônimo não-genérico no mesmo escopo; só o typedef não-genérico casa):
  - tdi 8719 `UnityEngine.UIElements.StylePropertyAnimationSystem.Values` (5 campos);
  - tdi 11468 `Unity.Collections.LowLevel.Unsafe.BurstLike.SharedStatic` (1 campo);
  - tdi 14838 `UnityEngine.ResourceManagement.Util.BinaryStorageBuffer.ISerializationAdapter` (0 campos);
  - tdi 16110 `Unity.Properties.TypeUtility.ITypeConstructor` (0 campos).
- Sem nenhuma entrada de offset: **5.508** (1.467 com campos, 4.041 com zero campos). Dos 1.467 com campos, 1.414 são enums (membros listados no .cs sem `//Field offset:`; o field_count da metadata inclui `value__` + membros). Restam ~53 de outra natureza.
- Chaves duplicadas (nome, aridade): 96 chaves / 502 typedefs — maioria `<Module>` e `<PrivateImplementationDetails>` (um por imagem). Atribuídos por imagem via tabela images (linhas de 40 B; particiona [0, 16859)).

## Verificação cruzada com a tabela de metadata

Tabela `MetadataRegistration.fieldOffsets` re-lida entrada a entrada (`_t023a_scripts/verify_dict_vs_metadata.py`, 87.759 offsets lidos):

- 64.820 concordam exatamente; 7.856 concordam com base +0x10; **0 divergências**.
- Structs: a tabela soma o cabeçalho de objeto (0x10); o Cpp2IL reporta o offset relativo ao início do valor. É diferença de base, não de layout — e confirma a regra do primeiro campo de struct em 0x0 real (tabela: 0x10).
- Offsets 0x80000000+ e 0xFFFFFFFF comparados como u32 (a tabela os armazena como int32 com sinal).
- 6 entradas sem campo correspondente na metadata — todas explicadas pelo mesmo homônimo genérico: 5 campos de `Values` (tdi 8719, o genérico) e `_buffer` de `SharedStatic` (tdi 11468, o struct genérico); o .cs atribui esses campos à chave de aridade 0.

## Método

- Parser próprio (`_t023a_scripts/cs_parse.py`): declarações de tipo por regex + pilha de chaves (Allman); campos por `//Field offset: 0x...`. Nomes gerados (`<>c`, `<>c__DisplayClass30_0`, `<Init>d__67`, `<<LoadCloudSprites>g__DefaultIndices|0>d`, `<>9`, `<>4__this`, nomes com `$`) capturados como token inteiro.
- Match typedef↔.cs por nome normalizado (namespace + cadeia de declarantes + nome base, aridade). Tier 1: (nome, aridade) exato. Tier 2: nome único na metadata (Cpp2IL omite `<T>` em state machines/display classes de métodos genéricos, ex.: `<CastIterator>d__99`). Aridade ≥ 10 deturpada pelo Cpp2IL corrigida pelo nome do arquivo (`Action`10.cs` declara `Action0`). Aliases C# minúsculos normalizados só para o match (`string`→`String`); os artefatos guardam o nome verbatim do .cs.
- Declarantes resolvidos pelo inverso de `byval_type_index` (o `declaring_type_index` é índice no array runtime `types`, não em typeDefs).

## Armadilhas confirmadas

- Rótulos do header de tabelas de metadata deslocados: o par 10 rotulado `fields` é parameters (120.178 × 12 B) e fields é o par 11 (87.759 × 12 B). Confirmado por tokens (0x04 = Field, 0x08 = Param) e por leitura: par 10 devolve nomes de parâmetros (`chars`, `index`, `count`, `buffer`); par 11 devolve os campos.
- `fieldOffsets` é array de PONTEIROS (um por typeDefinition), não array int32 direto; o array int32 de cada tipo é lido via RELA. Localizada pelo padrão `qword 16859 | ptr | qword 16859` em `.data.rel.ro`: vaddr 0x4235148. Segmentos: texto 0x4000, dados 0xc000 (via PT_LOAD).

## Artefatos

- `field_offsets.jsonl` — uma entrada por campo: `type`, `field`, `decl`, `modifiers`, `offset_hex/dec`, `offset_kind`, `offset_status`, `offset_note`, `multiline_decl`, `type_match_name`, `type_arity`, `cs_path`, `cs_line`, `blob_sha1`, `assembly`.
- `result.json` — contagens, reconciliação, cobertura, regra 0x0, cross-check.
- Scripts: `_t023a_scripts/cs_parse.py`, `_t023a_scripts/extract_all.py`, `_t023a_scripts/meta_offsets.py`, `_t023a_scripts/verify_dict_vs_metadata.py`.
