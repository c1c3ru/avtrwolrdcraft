# T022/UNKNOWN/NATIVE-NONMETA: funções nativas fora do metadata (#187)

Inventário das funções nativas dos 5 ELFs do split arm64, só a partir dos bytes fixados (`tools/recon_t022_native_nonmeta.py`). No libil2cpp.so ficam de fora as funções que começam um MethodDef.

## Contagens da proposta

| Contagem | Agora | Proposta |
|---|---:|---:|
| elfs | 5 | 5 |
| elf_bytes_total | 95076360 | 95076360 |
| classes_dex_bytes | 1996756 | 1996756 |

## Por ELF

| ELF | funções listadas | com tamanho | com nome | exportadas | importações | registros unknown | bytes unknown | bytes não-código no LOAD R-X |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| libil2cpp.so | 132470 | 132469 | 1568 | 1568 | 92 | 4 | 2524 | 0 |
| lib_burst_generated.so | 301 | 300 | 300 | 295 | 3 | 1 | 80 | 0 |
| libunity.so | 49541 | 49538 | 5 | 5 | 171 | 5 | 588036 | 0 |
| libpairipcore.so | 747 | 743 | 3 | 3 | 69 | 6 | 400732 | 94391 |
| libmain.so | 9 | 9 | 1 | 1 | 11 | 0 | 0 | 0 |

No libil2cpp.so, 110407 inícios de MethodDef ficaram de fora.

## lib_burst_generated.so e o C#

Funções Burst ligadas ao C# só pelo nome do símbolo: os nomes com assinatura trazem tipo, método e assembly do C#. Nenhuma ligação a MethodDef é afirmada; as funções com nome em hash e as auxiliares do runtime Burst não têm ligação de nome.

- `burst_runtime`: 160
- `csharp_signature`: 58
- `hash_named`: 77
- `other_named`: 5
- `unnamed`: 1

## classes.dex

Registrado só como fronteira: universo Java/Kotlin separado, 1996756 bytes, sha256 `59899a42820a7feb…`, não mapeado.

## Limites

Não certifica mapeamento nativa→MethodDef, semântica de nenhuma função nem que o universo nativo está completo: só que o inventariado está listado. Evidência STATIC, `game_executed=false`. A tarefa segue `pending` até a revisão independente.
