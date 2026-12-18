# T021/REGISTRATIONS/metadata-registration — notas de execução (Trabalhador C, Onda A)

## Veredito proposto: accept

MetadataRegistration decodificada integralmente, com os dois cross-checks
reproduzidos por re-implementação stdlib-only. Uma divergência registrada
(metadataUsages vazio no struct).

## O que foi verificado e como

Script próprio, Python stdlib apenas:
`work/scripts/decode_registrations_final.py` (v1.0.0). Nenhum código do repo
foi executado ou importado. Insumos com SHAs verificados em runtime
(libil2cpp.so `b63661fa…`, base.apk `c7edf76f…`, metadata extraída
`1ea14cf5…`). Unity **2022.3.70f1**, metadados v31. Layout de referência:
header 2022.3.70f1 (nneonneo/il2cppversions, lido como referência).

### Localização — proveniência byte-level

- Padrão `qword N | ptr | qword N` em `.data.rel.ro`, com N = contagem de
  typeDefinitions (16859): **ocorrência única** em todo `.data.rel.ro`.
  `fieldOffsetsCount` em `0x40d1110`, ponteiro `fieldOffsets` com relocação
  `R_AARCH64_RELATIVE`, `typeDefinitionsSizesCount` = 16859 logo depois.
- Base = `0x40d1110` − 80 bytes = **`0x40d10c0`** (file offset `0x40c90c0`),
  struct de 8 pares (128 bytes) conforme o header 2022.3.70f1.
- Corroboração por código: um slot de GOT (`0x41e1638`,
  `R_AARCH64_RELATIVE`) aponta para a base da struct — o endereço é
  carregado via GOT. Nenhum ADRP mira a página `0x40d1000` em `.text`.

### Campos decodificados (8/8 pares)

| campo | valor | ponteiro |
|---|---|---|
| genericClassesCount | 13115 | `0x3febfc0` |
| genericInstsCount | 9494 | `0x402aaf8` |
| genericMethodTableCount | 75923 | `0xd34124` (.rodata) |
| typesCount | 46980 | `0x410cb80` |
| methodSpecsCount | 97827 | `0xc15780` (.rodata) |
| fieldOffsetsCount | 16859 | `0x4235148` (.data) |
| typeDefinitionsSizesCount | 16859 | `0x4256020` (.data) |
| metadataUsagesCount | 0 | NULL |

`fieldRefs` e `exportedTypeDefinitions` **não** são campos deste struct na
versão 2022.3.70f1 — ausentes por versão, não "não decodificados". (O
cabeçalho de metadados tem tabela fieldRefs, 650 entradas; a tabela
exportedTypeDefinitions está vazia, 0 entradas.)

### Validação de cada tabela

- **genericClasses** (13115): 13115/13115 com `type` dentro da tabela
  `types`; `class_inst` de 13115/13115 aponta para um elemento do array
  `genericInsts` (cross-validação entre as duas tabelas);
  `method_inst` e `cached_class` nulos em 13115/13115 (esperado no arquivo).
