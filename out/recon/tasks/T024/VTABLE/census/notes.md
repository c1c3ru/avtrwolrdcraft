# T024/VTABLE/census-residue — notas (Onda B)

**Veredito proposto: `accept`.** A deriva de `type_full_name` é corrigível com
evidência nos bytes — e foi corrigida por re-derivação mecânica. Não é
re-execução do censo: o censo não foi re-rodado; só o campo `type` dos três
`.jsonl` foi re-derivado e corrigido. Contagens intactas.

## A deriva, medida de novo (maior que a re-revisão mediu)

A re-revisão C1-D1 mediu a deriva como diferença antes→atual: **1.003
typedefs**. Essa medida é a diferença entre **dois geradores errados**, não o
tamanho do erro. Varredura completa (candidato correto × forma vigente em
todos os 16.859 typedefs, `scripts/drift_full_scan.py`):

- O módulo vigente erra o nome de **5.446/5.446 typedefs aninhados** — todos.
- Dos 1.003 com deriva antes→atual: 382 são top-level (a forma antiga os
  prefixava errado; a atual está certa) e 621 são aninhados (nem antiga nem
  atual estão certas).
- Nos outros **4.808** typedefs aninhados do censo, antiga e atual
  **concordavam no nome errado** (ambas descartavam o prefixo declarante),
  por isso o diff antes→atual não os mostrou.
- A forma antiga está certa em **0/1.003** typedefs com deriva.

## Causa raiz (exata)

`type_full_name` em `t024_common.py` lia `row["declaring_type_index"]` como
índice de typedef (tabela de 16.859), mas o campo é índice no array runtime
`types` (46.980) — a própria docstring de `type_row` diz isso. Consequência:

- índice < 16.859 → lia-se o typedef **errado** como declarante (prefixo
  errado; ex.: `Google.Play.Integrity.StandardIntegrityTokenRequest+AndroidTextureLoader`
  em vez de `PazuCore.AndroidFileManager+AndroidTextureLoader`);
- índice ≥ 16.859 → o prefixo era descartado (aninhado sem declarante; ex.:
  `<>c__DisplayClass1_0` em vez de
  `LevelHorseObstacleItemHandler+<>c__DisplayClass1_0`).

## A correção (re-derivação mecânica)

Nome correto = namespace do tipo mais externo + cadeia declarante com `+` +
nome. A cadeia vem da **tabela nestedTypes** do metadata (via pura, sem ELF),
implementada no módulo corrigido `scripts/t024_common_fixed.py`
(`type_full_name` reescrita; resto do módulo byte-idêntico ao original).
Profundidade: 5.248 com 1 nível, 193 com 2, 5 com 3. Só 10 aninhados têm
namespace próprio não-vazio — todos iguais ao do declarante externo, sem
ambiguidade na regra.

Três vias independentes concordam (todas a partir dos bytes):

| Via | Acordo |
|---|---|
| V1 — `declaring_type_index` decodificado via array `types` (Il2CppType data=typedef p/ CLASS/VALUETYPE; p/ STRING, data=typedef — 0x1909=6409=System.String) | **16.859/16.859** com V2 |
| V2 — tabela nestedTypes (tiling exato: soma nested_type_count = 5.446 = tamanho da tabela) | **16.859/16.859** com V1 |
| V3 — `owner` do filho CLOSURES (censo de reconciliação, outra origem) | 1.143/1.147; as 4 restantes conferem no nível externo e ganham um nível intermediário correto (cadeia de profundidade 2) |

Sanidade em tipos aninhados conhecidos: `System.Collections.Generic.Dictionary`2+Entry`,
`Dictionary`2+KeyCollection+Enumerator`, `System.ArraySegment`1+Enumerator`,
`MiniJSON.Json+Parser+TOKEN` — todos na forma .NET correta.

## Arquivos corrigidos (neste diretório; substituição drop-in dos aplicados da Onda A)

| Arquivo | Linhas | Corrigidas | SHA-256 |
|---|---:|---:|---|
| `vtable_slots.jsonl` | 221.020 | 43.000 | `301f1256…` |
| `vtable_census.jsonl` | 16.114 | 5.429 | `6e999c90…` |
| `interface_offsets.jsonl` | 18.868 | 4.729 | `51e661f1…` |
| `type_name_corrections.jsonl` | 5.446 typedefs | — | `7cf14871…` |

Total: **53.158 linhas** corrigidas, **5.446 typedefs**.

## Verificação (gerador `scripts/apply_type_corrections.py`)

- Contagens re-derivadas dos arquivos corrigidos == `result.json` vivo:
  tipos 16.859, com vtable 16.114 / sem 745; slots 221.020, resolvidos
  219.605 (99,36%), unknown 1.415; interface_offsets 18.868.
- Diff restrito ao campo `type` (todos os demais campos byte-idênticos).
- Nomes corrigidos sem resíduos: 0 com `<Module>`, `<...>`, `?` ou `<>`
  desbalanceado.
- SHAs dos insumos re-verificados pelo gerador: libil2cpp.so `b63661fa…`,
  global-metadata.dat `1ea14cf5…`, metadata_methods.jsonl `7d6a73ce…`.

## Resíduos (nenhum pendente)

- **17 typedefs** com nome corrigido não estão no censo (sem vtable) e não
  aparecem em nenhum artefato; a correção do módulo os cobre em re-gerações
  futuras.
- **2 casos** `System.String+TrimType` / `+ProbabilisticMap`: V1 direto
  retorna None (o `declaring_type_index` aponta para uma entrada STRING do
  array `types`); V2 os resolve e V1 com a regra STRING concorda (data
  0x1909 = 6409 = System.String). Documentado, não pendente — os dois são
  tipos aninhados reais de `System.String` no .NET.
- O módulo compartilhado vigente (`t024-onda-a/work/shared/t024_common.py`)
  **não** foi alterado: a correção vive em `scripts/t024_common_fixed.py`
  neste diretório. Cabe ao coordenador decidir onde o fix entra (o `type`
  corrigido é o que os arquivos do censo passam a carregar).
- Nada escrito no GitHub; nada fora deste diretório foi tocado.
