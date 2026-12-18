# T021/PAIR/manifest — notas de execução (trabalhador A, Onda A)

## O que foi verificado (tudo a partir dos bytes)

- **Downloads frescos** em `inputs/` (HEAD vivo `fe652d28`): `libil2cpp.so`
  74.680.624 B / SHA `b63661fa…` ✓; `base.apk` 28.991.662 B / SHA `c7edf76f…` ✓;
  `split_config.arm64_v8a.apk` 28.984.016 B / SHA `5c304f88…` ✓.
- **Membro `.so` do split** (`lib/arm64-v8a/libil2cpp.so`): 74.680.624 B,
  SHA `b63661fa…`, CRC32 `a8245777`, **byte-idêntico** a `il2cpp_in/libil2cpp.so`.
- **Metadata extraída** de `apk/base.apk`
  (`assets/bin/Data/Managed/Metadata/global-metadata.dat`): 16.072.324 B,
  SHA `1ea14cf5…`, CRC32 `6beb8e2d`, **magic `0xfab11baf` e version `31` lidos
  dos bytes extraídos** (não copiados do bootstrap).
- **ELF lido dos bytes** (parser próprio, stdlib): ELF64 LSB, ET_DYN,
  EM_AARCH64 (183), entry `0x1914d6c`, 8 LOADs, 29 seções, 477.256 relocações
  RELATIVE — todos iguais ao bootstrap.
- **Candidato de módulo re-verificado estruturalmente:** relocação RELATIVE
  em `module_vaddr` 66899728 com addend == `name_vaddr` 11819010; string lida
  dos bytes em `name_vaddr`: `Assembly-CSharp.dll`; u64 em +8 == 36421;
  ponteiro em +16 == 69730912; tabela com mapa único de LOAD;
  **tabela recontada: 35.831 ponteiros não-nulos** (todos alinhados a 4 e em
  LOAD executável) **+ 590 nulos, 0 inválidos** — reconcilia `36421 = 35831 + 590`.
- **Contagens reconciliadas por bytes/stride:** métodos 4.346.748/36 = 120.743;
  imagens 3.840/40 = 96; tipos 1.483.592/88 = 16.859; strings 2.305.256/1.
  Cross-image: 120.743 métodos / 96 imagens / 10.336 null pointers (o último
  sem base independente para recontar neste filho — registrado como tal no
  manifesto? Não: o valor é copiado verbatim do bootstrap; a recontagem
  completa dos null pointers cross-image é do filho 6).
- **Escopo/limites copiados verbatim** do review (`review_navigation_wave2.json`:
  scope, limits, reviewer, reviewed_at, veredito `accept_narrow_child`) e do
  `pair.json` (rationale, `parent_completion_claimed: false`,
  `semantic_equivalence_claimed: false`).

## Divergências encontradas

- **F10 (proveniência do bootstrap):** o artefato não registra gerador,
  versão, comando ou hash do coletor. Registrado como ausente no manifesto,
  não inventado. Gerador identificado por leitura de código
  (`tools/recon_il2cpp.py run()`), conforme tools-review §5.
- Nenhuma divergência numérica: todos os SHAs, CRCs, contagens e endereços
  conferem com os registros.

## Pendente

- Nada pendente neste filho. Revisão independente ainda não ocorreu.

## Artefatos

- `pair_manifest.json` — manifesto (gerador: `work/scripts/build_pair_manifest.py`, Python stdlib; SHA do gerador na proveniência).
- `result.json` — veredito proposto: **accept**.
