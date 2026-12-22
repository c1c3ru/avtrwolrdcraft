# T024/GENERICS/invokers-rgctx: reconstrução com o mapa de invokers versionado (#187)

O registro voltou para pendente porque `invoker_map.jsonl`, uma linha por método com o seu invoker, nunca foi versionado. Esta reconstrução gera o arquivo a partir do `libil2cpp.so` e do `global-metadata.dat` fixados (`tools/recon_t024_invoker_map.py`). `modules.jsonl`, `rgctx_map.jsonl`, `rgctx_ranges.jsonl` e `invoker_usage.json` do registro não mudam.

## Contagens

| Contagem | Agora | Registro |
|---|---:|---:|
| modules_total | 96 | 96 |
| invoker_map_rows | 120743 | 120743 |
| invoker_pointers_total | 16451 | 16451 |
| invoker_pointers_non_executable_or_null | 0 | 0 |
| invoker_used_by_modules_distinct | 8264 | 8264 |
| invoker_used_by_generic_specs_distinct | 9128 | 9128 |
| invoker_used_by_neither | 4 | 4 |
| invoker_used_only_by_generic_specs | 8183 | 8183 |
| invoker_used_only_by_modules | 7319 | 7319 |
| crosscheck_spec_invoker_matches_module_invoker | 241 | 241 |
| crosscheck_spec_invoker_differs_from_module_invoker | 75682 | 75682 |

Todas iguais: **sim**.

- Invokers sem uso: [914, 2264, 6830, 8090] (registro [914, 2264, 6830, 8090]).
- Módulos sem métodos: UnityEngine.GridModule.dll, UnityEngine.SpriteShapeModule.dll, UnityEngine.TilemapModule.dll, UnityEngine.dll.
- Módulos cujo número de métodos bate com a imagem e cujos tipos formam um intervalo contínuo: 96 de 96.
- `methodPointers[i]` igual ao endereço de `metadata_methods.jsonl`: 110407 de 110407 conferidos; ponteiros nulos 10336.

## Como

- CodeRegistration achado pelas contagens (genericMethodPointersCount em 0x3f9a2e0); codeGenModules em 0x4276ef8.
- Il2CppCodeGenModule: nome em +0, methodPointerCount em +8, methodPointers em +16, invokerIndices em +40.
- Linha i do módulo → `mdi = primeiro método da imagem + i`; invoker = `invokerPointers[invokerIndices[i]]`.
- A comparação spec × módulo usa o invoker da linha da tabela de genéricos contra o invoker do método de definição no módulo: diferir é o esperado, porque o invoker segue a assinatura instanciada.

## Limites

Evidência STATIC, `game_executed=false`. A tarefa segue `pending` até revisão independente.
