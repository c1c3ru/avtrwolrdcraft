# T021/REG-CONTRACTS/G5 — notas de execução (Trabalhador G5)

**Veredito proposto: accept.** 19 imagens, 16864 entradas verificadas por item, 14361 com ponteiro conferido, 2503 nulas classificadas, 0 divergências.

## Insumos (SHA re-conferido aqui)
- `libil2cpp.so`: medido `b63661fa60c2…`, esperado `b63661fa60c2…`, confere=True
- `global-metadata.dat`: medido `1ea14cf5829d…`, esperado `1ea14cf5829d…`, confere=True
- `metadata_methods.jsonl`: medido `7d6a73ceae5f…`, esperado `7d6a73ceae5f…`, confere=True
- Mapa de módulos: 96 imagens; cruzamento mapa × G5.json: 0 divergências.
- Array `codeGenModules` em 0x4276ef8, 96 slots, 96 valores distintos, todos módulos conhecidos do mapa.
- ELF: 8 PT_LOAD; maior segmento executável (flags 5) com delta vaddr−file_offset = 0x4000; há um segundo LOAD executável pequeno (4096 B, delta 0x14000); relocações RELATIVE em `.rela.dyn`: 477256.

## Regra do índice local — HIPÓTESE TESTADA, não assumida

`methodPointers[method_definition_index − first_method_index] == vaddr`, com `first_method_index` = menor `methodStart` (campo 9 da linha de tipo `<16I8H2I`) entre os tipos da imagem com `method_count` (campo 16) > 0. Verificação por entrada: 14361 conferências com ponteiro, 0 divergências — a regra vale para as 19 imagens do grupo. Confirmação independente: `first_method_index` derivado dos tipos é igual ao menor `method_definition_index` do jsonl em todas as imagens; a soma dos `method_count` dos tipos é igual ao `method_count` da imagem em todas as imagens; os intervalos `[methodStart, methodStart+method_count)` dos tipos são contíguos e cobrem exatamente `[first_method_index, first_method_index+method_count)`.

## Contratos de módulo (por imagem)

| imagem | idx | slot codeGenModules | slot==idx | count | methodPointers | entradas | nulas |
|---|---|---|---|---|---|---|---|
| System.Xml.dll | 3 | [19] | False | 6663 | 0x446a6e8 | 6663 | 269 |
| Unity.Collections.dll | 11 | [65] | False | 2838 | 0x448e918 | 2838 | 1482 |
| Unity.Burst.dll | 12 | [63] | False | 3677 | 0x44870e0 | 3677 | 42 |
| UnityEngine.Purchasing.Stores.dll | 18 | [43] | False | 1268 | 0x44db128 | 1268 | 192 |
| Unity.Services.QoS.dll | 24 | [85] | False | 779 | 0x44c6b28 | 779 | 212 |
| UnityEngine.AndroidJNIModule.dll | 30 | [21] | False | 529 | 0x44cded0 | 529 | 43 |
| UnityEngine.Purchasing.dll | 34 | [40] | False | 364 | 0x44ddb08 | 364 | 97 |
| UnityEngine.PropertiesModule.dll | 37 | [36] | False | 267 | 0x44d9b68 | 267 | 136 |
| UnityEngine.ParticleSystemModule.dll | 43 | [33] | False | 148 | 0x44d8980 | 148 | 0 |
| UnityEngine.TextRenderingModule.dll | 48 | [52] | False | 58 | 0x44e03b8 | 58 | 0 |
| Unity.Services.Core.dll | 54 | [74] | False | 83 | 0x44c42a0 | 83 | 17 |
| UnityEngine.SharedInternalsModule.dll | 56 | [46] | False | 65 | 0x44de6b8 | 65 | 0 |
| UnityEngine.VideoModule.dll | 58 | [61] | False | 39 | 0x44f63f8 | 39 | 0 |
| UnityEngine.UnityWebRequestTextureModule.dll | 67 | [60] | False | 9 | 0x44f63b0 | 9 | 0 |
| Google.Play.Review.dll | 79 | [4] | False | 21 | 0x42c84d0 | 21 | 2 |
| UnityEngine.Purchasing.WinRTCore.dll | 80 | [44] | False | 32 | 0x44dd9e8 | 32 | 11 |
| Unity.Services.Core.Environments.dll | 87 | [77] | False | 3 | 0x44c2c78 | 3 | 0 |
| System.Configuration.dll | 90 | [11] | False | 17 | 0x445a340 | 17 | 0 |
| UnityEngine.Purchasing.WinRTStub.dll | 92 | [45] | False | 4 | 0x44ddae8 | 4 | 0 |

