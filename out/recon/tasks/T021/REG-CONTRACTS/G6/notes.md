# T021/REG-CONTRACTS/G6 — notas

**Veredito proposto: accept.**

19 imagens, 16.865 entradas verificadas por item, 0 divergencias, 1.132 entradas sem ponteiro todas classificadas. Contratos de modulo completos em 19/19 imagens (nome, methodPointerCount, ponteiro methodPointers, file_offset, exatamente um slot em codeGenModules).

## Insumos (SHAs re-conferidos pelo script)

- libil2cpp.so: SHA-256 `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728` (74680624 B)
- global-metadata.dat: SHA-256 `1ea14cf5829d5c31e5e967b1608b5701020ab0d24bd4ab69d9f1e2b243467bc6` (16072324 B)
- metadata_methods.jsonl: SHA-256 `7d6a73ceae5f67589766b8bb7878caed08eb56d1619b1cd55302135482b20eeb`
- codeGenModules: vaddr 0x4276ef8, 96 slots
- genericMethodPointers: vaddr 0x403d3a8, 75683 entradas, 75682 nao-nulas
- invokerPointers: vaddr 0x3f9a358, 16451 entradas, 16451 nao-nulas
- Relocacoes R_AARCH64_RELATIVE lidas do .so: 477256

## Metodo (script `scripts/verify_g6.py`, Python stdlib, re-implementacao propria)

- Offsets das tabelas do global-metadata.dat re-lidos do header do proprio arquivo (pares em 24/48/160/168) e conferidos contra `tables_verification.json`.
- Ponteiros em `.data`/`.data.rel.ro` sao 0 no arquivo + relocacao R_AARCH64_RELATIVE: a leitura efetiva usa o addend da relocacao quando existe, senao o u64 cru. Sem isso, genericMethodPointers/invokerPointers/codeGenModules e os structs de modulo leriam 0.
- `file_offset` de cada entrada re-derivado pelo segmento PT_LOAD que contem o vaddr (delta 0x4000 no segmento .text, verificado por entrada, nao assumido); nenhum delta diferente de 0x4000 em entradas de metodo.
- Regra do indice local **confirmada, nao assumida**: `methodPointers[method_definition_index - first_method_index] == vaddr` em todas as 15.733 entradas com ponteiro (0 mismatches). `first_method_index` = menor `methodStart` dos tipos da imagem, e a soma dos `method_count` dos tipos casa com `method_count` da imagem em 19/19.
- Token re-derivado: `0x06000000 | (indice local + 1)` — token por imagem, nao global (o primeiro metodo de System.dll tem token 0x06000001 com indice global 63171).
- `declaring_type` re-derivado como `namespace + "." + name` (plano): todos os 1.637 nomes distintos do jsonl em G6 estao no conjunto plano reconstruido.
- Type row `<16I8H2I`: `method_count` = H0 (campo 16), provado contra a contagem real de metodos por declaring type em 16859/16859 tipos.

## Correcao de rotulo encontrada (tables_verification.json, filho T021/METADATA/tables-verify)

- O par do header em 120 (offset 12258824, 42608 B) esta rotulado `nestedTypes`, mas o conteudo e a tabela **genericContainers** (2.663 registros de 16 bytes: ownerIndex, type_argc, is_method, genericParameterStart). Evidencia: `genericParameterStart` cumulativo em 0 violacoes; owners com `is_method=1` sao exatamente os 1.840 metodos com `genericContainerIndex != -1`; 823 type owners (609 com nome com backtick e aridade + 214 sem backtick, i.e. tipos aninhados em genericos e tipos gerados pelo compilador).
- O par em 112 (offset 12248332, 10492 B), rotulado `genericContainers` la, tem identidade nao estabelecida; nao foi necessario para este filho. Flag para o coordenador/ROLLUP, nao bloqueia G6.

## Contratos por imagem

| img | imagem | metodos | tipos | first_mdi | slot | slot==img_idx | nulos |
|---:|---|---:|---:|---:|---:|:---:|---:|
| 4 | System.dll | 5065 | 776 | 63171 | 10 | nao | 361 |
| 6 | Newtonsoft.Json.dll | 4181 | 496 | 77574 | 6 | sim | 426 |
| 7 | System.Data.dll | 3326 | 240 | 81755 | 13 | nao | 148 |
| 15 | unity-websocket-sharp.dll | 1529 | 126 | 102911 | 93 | nao | 49 |
| 16 | UnityEngine.TextCoreTextEngineModule.dll | 472 | 68 | 104440 | 51 | nao | 19 |
| 19 | spine-unity.dll | 973 | 134 | 107529 | 92 | nao | 46 |
| 26 | Mono.Security.dll | 546 | 89 | 113657 | 5 | nao | 9 |
| 33 | Unity.Services.Wire.Internal.dll | 303 | 91 | 116689 | 87 | nao | 29 |
| 42 | UnityEngine.TextCoreFontEngineModule.dll | 138 | 24 | 118718 | 50 | nao | 2 |
| 50 | UnityEngine.AudioModule.dll | 73 | 15 | 119506 | 24 | nao | 0 |
| 51 | UnityEngine.InputLegacyModule.dll | 77 | 14 | 119579 | 31 | nao | 0 |
| 57 | Unity.Services.Core.Registration.dll | 53 | 8 | 119984 | 80 | nao | 0 |
| 71 | UnityEngine.ImageConversionModule.dll | 3 | 2 | 120375 | 30 | nao | 0 |
| 73 | Unity.Profiling.Core.dll | 43 | 18 | 120378 | 70 | nao | 32 |
| 82 | Unity.Services.Core.Device.dll | 26 | 7 | 120534 | 76 | nao | 2 |
| 84 | UnityEngine.Purchasing.AppleMacosStub.dll | 24 | 7 | 120574 | 38 | nao | 0 |
| 88 | Unity.Services.Core.Threading.dll | 18 | 2 | 120662 | 83 | nao | 8 |
| 91 | Unity.Services.Core.Telemetry.dll | 12 | 5 | 120717 | 82 | nao | 0 |
| 95 | __Generated | 3 | 5 | 120740 | 89 | nao | 1 |

