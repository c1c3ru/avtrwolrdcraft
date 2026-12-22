# T022/METHODS-JSONL: methods.jsonl canônico (#187)

`out/recon/tasks/T022/METHODS-JSONL/methods.jsonl`: uma linha por MethodDef
(120.743), gerada por `tools/recon_t022_methods_jsonl.py`.

## O bloqueio

A proposta (revisão 2394) esperava que `metadata_methods.jsonl` e
`assembly_csharp_methods.jsonl` entrassem no repositório. Eles continuam
fora. A ferramenta não precisa deles: lê só o `libil2cpp.so` e o
`global-metadata.dat` fixados, que `tools/recon_il2cpp.py` extrai do APK,
pelos mesmos caminhos do mapa de invokers T024 (CodeRegistration →
codeGenModules → módulo pelo nome da imagem → `methodPointers[i]`, com
`mdi = primeiro método da imagem + i`). Quando os dois arquivos existem, eles
servem de conferência.

## Resultado

| Contagem | Agora | Proposta |
|---|---:|---:|
| linhas | 120.743 | 120.743 |
| Assembly-CSharp | 36.421 | 36.421 |
| inícios únicos não nulos (Assembly-CSharp) | 35.831 | 35.831 |
| nulos (Assembly-CSharp) | 590 | 590 |
| nulos no total | 10.336 | 10.336 |

- Os 5 pilotos da revisão (0x060054ef, 0x060056fe, 0x060056ff, 0x06005708,
  0x06006081) reproduzem endereço, deslocamento no arquivo e 16 primeiros
  bytes.
- Conferência com os arquivos locais (SHA-256 iguais aos da proposta):
  `metadata_methods.jsonl` 120.743 linhas, 0 endereços diferentes;
  `assembly_csharp_methods.jsonl` 36.421 linhas, 0 endereços diferentes, 16
  primeiros bytes iguais nas 35.831 linhas com ponteiro.
- 110.407 inícios de código, todos distintos: neste build nenhum par de
  MethodDefs aponta para o mesmo início, então `aliases` fica vazio e não há
  linha `alias`. A regra de dedupe está no código e testada com dados
  sintéticos.
- Nenhuma linha afirma extensão de corpo.

## Formato

`pointer_status` é `start` (com `vaddr`, `file_offset`, `first_16_bytes`,
`aliases`), `alias` (com `alias_of`, sem endereço próprio) ou `null`. Todas as
linhas têm `body_extent: not_claimed`.

## Limites

Não certifica extensão de corpo, semântica, alvos de chamadas indiretas nem o
pai T022; a classificação dos nulos é T022/UNKNOWN/NULLPTR-ALL. Evidência
STATIC, `game_executed=false`. A fila não muda.