- **genericInsts** (9494): hipótese do header
  `{uint32 type_argc; const Il2CppType** type_argv}` (16 B) — **9494/9494**
  com argc 0..64 (máx 17; distribuição: 1→5834, 2→3033, 3→262, 6→184, …),
  padding zero em 9494/9494, e todos os argv dentro da tabela `types`.
  A nota do il2csharp ("q2/q3 NÃO é generic-insts") descreve outro binário
  (2022.3.41f1, Chiki's Chase) e **não** se aplica a estes bytes —
  registrado como divergência, não como erro.
- **genericMethodTable** (75923 quads de 4×i32): genericMethodIndex
  47..97459 (75923/75923 < 97827); methodIndex 0..75682 (75923/75923 <
  75683 = genericMethodPointersCount); invokerIndex 0..16400 (75923/75923
  < 16451); adjustorThunkIndex −1 (60322×) ou 0..15600 (15601×).
- **types** (46980 ponteiros → `Il2CppType` {data, bits}): distribuição do
  byte kind cobre 0x01..0x1e (CLASS 18843, VALUETYPE 7509, GENERICINST
  13404, MVAR 3501, VAR 1576, SZARRAY 1594, …); 26352/26352 entradas
  CLASS/VALUETYPE com data < 16859.
- **methodSpecs** (97827 trios de 3×i32): **97827/97827** totalmente em
  range (methodDefinitionIndex < 120743; class/methodIndexIndex em
  −1..9493).
- **fieldOffsets** (16859 ponteiros → int32[] por typedef): 87759 int32
  lidos no total = contagem da tabela `fields` do metadado; 4047 slots
  nulos = exatamente os 4047 tipos com 0 campos; 0 slots sem relocação;
  0 arrays sem mapeamento LOAD; valores 0..555574; 24 negativos
  explicados: `0x80000000|offset` (thread-static, ex.
  `System.Random.t_threadRandom`) e −1 (3×, literais sem armazenamento);
  máximo 555574 é campo **estático** de `<PrivateImplementationDetails>`
  (static_fields_size 555598), não offset de instância.
- **typeDefinitionsSizes** (16859 ponteiros → 16 B): 0 slots nulos;
  instance_size 0..349444; 1410 com instance_size 0 (generic definitions
  abertas, cujo tamanho vive na instanciação).

### Cross-check 1 — fieldOffsets vs tools/il2cpp_field_offsets.py

**pyelftools ausente** (import falha) e o filho 9 ainda não declarou o
requisito: o cross-check é uma **re-implementação stdlib-only** da lógica
da ferramenta (mesmo padrão N|ptr|N, mesma leitura por tipo), registrada
aqui conforme o briefing — a ferramenta original foi lida como referência
via raw.githubusercontent.com e **não executada**.

- Verificação documentada na própria ferramenta, reproduzida dos bytes:
  `DeepLinkManager._mapLinkToLevel` = **0x28 (40)** — confere exatamente.
- Validação integral acima (16859 tipos) é a mesma leitura que a
  ferramenta faz por tipo.

### Cross-check 2 — methodSpecs vs tools/il2cpp_method_usage.py

Mesma situação: re-implementação stdlib-only da cadeia da ferramenta
(GOT slot → relocação RELATIVE → variável em `.data` com u32 codificado,
bits 29–31 = kind, 6 = MethodRef, índice = (valor & 0x1FFFFFFF) >> 1 →
`methodSpecs[i]` {methodDefinitionIndex, classIndexIndex,
methodIndexIndex} → genericInsts → Il2CppType → nome). Ferramenta lida
como referência, **não executada**.

- Scan de 67039 slots de `.got`: 65986 variáveis de uso candidatas em
  `.data`; por kind (total → em-range): TypeInfo 7745→6946, Il2CppType
  932→3, MethodDef 15165→14344, FieldInfo 1306→646, StringLiteral
  22963→22095, **MethodRef 17213→16417**, FieldRva 662→4.
- O scan amplo captura também palavras de `.data` que não são variáveis
  de uso (metade baixa de ponteiros de 64 bits): 796 MethodRefs
  fora-de-range são **ruído do scan**, não erro de methodSpecs — a
  ferramenta original recebe endereços GOT do desassembly, não de um scan
  cego. Somente slots em-range foram resolvidos.
- Amostra resolvida (20 primeiros MethodRefs em-range): nomes genéricos
  completos, ex. `<>f__AnonymousType0`2..ctor classArgs=
  [UnityEngine.Purchasing.Default.WinProductDescription,
  UnityEngine.Purchasing.ProductMetadata]` — a cadeia funciona de ponta a
  ponta nestes bytes.
- Kinds 2 (Il2CppType) e 7 (FieldRva) quase não aparecem em-range (3 e 4):
  ou são raros neste binário, ou o scan os confunde com ruído — registrado
  como observação, sem afirmar.

## Divergências registradas

1. **metadataUsages vazio no struct** (`count` 0, ponteiro NULL, qwords
   crus 0 sem relocação), embora 65986 variáveis de uso existam em `.data`
   e sejam alcançáveis via slots GOT. Busca por um array de ponteiros
   para essas variáveis em `.data`: **nenhuma corrida encontrada**
   (longest run 0) — não há array de metadataUsages no arquivo. A cadeia
   do `il2cpp_method_usage.py` não depende de metadataUsages (resolve o
   GOT direto), então o cross-check não é afetado; o campo vazio fica
   registrado como divergência para o revisor, não mascarado.
2. Nota do il2csharp sobre genericInsts (ver acima): não se aplica a
   estes bytes.

## Unknowns explícitos

- `metadataUsages`: conteúdo/localização do array — decodificado como
  vazio; array não localizado (ver divergência 1).
- `fieldRefs` / `exportedTypeDefinitions`: não são campos do struct nesta
  versão do Unity (ver acima).

## Limites / não verificado

- Nenhuma escrita no GitHub; nada clonado; o clone parcial em
  `~/workspace/avtrwolrdcraft` não foi tocado.
- `metadata_methods.jsonl` do filho 6 (trabalhador B, ainda em execução)
  não foi usado como fonte — o cross-check de methodSpecs foi feito
  contra a lógica da ferramenta, não contra esse artefato.

## Artefatos

- `metadata_registration.json` — localização, 8 pares com proveniência
  (qword crua + addend da relocação por campo), validações e cross-checks.
- `result.json` — veredito proposto: **accept**.
