# T023/ABI/arm64-il2cpp — notes

## Veredito proposto: accept-partial

Documento de ABI com fatos medidos (ELF, metadata, fórmula de slot de
vtable re-derivada, `static_fields` +0xb8 re-verificado, convenção de
chamada observada) e unknowns de marshalling/packing listados. Nada
marcado done.

## Método

Medições próprias em stdlib (`measure_abi.py`, `measure_abi2.py`):
headers ELF lidos diretamente; pares do header do metadata lidos
diretamente com checagem de rótulos por tiling de tokens; slots de
vtable re-derivados da tabela `vtableMethods`; `static_fields` +0xb8
re-lido como words brutas em 5 sites; convenção de chamada lida do
desassembly Capstone de 000032a8 (52 instruções) e da janela final de
00008659.

## Provas

### ELF (`libil2cpp.so`, SHA verificado)

- `e_machine` 183 = `EM_AARCH64`; `e_entry` 0x1914d6c; 14 program headers,
  8 `PT_LOAD`.
- Deltas `vaddr − file_offset` **não são uniformes**: 0x0, 0x4000, 0x8000,
  0xc000, 0x10000, 0x14000, 0x18000, 0x1c000. O segmento executável
  principal (flags 5, 40.374.292 B) tem delta **0x4000** re-medida — é o
  delta a usar para métodos; não copiar 0x4000 para outros segmentos.

### Metadata (v31)

- Sanity `0xFAB11BAF`, versão 31.
- `methods`: 4.346.748 B / 36 = **120.743**; `typeDefinitions`:
  1.483.592 B / 88 = **16.859**; `images`: 3.840 B / 40 = **96**.
- **Checagem de rótulos (a armadilha do T024):** par 10 = parameters
  (stride 12, token em +4, byte alto 0x08 em 400/400 amostras;
  1.442.136 / 12 = 120.178) e par 11 = fields (stride 12, token em +8,
  byte alto 0x04 em 400/400 amostras; 1.053.108 / 12 = 87.759;
  1.053.108 mod 16 = 4, o que refuta stride 16). Os rótulos do header
  **conferem como escritos** em `recon_il2cpp.py`/`recon_static_array.py`;
  o aviso de rótulos deslocados do T024 foi verificado e não se aplica a
  este par. (Detalhe: `Il2CppFieldDefinition` nesta build tem 12 bytes —
  nome, tipo, token — sem o 4º campo de 16 bytes.)

### Âncoras de layout

- **Fórmula de slot de vtable** `(offset − 0x138) / 16`: re-derivada da
  tabela `vtableMethods` para `LevelItem` (typeIndex 5880,
  `vtable_start` row[14] = 99797, `vtable_count` row[21] = 103;
  decodificação tag `>>29 == 3`, índice `(v & 0x1fffffff) >> 1`):
  slots 0–3 = Equals/Finalize/GetHashCode/ToString; 60/61/62 =
  CacheLevelItemsUnderSelfForNotifyEvents / DetachFromParentIfExists /
  OnBeforeDetachFromParent; 96/97/98 =
  OnBeforeDestroyWhileInGameplay /
  AddToCustomRestoreDataBeforeDestroyWhileInGameplay /
  OnBeforeDestroyDueToItemsCountClamp. Todos conferem com
  `RECON_LEVELITEM_VTABLE_2026-11-23.md`; a aritmética
  (0x738−0x138)/16 = 96, (0x748−0x138)/16 = 97, (0x508−0x138)/16 = 61
  confere. A base +0x138 é âncora da fórmula validada via slots, não um
  load observado.
- **`static_fields` +0xb8**: re-verificado em 5 sites como words brutas —
  LoadScene 3× `ldr x8,[x0,#0xb8]` (0x2072b58, 0x2072b88, 0x2072bb8) e
  00008659 2× (`ldr x8,[x8,#0xb8]` em 0x233d490,
  `ldr x0,[x8,#0xb8]` em 0x233d4c0).

### Convenção de chamada (observada, amostra de sites)

- Receptor de método de instância em `x0` (000032a8: `mov x19, x0`;
  contrato 00002d72: o tail branch não reescreve `x0`).
- Argumentos inteiros em `x0/x1/x2` (`w` para 32-bit): chamada a
  `DestroyLevelItem` com `mov w1,#1; mov x2,xzr; bl`; `GetChild` com
  `mov x0,x19; mov w1,wzr; bl`.
- Retorno em `w0`/`x0` (`get_childCount`: `cmp w0,#1` após o `bl`).
- Link em `x30` (`str x30,[sp,#-0x30]!` / `ldr x30,[sp],#0x30`);
  tail calls usam `B`, não `BL` (ex.: `b 0x1b88694` em 0x233d4d8).
- Não surveyed: argumentos float/SIMD, retorno de struct grande,
  variádicos.

### Header `Il2CppObject`

`klass` +0x00 / `monitor` +0x08 é inferência de estrutura (todo campo de
instância Cpp2IL começa em 0x10 — ver `Delegate.cs`, `String.cs`,
`RawData`); não foi medido como load. Registrado como inferido, não
medido.

## Resíduos / unknowns

- R-ABI-1: convenção de chamada é amostra de sites, não levantamento.
- R-ABI-2: base +0x138 da vtable é âncora de fórmula, não load observado.
- R-ABI-3: header `Il2CppObject` inferido, não medido.
- R-ABI-4: cross-check com o dicionário do Grupo A pendente.
- R-ABI-5: tabela `MetadataRegistration.fieldOffsets` do `.so` não
  decodificada (Onda B).
- Marshalling e packing: unknowns explícitos, sem regra afirmada.

## Próximos passos

Ver `result.json` (`next_steps`).

## Cross-check com o dicionário do Grupo A (feito 2026-12-20)

Âncoras não afetadas (o dicionário é lista de offsets `.cs`, não medição
de ABI). Consistência: suas contagens de reconciliação (11.413 blobs /
19.377.262 bytes / 4.197 Assembly-CSharp) conferem com a enumeração da
árvore deste filho. `LevelMakerSwitcher` e `GameSceneManager` têm 0
linhas nele (cobertura parcial), então a âncora `static_fields` +0xb8
segue apoiada na re-medição em assembly deste filho.