Em todas: `name_read == nome da imagem`, `methodPointerCount == method_count` (mapa e soma dos tipos), `methodPointers == method_pointers_vaddr` do mapa, `module_file_offset` confere, `type_start`/`type_count` conferem com a linha de imagem do metadata, cobertura de `method_definition_index` = intervalo exato `[first_method_index, first+method_count)`.

## Ordem dos slots em codeGenModules — fato registrado, nao divergencia

Cada modulo e alvo de exatamente um slot (19/19). So 1/19 tem `slot == image_index` (Newtonsoft.Json.dll, slot 6). A ordem do array nao e `image_index` nem reproduz nenhuma das regras testadas: image_index (2/96 no global), module_vaddr crescente (6/96), decrescente (3/96), nome crescente (17/96), nome minusculo (1/96), name_vaddr (2/96), method_pointers_vaddr (0/96), type_start (2/96), menor vaddr de codigo da imagem (7/96), assemblies do metadata (2/96 — a tabela assemblies esta em ordem de image_index). A ordem e longa em trechos alfabeticos (ex.: slots 10–20 System.* em ordem alfabetica; 62–88 Unity.* em ordem alfabetica), mas com excecoes (Assembly-CSharp em 0, mscorlib em 90, __Generated em 89, UnityEngine.dll entre AudioModule e CoreModule, UI.dll depois de UIModule). Conclusao: ordem de codegen/link, registrada exatamente por imagem em `module_contracts.json` (`codeGenModules_slots`). O criterio de aceite pede exatamente um slot + registro do indice — cumprido.

## Entradas sem ponteiro (1.132 de 16.865) — todas classificadas

- `generic_method`: 122 — metodo com `genericContainerIndex != -1` (definicao generica aberta, sem ponteiro direto; instancias em genericMethodPointers).
- `generic_type`: 634 — metodo cujo declaring type e owner de genericContainer (`is_method=0`), i.e. tipo generico (inclui tipos aninhados em genericos, ex. `Enumerator`, e tipos gerados pelo compilador como `<>c`/`d__10`, cujos nomes nao tem backtick — por isso a classificacao por backtick sozinha foi insuficiente). Inclui os 129 `.ctor`/`.cctor` de tipos genericos antes rotulados `internalcall` por engano (correcao D1 da revisao independente: `flags & 0x1000` e RTSpecialName, nao InternalCall — InternalCall e `iflags & 0x1000`; os 119 verdadeiros InternalCall de G6 tem todos ponteiro nao-nulo, logo `internalcall` nao explica nenhuma entrada nula).
- `abstract`: 375 — flag 0x0400.
- `internalcall`: 0 — nenhuma entrada nula e InternalCall de fato (`iflags & 0x1000`, row[8], MethodImplAttributes). O valor anterior (129) testava `flags & 0x1000` (row[7]), que e RTSpecialName — corrigido no fix-up D1 (ver `generic_type` acima).
- `winrt_interface_method`: 1 — `__Generated`, `IActivationFactory.ActivateInstance` (mdi 120740, flags 70 = public virtual, sem corpo): tipo de interface WinRT/COM sem implementacao gerenciada. Evidencia: o tipo esta na imagem `__Generated`; seu campo I24 do type row tem o bit 0x20, presente em apenas 3 tipos em todo o metadata — `IActivationFactory`, `__Il2CppComObject`, `__Il2CppComDelegate` (os tres tipos WinRT/COM).
- `unexplained`: 0.

Nenhuma entrada com `vaddr` no jsonl deixou de casar com o slot do modulo; nenhum slot nao-nulo onde o jsonl tem nulo; nenhuma entrada com vaddr em genericMethodPointers/invokerPointers fora do slot (a checagem de pertencimento so se aplicaria a mismatches — houve 0).

## Limites / nao verificado

- Nada foi escrito no GitHub; nenhum codigo do repo foi lido ou executado (scripts proprios em `scripts/`).
- A identidade da tabela do par 112 (10492 B) segue desconhecida; irrelevante para G6.
- A ordem dos slots e fato de link-time; nenhuma regra reproduzida — registrada, nao explicada por derivacao.
