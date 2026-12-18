# T021/REG-CONTRACTS/G3 — notas de execução (Onda B)

Veredito proposto: **accept**. Divergências: 0.

## Totais verificados
- Imagens: 22 (grupo G3 completo)
- Entradas derivadas dos intervalos de métodos dos tipos: 16864
- Entradas verificadas por item contra `metadata_methods.jsonl`: 16864
- Tipos: 1665
- Ponteiros não-nulos (executáveis, alinhados, delta vaddr−file_offset 0x4000 verificado por entrada): 15989
- Ponteiros nulos, todos classificados: 875
- vaddrs não-nulos distintos no grupo (0 duplicados entre imagens): 15989
- Entradas do jsonl total: 120743 em 92 imagens com métodos (96 − 4 imagens com 0 métodos)

## Insumos (SHA-256 re-conferidos pelo script)
- libil2cpp.so: `b63661fa60c2…` match=True
- global-metadata.dat: `1ea14cf5829d…` match=True
- metadata_methods.jsonl: `7d6a73ceae5f…` match=True

## Contratos por imagem

| imagem | idx | slot | tipos | métodos | verificados | nulos |
|---|---|---|---|---|---|---|
| Unity.Mathematics.dll | 5 | 67 | 103 | 9338 | 9338 | 0 |
| UnityEngine.CoreModule.dll | 8 | 26 | 701 | 2903 | 2903 | 305 |
| Unity.TextMeshPro.dll | 10 | 88 | 177 | 1620 | 1620 | 72 |
| Unity.Services.Lobbies.dll | 20 | 84 | 200 | 1012 | 1012 | 186 |
| Unity.Networking.Transport.dll | 21 | 69 | 210 | 773 | 773 | 39 |
| Unity.Services.Core.Internal.dll | 31 | 79 | 118 | 469 | 469 | 193 |
| UnityEngine.dll | 32 | 25 | 1 | 0 | 0 | 0 |
| UnityEngine.Purchasing.Security.dll | 35 | 42 | 42 | 295 | 295 | 33 |
| UnityEngine.PhysicsModule.dll | 45 | 35 | 22 | 98 | 98 | 0 |
| UnityEngine.UIModule.dll | 47 | 55 | 11 | 108 | 108 | 1 |
| SimpleRelayUTP.dll | 49 | 8 | 14 | 41 | 41 | 0 |
| unity-webview.dll | 55 | 94 | 9 | 67 | 67 | 0 |
| Google.Play.Core.dll | 60 | 2 | 23 | 54 | 54 | 26 |
| UnityEngine.JSONSerializeModule.dll | 65 | 32 | 2 | 6 | 6 | 1 |
| UnityEngine.UnityWebRequestAudioModule.dll | 66 | 58 | 3 | 9 | 9 | 0 |
| System.IO.Compression.FileSystem.dll | 68 | 16 | 4 | 14 | 14 | 0 |
| Unity.Services.Core.Scheduler.dll | 70 | 81 | 9 | 32 | 32 | 19 |
| UnityEngine.TilemapModule.dll | 72 | 53 | 3 | 0 | 0 | 0 |
| UnityEngine.CrashReportingModule.dll | 74 | 27 | 2 | 1 | 1 | 0 |
| UnityEngine.GridModule.dll | 75 | 28 | 2 | 0 | 0 | 0 |
| UnityEngine.SpriteShapeModule.dll | 77 | 48 | 2 | 0 | 0 | 0 |
| UnityEngine.Purchasing.AppleStub.dll | 85 | 39 | 7 | 24 | 24 | 0 |

Para cada imagem: string do nome lida dos bytes == nome da imagem; `methodPointerCount` (u64 cru em module+8) == contagem de métodos re-derivada dos tipos e do mapa; ponteiro `methodPointers` (module+16, via relocação R_AARCH64_RELATIVE) == `method_pointers_vaddr` do mapa; `module_file_offset` confere; type_start/type_count conferem com a linha de imagem do metadata; intervalos de métodos dos tipos são contíguos e sem sobreposição; rid(token) == índice local + 1 em todas as entradas (a regra do índice local foi testada como hipótese e se confirmou: `methodPointers[method_definition_index − first_method_index] == vaddr` em todas as entradas).

### Slots no array codeGenModules
- Array em 0x4276ef8, 96 slots, 96 alvos distintos; conjunto de alvos == conjunto dos 96 módulos do mapa: True.
- Cada módulo do grupo é alvo de exatamente um slot; em 0/22 o índice do slot == image_index — a ordem do array é uma permutação da ordem das imagens (fato já registrado pelo filho 4, code-registration; não é divergência, apenas registrado).

### Imagens com 0 métodos
UnityEngine.dll, UnityEngine.TilemapModule.dll, UnityEngine.GridModule.dll, UnityEngine.SpriteShapeModule.dll: contrato struct + tipos apenas; methodPointerCount 0 e ponteiro methodPointers 0 conferidos; checagem de methodPointers vácua.

## Classificação das entradas sem ponteiro (875)
- method-of-generic-type: 373
- abstract: 254
- generic-definition: 192
- method-of-generic-type+abstract: 21
- generic-definition+abstract: 18
- method-of-generic-type+runtime-impl: 12
- generic-definition+method-of-generic-type: 3
- generic-definition+method-of-generic-type+abstract: 2

Regras (todas re-derivadas das tabelas, não do jsonl): método genérico (`genericContainerIndex` da linha do método != −1); método de tipo genérico ou aninhado em tipo genérico (`genericContainerIndex` da linha do tipo declarante != −1); abstrato / pinvoke / runtime-impl / internal-call (flags da linha do método). Nenhuma entrada ficou sem classificação.

## Validação da tabela de generic containers (base da classificação)
- Entradas: 2663 (823 de tipo + 1840 de método); mismatches de owner: tipo 0, método 0; intervalos de parâmetros genéricos formam 0..4000 contíguos: True.

**Achado lateral (não é divergência deste filho):** o par do cabeçalho índice 14 está rotulado "nestedTypes" em `tables_verification.json` (Onda A), mas os bytes são a tabela de generic containers: 42608 bytes = 2663 × 16 exatos; cada entrada `<4i>` = (ownerIndex, type_argc, is_method, genericParameterStart); o maior índice referenciado é 2662 = 2663 − 1; owner confere em 2663/2663. Os rótulos das tabelas entre genericParameters e typeDefinitions no cabeçalho v31 parecem deslocados de um par. As 4 tabelas usadas aqui (strings/methods/types/images) foram verificadas diretamente e não dependem desses rótulos; o achado fica registrado para o ROLLUP / revisão do filho tables-verify.

## Limites documentados (não são divergências)
- O mapeamento definição genérica → slots de instanciação em `genericMethodPointers`/`invokerPointers` não foi verificado por item: ele exigiria as tabelas de métodos genéricos (`genericMethodTables` dos módulos), fora do contrato deste filho. A classificação explica a ausência do ponteiro direto; a existência das instanciações é corroborada apenas pelos totais do filho 4 (genericMethodPointers 75.683 slots, 75.682 não-nulos).
- `body_extent` / semântica do corpo não foram verificados: o contrato cobre ponteiro, executabilidade e alinhamento, não desmontagem.

## Método e artefatos
- Script: `verify_g3.py` (Python stdlib, implementação própria; não executa código do repo; não escreve no GitHub).
- `result.json`, `module_contracts.json`, `divergences.json` (lista completa; vazia neste filho), `notes.md` (este arquivo, gerado por `gen_notes.py` a partir dos artefatos).
