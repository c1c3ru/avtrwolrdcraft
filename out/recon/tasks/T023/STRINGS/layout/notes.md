# T023/STRINGS/layout — notes

Veredito proposto: **accept**. Nada marcado done (revisão independente pendente).
Base: main `80f4ba81…` (rev 2379). Nenhuma escrita no GitHub.

## Método

- Completado a partir de `evidence.json` (medição anterior) com re-medição
  independente de cada afirmação, em vez de cópia:
  - `mscorlib/System/String.cs` baixado via raw.githubusercontent.com com o
    HEAD pinado e blob SHA-1 verificado
    (`45baede3a421dc4ae6d5a46163b8e9e4ba54cd9c`, 14.869 B); as 7 linhas
    `//Field offset:` foram re-lidas (linhas 23–24 para `_stringLength` /
    `_firstChar`).
  - Delta `vaddr → file_offset` re-derivado dos LOADs do ELF: texto
    **0x4000** (confere com o corroborate-dossiers), dados **0xc000**.
  - Os 3 métodos foram re-desmontados com capstone 5.0.7 a partir dos bytes
    locais de `libil2cpp.so` (SHA verificado).
  - Tabela `MetadataRegistration.fieldOffsets` re-localizada pelo padrão
    `qword 16859 | ptr | qword 16859` em `.data.rel.ro`: endereço re-derivado
    **0x4235148** (confere com a evidência). É um array de ponteiros (um por
    typeDefinition); o array `int32` de `System.String` foi lido via RELA.
  - Tabela de fields do metadata lida pelo par **11** (87.759 × 12 B),
    nunca pelo rótulo `fields` do par 10 (que é parameters, 120.178 × 12 B)
    — armadilha do T024 re-verificada por tiling
    (soma de `field_count` sobre os 16.859 types = 87.759).
  - Literal 6540 e seus xrefs re-verificados por decodificação própria
    (ADRP+LDR → GOT slot → metadata usage), com exclusão dos loads de
    warm-up `INIT_METADATA` (`ldr x0, slot; bl 0x1b886e8`).

## Contrato (System.String, typeDefinition 6409)

- Tipo managed reference (class, sealed). **Não** é um buffer nativo: não há
  ponteiro para dados externos; os caracteres UTF-16 ficam inline a partir
  de `_firstChar`.
- `_stringLength` (int): **0x10** — Cpp2IL, tabela de field offsets e
  assembly concordam (`get_Length`: `ldr w0, [x0, #0x10]` @0x31e68b0;
  `get_Chars`: `ldrsw x8, [x0, #0x10]` @0x31db020;
  `IsNullOrEmpty`: `ldr w8, [x0, #0x10]` @0x31dffe0).
- `_firstChar` (char): **0x14** — Cpp2IL, tabela e assembly concordam
  (`get_Chars`: `ldrh w0, [x8, #0x14]` @0x31db044, com `x8 = this + index*2`).
- Bytes 0–15 são o cabeçalho do objeto managed; o contrato afirma apenas que
  `_stringLength` está a +16, não a decomposição interna desses 16 bytes.
- Placeholders 0x0 (unknown, nunca offsets reais): `StackallocIntBufferSizeLimit`,
  `PROBABILISTICMAP_BLOCK_INDEX_MASK`, `PROBABILISTICMAP_BLOCK_INDEX_SHIFT`,
  `PROBABILISTICMAP_SIZE` (consts) e `Empty` (estático).

## Literais

- Literal 6540 = `GAME_CURRENT_WORLD`, re-verificado na tabela de literais.
- GOT slot `0x41c85b8` decodifica para o literal 6540.
- 2 xrefs re-medidos (iguais à evidência):
  `PWC.GameSceneManager.GetCurrentWorldSceneName` @0x2073260 e
  `PWC.GameSceneManager.SetCurrentWorldSceneName` @0x207289c.
  Os loads em 0x2073288 e 0x20728ac são warm-up `INIT_METADATA`, não usos —
  excluídos, como faz `tools_recon_string_xrefs.py`.
- Contagens herdadas da evidência (não re-varridas neste filho):
  22.102 literais, 21.926 slots GOT decodificando para literais de string,
  300.682 pares ADRP+LDR varridos, tiling com 0 mismatches, blob 583.836 B.

## Resíduos / registros

- D5 (evidence_ref defasado do execute-next-frame): registrado, não corrigido
  aqui — fora do escopo deste filho.
- A acceptance original diz "metadata-backed validation: unknown (global-metadata.dat
  outside the repo)"; neste trabalho a metadata LOCAL verificada
  (SHA `1ea14cf5…`) foi usada como fonte primária das tabelas, e está
  documentada como tal em `result.json`.
