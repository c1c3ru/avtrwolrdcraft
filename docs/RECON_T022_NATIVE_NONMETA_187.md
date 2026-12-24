# T022/UNKNOWN/NATIVE-NONMETA: funções nativas fora do metadata (#187)

`out/recon/tasks/T022/UNKNOWN/NATIVE-NONMETA/native_functions.jsonl`: uma
linha por função nativa dos 5 ELFs do split arm64, com início, file_offset,
seção, tamanho (e de onde ele vem), nomes e fontes. Os bytes executáveis
sem explicação têm uma linha `unknown` com o motivo. Gerado por
`tools/recon_t022_native_nonmeta.py`.

## De onde vêm as funções

- **Tabela de unwind** (`.eh_frame_hdr` e a FDE de cada entrada): início e fim.
- **Símbolos** FUNC definidos de `.dynsym` e `.symtab`: nome, início e tamanho.
- **DT_INIT, DT_FINI e `.init_array`/`.fini_array`:** só o início. O tamanho
  fica `not_determinable` se a tabela de unwind não cobrir esse início.

No libil2cpp.so ficam de fora as 110.407 funções que começam um MethodDef
(`methods.jsonl` canônico, PR #298). As outras guardam as tabelas de registro
que começam nelas, como invoker, thunk ou método genérico.

## Resultado

| Contagem | Agora | Proposta |
|---|---:|---:|
| ELFs | 5 | 5 |
| bytes dos ELFs | 95.076.360 | 95.076.360 |
| bytes do classes.dex | 1.996.756 | 1.996.756 |

| ELF | Funções listadas | Com tamanho | Com nome | Exportadas | Importações | Unknown (bytes) |
|---|---:|---:|---:|---:|---:|---:|
| libil2cpp.so | 132.470 | 132.469 | 1.568 | 1.568 | 92 | 4 (2.524) |
| libunity.so | 49.541 | 49.538 | 5 | 5 | 171 | 5 (588.036) |
| libpairipcore.so | 747 | 743 | 3 | 3 | 69 | 6 (400.732) |
| lib_burst_generated.so | 301 | 300 | 300 | 295 | 3 | 1 (80) |
| libmain.so | 9 | 9 | 1 | 1 | 11 | 0 |

Total: 183.068 funções listadas. Cada linha de cada ELF entra na contagem
dele (funções + unknown + não-código).

- **libil2cpp.so:** os 2.444 bytes de código sem explicação são os mesmos 3
  trechos do mapa de intervalos (PR #304). O quarto registro é o código de
  DT_INIT (80 bytes).
- **libunity.so:** um trecho de 585.180 bytes em `.text` não tem entrada na
  tabela de unwind nem símbolo. Ele tem dois inícios do `.init_array` dentro.
- **libpairipcore.so:** o LOAD executável começa no byte 0. Os cabeçalhos ELF
  e 11 seções de dados ficam dentro dele (94.391 bytes), e são registrados
  como `elf_headers`/`section_data`, não como código. Outros 400.732 bytes de
  `.text` não têm unwind nem símbolo.

## lib_burst_generated.so e o C#

Veredito: **ligação só por nome** (`name_only`). Das 301 funções, 58 têm no
símbolo a assinatura C# completa, com tipo, método e assembly:

- Unity.Networking.Transport: 38
- Unity.Collections: 16
- Unity.Burst: 4

Outras 77 têm nome em hash, 160 são auxiliares do runtime Burst
(`burst.*`), 5 têm outros nomes e 1 não tem nome. Nenhuma ligação a MethodDef
é afirmada.

## classes.dex

É registrado só como fronteira: um universo Java/Kotlin separado,
`assets/base.apk!classes.dex`, com 1.996.756 bytes e sha256 conferido. Ele
não é mapeado. O shard T008 trata de indexação e cache, não do classes.dex.

## Limites

Não certifica o mapeamento nativa→MethodDef, a semântica de nenhuma função
nem que o universo nativo está completo, só que o inventariado está listado.
Evidência STATIC, `game_executed=false`. A fila não foi alterada e a tarefa
segue `pending` até a revisão independente.

## Conferência

Os APKs ficam em `assets/` (fora do git). Sem eles, os testes fixados são
pulados.

```
python3 tools/recon_t022_native_nonmeta.py --check
python3 -m pytest -q tools/test_recon_t022_native_nonmeta.py
```
