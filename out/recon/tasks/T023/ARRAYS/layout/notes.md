# T023/ARRAYS/layout — notes

## Veredito proposto: accept-partial

Contrato de layout SZARRAY estabelecido com corroboração em assembly para
length (+0x18), início dos dados (+0x20) e stride 8 para elementos
reference. Bounds (+0x10) só no espelho Cpp2IL; stride de value types não
medido; FixedArray3<T> segue unknown. Nada marcado done (revisão vem depois).

## Método

1. Downloads frescos via `raw.githubusercontent.com` (sequencial, 1 s de pausa):
   - `out/cpp2il/DiffableCs/mscorlib/System/Array.cs` (15.717 B)
   - `out/cpp2il/DiffableCs/Assembly-CSharp/Poly2Tri/Utility/FixedArray3`1.cs`
     (2.122 B; o nome tem backtick — o caminho exato veio da enumeração da
     árvore `out/` via API git/trees, não assumido).
2. Leitura do metadata local (SHA verificado): tabela `fields`, stride 12,
   token em +8. `fieldStart`/`fieldCount` do registro TypeDefinition
   (88 bytes) foram re-derivados por casamento de nomes/tokens
   (Delegate 13 campos, MulticastDelegate 1, String 7, FixedArray3 3) e
   não copiados de nenhuma ferramenta: `fieldStart = row[8]`,
   `fieldCount = row[18]` (H[2]).
3. Desassembly Capstone (venv `.venv-capstone`, capstone 5.0.7) da extensão
   de `DestroyCurrentItems` (T025/HANDLER/000032a8, 0x1e64abc, 208 bytes),
   com file offsets via delta 0x4000 re-medida do segmento executável.
4. `recon_static_array.py` lido, não executado: ele exige
   `assembly_csharp_methods.jsonl`, ausente do repo (D7 da reconciliação)
   e dos insumos locais.

## Provas

### SZARRAY — `Array.cs`, classe aninhada `RawData` (espelho Cpp2IL)

```
public IntPtr Bounds; //Field offset: 0x10
public IntPtr Count;  //Field offset: 0x18
public byte Data;     //Field offset: 0x20
```

`System.Array` em si não declara campos de instância no DiffableCs nem no
metadata (0 campos, typeIndex 6631) — o header SZARRAY é nativo, e o
`RawData` é o espelho Cpp2IL desse header. `klass` (+0x00) e `monitor`
(+0x08) são o cabeçalho `Il2CppObject`, inferidos da estrutura (todo campo
de instância Cpp2IL começa em 0x10); não foram observados como loads.

### SZARRAY — assembly, `DestroyCurrentItems` (000032a8, `_points: Transform[]`)

Extensão completa desmontada (52 instruções). O padrão de acesso:

```
0x1e64af4: ldr x20, [x19, #0x30]   ; _points (confere com o contrato: 0x30)
0x1e64af8: cbz x20, #0x1e64b84     ; null -> bl 0x1b88980 (NRE)
0x1e64afc: ldr w8, [x20, #0x18]    ; LENGTH (load 32-bit)
0x1e64b00: cmp w8, #1
0x1e64b14: cmp w21, w8
0x1e64b18: b.hs #0x1e64b88         ; fora do limite -> bl 0x1b88988 (IOORE)
0x1e64b1c: add x8, x20, w21, sxtw #3 ; índice × 8 (stride de reference = 8)
0x1e64b20: ldr x19, [x8, #0x20]    ; elemento em base + índice*8 + 0x20
0x1e64b64: ldr w8, [x20, #0x18]    ; length relido a cada iteração
```

Length em +0x18 aparece duas vezes; dados em +0x20 e stride 8 aparecem
uma vez cada, no mesmo laço. É a corroboração em assembly do contrato.

### FixedArray3<T> — unknown, não afirmado

- `.cs`: `Item0/Item1/Item2`, todos `//Field offset: 0x0`; a classe
  aninhada `<Enumerate>d__10` também traz 6 campos 0x0 (9 campos 0x0 no
  arquivo).
- Metadata (typeIndex 231, `FixedArray3`1`, Poly2Tri.Utility): 3 campos
  existem de fato — `Item0/Item1/Item2`, tokens 0x0400057a–0x0400057c,
  densos e em ordem. Os offsets reais não estão no metadata (offsets
  vivem na tabela `fieldOffsets` do `.so`, não decodificada aqui) e o
  DiffableCs só tem placeholders. Registrado unknown.
- É um `struct` com 3 campos `T` contíguos por construção, mas o stride
  de `T` e os offsets absolutos não foram medidos — não afirmados.

### `recon_static_array.py` — escopo anotado

O tool lê o **conteúdo** de um array estático inicializado
(`RuntimeHelpers.InitializeArray` no `.cctor` → token FieldInfo tag 4 →
`fieldRefs` → `fieldDefaultValues` → blob em
`fieldAndParameterDefaultValueData`, impresso como int32). Ele não lê
layout, não valida offsets e não toca em SZARRAY header. Não foi
executado aqui porque sua entrada `assembly_csharp_methods.jsonl` não
existe no repo nem localmente (só `metadata_methods.jsonl`).

## Resíduos

- R-ARR-1: bounds em +0x10 só no espelho Cpp2IL; nenhum acesso
  multidimensional observado para confirmar o papel do ponteiro.
- R-ARR-2: stride de elemento value-type não medido (só reference, 8).
- R-ARR-3: cross-check com o dicionário do Grupo A pendente (dicionário
  não estava pronto ao escrever).
- R-ARR-4: `recon_static_array.py` não executado (falta o insumo); escopo
  documentado a partir da leitura do tool.

## Próximos passos

Ver `result.json` (`next_steps`).

## Cross-check com o dicionário do Grupo A (feito 2026-12-20, após o dicionário ficar pronto às 18:39)

Dicionário: 10.829 linhas, 2.248/11.413 arquivos verificados por SHA
(cobertura parcial). `LevelSpawnOnLevelPostInit`: `_points` 0x30 real e
`_isNewEveryLoad` 0x38 real — exatamente os offsets do contrato 000032a8
e os lidos no desassembly, confirmação independente via `.cs` da base
do array usada na corroboração SZARRAY. `FixedArray3` não está no
dicionário (0 linhas Poly2Tri); a regra `offset_zero_rule` do próprio
dicionário cita `FixedArray3<T>` Item1/Item2 como exemplo de placeholder
unknown — concorda com o tratamento unknown deste filho.
