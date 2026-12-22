# T022/METHODS-JSONL: methods.jsonl canônico (#187)

Uma linha por MethodDef, gerada só do `libil2cpp.so` e do `global-metadata.dat` fixados (`tools/recon_t022_methods_jsonl.py`). Os dois arquivos locais que bloqueavam a proposta (`metadata_methods.jsonl`, `assembly_csharp_methods.jsonl`) não são entrada: servem só de conferência quando existem.

## Contagens da proposta

| Contagem | Agora | Proposta |
|---|---:|---:|
| lines | 120743 | 120743 |
| assembly_csharp | 36421 | 36421 |
| assembly_csharp_non_null_unique_starts | 35831 | 35831 |
| assembly_csharp_null | 590 | 590 |
| null_total | 10336 | 10336 |

Todas iguais: **sim**.

- Endereços de início canônicos: 110407; linhas `alias`: 0; endereços repetidos fora de `aliases`: 0. Neste build nenhum par de MethodDefs aponta para o mesmo início de código, então o campo `aliases` fica vazio em todas as linhas.
- Linhas que afirmam extensão de corpo: 0.
- Pilotos da revisão (endereço, deslocamento no arquivo, 16 primeiros bytes): 5 de 5 iguais.

- `out/recon/il2cpp/metadata_methods.jsonl`: SHA-256 igual ao da proposta; 120743 linhas, endereço diferente em 0.
- `out/recon/il2cpp/assembly_csharp_methods.jsonl`: SHA-256 igual ao da proposta; 36421 linhas, endereço diferente em 0; 16 primeiros bytes conferidos em 35831, diferentes em 0.

## Formato

- `pointer_status: start`: linha canônica do endereço (menor índice de método ali), com `vaddr`, `file_offset`, `first_16_bytes` e `aliases` (os outros índices no mesmo endereço).
- `pointer_status: alias`: mesmo código de outra linha; `alias_of` dá o índice canônico.
- `pointer_status: null`: sem ponteiro no módulo (a classificação dos nulos é T022/UNKNOWN/NULLPTR-ALL).
- `body_extent: not_claimed` em todas as linhas.

## Limites

Não certifica extensão de corpo, semântica nem alvos de chamadas indiretas. Evidência STATIC, `game_executed=false`. A tarefa segue `pending` até a revisão independente.
