# T024/GENERICS/invokers-rgctx — notas

**Veredito proposto: accept.** 0 divergencias em 96 modulos, 120.743
metodos, 15.458 entradas RGCTX.

## Metodo (script `child3_invokers_rgctx.py`, stdlib, implementacao propria)

- CodeRegistration (0x3f9a2d0, 17 qwords) e MetadataRegistration
  (0x40d10c0) re-derivados e conferidos contra os artefatos do T021
  Onda A (`code_registration.json`, `metadata_registration.json`,
  `module_map.json`): todas as contagens conferem (reversePInvoke 71,
  genericMethodPointers 75.683, invokers 16.451, unresolvedIndirectCall
  2.701, interopData 638, codeGenModules 96; genericClasses 13.115,
  genericInsts 9.494, genericMethodTable 75.923, types 46.980,
  methodSpecs 97.827, fieldOffsets/typeDefinitionSizes 16.859).
- Para cada modulo (slot 0..95 da tabela codeGenModules): nome lido do
  binario e conferido contra a imagem de metadata; methodPointerCount
  conferido contra a soma de method_count dos tipos da imagem; os
  intervalos (method_start, method_count) conferidos como ladrilhamento
  exato de [first_mdi, first_mdi+method_sum) — sem isso o mapeamento
  `mdi = first_mdi + i` seria invalido.
- Invoker por metodo: `invokerIndices[i]` -> `invokerPointers[idx]` ->
  ponteiro nativo; executabilidade conferida contra os segmentos LOAD
  (flags PF_X). O runtime (`MetadataCache::GetMethodInvoker`, fonte
  libil2cpp) indexa `invokerIndices[rid-1]` — o mesmo mapeamento usado
  aqui; o sentinela -1 existe no runtime mas nao ocorre neste build.
- RGCTX: ranges `(token, start, count)` validados (token 0x02/0x06 da
  propria imagem, RIDs dentro dos limites, intervalos dentro de
  `[0, rgctxsCount)`); cobertura conferida: os ranges particionam
  `[0, rgctxsCount)` em todos os 96 modulos (0 descobertos, 0 sobrepostos).

## Formatos estabelecidos durante a execucao

1. **`Il2CppMetadataRegistration.types` e um array de PONTEIROS.**
   Sao 46.980 ponteiros (8 B, todos relocados) para structs `Il2CppType`
   individuais em .data — nao um array de structs. A leitura direta
   como structs da zeros/garbage (primeira sonda leu `types[0] = 0`).
   O decoder do filho 2 ja faz a indirecao correta e foi reutilizado.
2. **`Il2CppRGCTXDefinition` v31 = `{u32 type, u32 pad=0, const void* data}`**
   (16 B). `data` aponta para uma global `g_rgctx_*` em .rodata contendo
   um u32 (TYPE/CLASS/ARRAY = TypeIndex; METHOD = MethodIndex) ou, para
   CONSTRAINED (tipo 5), 8 bytes `{TypeIndex, __encodedMethodIndex}`.
   Confirmado contra `il2cpp-metadata.h` (Kasuromi/libil2cpp) e contra
   codigo gerado publicado (`s_rgctxValues`, `g_rgctx_*`).
3. **`__encodedMethodIndex` (CONSTRAINED):**
   `usage = (em & 0xE0000000) >> 29` (3 = MethodDef, 6 = MethodRef);
   `idx = (em & 0x1FFFFFFE) >> 1` (GlobalMetadataFileInternals.h).
   Erro meu corrigido no caminho: a primeira versao usava os low 24
   bits crus e marcava 70/408 como invalidos; com a formula certa,
   **408/408 resolvem** (313 MethodDef + 95 MethodRef, estas via
   methodSpecs do filho 2). A formula coincide com a de vtableMethods
   do filho 1 (`(v & 0x1FFFFFFF) >> 1` — equivalente, pois o bit 0 cai
   no shift).
4. **`staticConstructorTypeIndices` (+112): array terminado por 0.**
   `ExecuteEagerStaticClassConstructors` (libil2cpp/MetadataCache.cpp)
   itera `while (*indexPointer)` e roda `Runtime::ClassInit` em cada
   tipo — sao os .cctor EAGER de startup, nao todos os .cctor (por isso
   as contagens nao batem com os .cctor por imagem).

## Resultados

- Modulos: 96/96 validados; 4 sem metodos (UnityEngine.dll,
  UnityEngine.GridModule.dll, UnityEngine.SpriteShapeModule.dll,
  UnityEngine.TilemapModule.dll).
- Invoker map: 120.743 linhas (1 por metodo). Ponteiros: 16.451/16.451
  executaveis, 0 nulos. invokerIndices: 0 valores fora de [0, 16451),
  nenhum -1.
- Uso global dos invokers: modulos usam 8.264 distintos; specs
  genericos (filho 2) usam 9.128 distintos; **4 sem uso em nenhum dos
  dois: [914, 2264, 6830, 8090]**; 8.183 so por specs; 7.319 so por
  modulos.
- Cross-check filho 2 (invoker do spec vs invoker do metodo no modulo):
  241 iguais, 75.682 diferentes — esperado: o invoker depende da
  assinatura instanciada, nao da definicao; registrado, nao e erro.
- RGCTX: 2.386 ranges, 15.458 entradas — CLASS 8.154, METHOD 6.637,
  CONSTRAINED 408, TYPE 259, **ARRAY 0 (tipo 4 nao ocorre neste build)**.
  0 entradas com pad != 0, data nulo ou indice fora de faixa.
- staticConstructorTypeIndices nao-nulo em 2/96 modulos:
  UnityEngine.CoreModule.dll (9 entradas: MathfInternal, Matrix4x4,
  Vector3, Quaternion, Mathf, Vector2, ...) e Unity.Mathematics.dll
  (71 entradas: bool2, math, bool2x2, ...). Corrige a generalizacao do
  G4 ("NULL em todos") feita sobre 18 modulos. Os demais trailing
  pointers (+96/+104/+120/+128) sao NULL nos 96 modulos.

## Unknowns restantes

- `T024/rgctx_encoded_method_semantics`: RESOLVIDO para o indice
  (formula acima, 408/408); segue unknown apenas a semantica de
  runtime (quando cada RGCTX e inflado — `InflateRGCTXLocked` e lazy).
- `T024/runtime_validation_absent`, `T024/t022_inventory_incomplete`,
  `T024/t023_unreconciled`: fora deste filho.
- Os 4 invokers sem uso (914, 2264, 6830, 8090) sao registrados como
  achado estatico; por que existem (dead code do codegen) nao foi
  estabelecido.

## Artefatos

- `modules.jsonl` (96), `invoker_map.jsonl` (120.743),
  `invoker_usage.json`, `rgctx_ranges.jsonl` (2.386),
  `rgctx_map.jsonl` (15.458)
- `result.json`, `notes.md` (este arquivo), `child3_invokers_rgctx.py`
