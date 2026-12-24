# T022/UNKNOWN/EXEC-INTERVALS: os bytes executáveis do libil2cpp.so, particionados (#187)

`out/recon/tasks/T022/UNKNOWN/EXEC-INTERVALS/intervals.jsonl`: uma linha por
intervalo dos dois LOADs R-X, com início, fim, file_offset, tamanho e classe.
Gerado por `tools/recon_t022_exec_intervals.py`, só a partir do binário
fixado e do `methods.jsonl` canônico (PR #298).

## O bloqueio

A proposta esperava o `assembly_csharp_methods.jsonl` local entrar no
repositório. Os inícios de método agora vêm do `methods.jsonl` canônico.

## Como os intervalos são cortados

- A extensão de cada função vem da tabela de unwind (`.eh_frame_hdr` e a FDE
  de cada entrada). Nada é inferido a partir do próximo ponteiro.
- Cada função anota quais tabelas de registro começam nela: MethodDef,
  genericMethodPointers, invokerPointers, genericAdjustorThunks e as tabelas
  de thunks dos módulos, reversePInvokeWrappers e as três tabelas de chamadas
  indiretas não resolvidas.
- `.plt` é um intervalo só; o LOAD de DT_INIT tem os bytes não-zero e o
  preenchimento depois deles.
- Bytes entre funções viram `padding` (todos zero) ou `unknown`, com registro
  próprio.

## Resultado

| Contagem | Agora | Proposta |
|---|---:|---:|
| bytes R-X | 40.378.388 | 40.378.388 |
| LOADs R-X | 2 | 2 |

Soma das classes = total, sem lacuna nem sobreposição dentro de cada LOAD.

| Classe | Intervalos | Bytes |
|---|---:|---:|
| função da tabela de unwind com início registrado (`fde`) | 226.755 | 38.447.872 |
| função na seção il2cpp sem início registrado (`il2cpp_unreferenced`) | 483 | 206.080 |
| função nativa em .text (`native`) | 15.638 | 1.708.712 |
| stubs de importação (`plt`, 572 stubs) | 1 | 9.184 |
| código de DT_INIT (`init`) | 1 | 80 |
| preenchimento com zeros (`padding`) | 1 | 4.016 |
| sem explicação (`unknown`) | 3 | 2.444 |

Os 110.407 inícios de MethodDef caem todos no início exato de uma função da
tabela de unwind, e o mesmo vale para todos os inícios das outras tabelas de
registro (nenhum fora).

## Os 3 intervalos sem explicação

Nenhum tem entrada na tabela de unwind, símbolo dinâmico ou relocação
apontando para o início. A forma da decodificação AArch64 fica no registro,
como descrição e não como classe:

| Início | Bytes | Onde | Forma |
|---|---:|---|---|
| 0x1b55b34 | 248 | .text | começa com prólogo (`str x30, [sp, #-0x30]!`), sem `ret` |
| 0x1c510dc | 308 | fim de .text | começa com `bti c`, 2 `ret`, carrega registradores de `[x0]` |
| 0x3f93240 | 1.888 | fim de il2cpp, antes de .plt | 234 pares `ldr xN, [xN, #k]` + `b` |

## Limites

A extensão de uma função é a que a tabela de unwind declara; nada além do
início é afirmado sobre o corpo de um método. Não certifica semântica, alvos
de chamadas indiretas nem o pai T022. Evidência STATIC,
`game_executed=false`; a fila não foi alterada e a tarefa segue `pending`
até a revisão independente.

## Conferência

```
python3 tools/recon_t022_exec_intervals.py --check
python3 -m pytest -q tools/test_recon_t022_exec_intervals.py
```