Em todas as 19 imagens: string do nome lida dos bytes == nome da imagem; ponteiro do nome == `name_vaddr` do mapa; `methodPointerCount` (u32 em +8, metade alta do u64 zerada) == `method_count` do mapa, da soma dos tipos e do jsonl; ponteiro `methodPointers` (+16, resolvido via relocação RELATIVE) == `method_pointers_vaddr` do mapa; `file_offset` do módulo re-derivado pelo mapa ELF == `module_file_offset` do mapa. Cada struct é alvo de exatamente um slot do array `codeGenModules`. A ordem dos slots NÃO é a ordem das imagens: 19 das 19 imagens têm slot != `image_index` (ex.: System.Xml.dll, índice 3, está no slot 19).

## Verificação por item (16864 entradas)

- Re-derivação das tabelas (`global-metadata.dat`, linha de método `<7I4H`): nome, `declaring_type` (namespace.nome), token e `parameter_count` conferem com o jsonl em todas as entradas — 0 divergências.
- `vaddr`/`file_offset`: `file_offset` re-derivado do `vaddr` pelo mapa ELF (PT_LOAD) confere em todas as entradas não-nulas; distribuição de `vaddr − file_offset`: {'0x4000': 14361} (todas no segmento executável, delta 0x4000).
- `methodPointers[local] == vaddr`: 14361 conferidos, 0 divergências.
- Entradas nulas no módulo: 2503, todas com `methodPointers[local] == 0` e todas classificadas (nenhuma sem explicação):
  - ('abstract',): 581
  - ('abstract', 'generic-instantiation-record-slot-0-null', 'invoker-pointer'): 26
  - ('abstract', 'generic-method-def', 'generic-instantiation-record-slot-0-null', 'invoker-pointer'): 17
  - ('codetype-runtime', 'generic-instantiation-pointer', 'invoker-pointer'): 12
  - ('generic-instantiation-pointer', 'invoker-pointer'): 1108
  - ('generic-method-def', 'generic-instantiation-pointer', 'invoker-pointer'): 759
- Classificação: `generic-instantiation-pointer` = o `method_definition_index` aparece na `genericMethodTable` (0xd34124, 75923 entradas) via `methodSpecs` (0xc15780, 97827 entradas) e ao menos uma entrada tem `genericMethodPointers[methodIndex]` não-nulo (e `invokerPointers[invokerIndex]` não-nulo quando listado); `generic-method-def` = `genericContainerIndex` da linha de método != −1; `abstract` = flag 0x400; `codetype-runtime` = `iflags & 3 == 3`. Validação dos layouts: 0 linhas fora do intervalo em `methodSpecs` e na `genericMethodTable`.
- Caso do slot 0: `genericMethodPointers` tem exatamente um slot nulo, o índice [0]; 241 entradas da `genericMethodTable` apontam para ele, cobrindo 230 métodos distintos, dos quais 226 abstratos e 4 não-abstratos. Os não-abstratos são: System.Array.GetGenericValueImpl (mscorlib.dll, mdi 39699); System.Array.SetGenericValueImpl (mscorlib.dll, mdi 39700); System.Threading.Interlocked.CompareExchange (mscorlib.dll, mdi 41295); System.Threading.Interlocked.Exchange (mscorlib.dll, mdi 41299) — métodos de mscorlib implementados pelo runtime, fora do grupo G5; ficam registrados para o filho G2. Dentro do G5, as 43 entradas `abstract, generic-instantiation-record-slot-0-null` são todas abstratas e apontam somente para o slot 0: método abstrato não tem corpo, logo o ponteiro de instanciação é nulo por construção; o invoker existe (não-nulo) em todas elas. Nenhum método abstrato com registro na `genericMethodTable` aponta para slot não-nulo (contagem global: 0) — verificado sobre os 230 métodos distintos com `methodIndex == 0`.
- Sanidade: entradas COM ponteiro que carregam flags de sem-corpo: nenhuma.

## Divergências

Nenhuma. `divergences.json` contém lista vazia (0 itens).

## Limites

- A classificação `generic-instantiation-pointer` prova que existe ponteiro de instanciação genérica não-nulo para o método, não qual instanciação corresponde a qual chamada — a correspondência fina (qual `methodSpec` cobre qual uso) é trabalho do ROLLUP/global, não deste filho.
- O campo `methodStart` (campo 9) das linhas de tipo com `method_count == 0` é o sentinela −1 (0xFFFFFFFF); a regra usa apenas tipos com `method_count > 0`.
- Nada foi escrito no GitHub; nenhum código do repo foi executado; scripts próprios em `scripts/` (Python stdlib, somente leitura).
