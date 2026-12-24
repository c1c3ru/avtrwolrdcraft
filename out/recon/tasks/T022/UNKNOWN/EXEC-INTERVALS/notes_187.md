# T022/UNKNOWN/EXEC-INTERVALS: os bytes executáveis do libil2cpp.so, particionados (#187)

Partição dos dois LOADs R-X em intervalos sem lacuna nem sobreposição, só a partir do binário fixado (`tools/recon_t022_exec_intervals.py`). As funções vêm da tabela de unwind (.eh_frame), não do próximo ponteiro.

## Contagens da proposta

| Contagem | Agora | Proposta |
|---|---:|---:|
| rx_bytes_total | 40378388 | 40378388 |
| rx_loads | 2 | 2 |

Soma das classes = total: **sim**; sem lacuna nem sobreposição: **sim**.

## Por classe

| Classe | Intervalos | Bytes |
|---|---:|---:|
| função da tabela de unwind com início registrado (`fde`) | 226755 | 38447872 |
| função da tabela de unwind na seção il2cpp sem início registrado (`il2cpp_unreferenced`) | 483 | 206080 |
| código de DT_INIT (`init`) | 1 | 80 |
| função nativa da tabela de unwind em .text (`native`) | 15638 | 1708712 |
| preenchimento com zeros (`padding`) | 1 | 4016 |
| stubs de importação (.plt) (`plt`) | 1 | 9184 |
| sem explicação (`unknown`) | 3 | 2444 |

## Inícios registrados nas funções

- `adjustor_thunk`: 20529
- `generic_method`: 75682
- `invoker`: 16451
- `method`: 110407
- `reverse_pinvoke`: 71
- `unresolved_call`: 3615

- Inícios de MethodDef no início exato de uma função da tabela de unwind: 110407 de 110407.
- Intervalos sem explicação: 3 (2444 bytes), cada um com registro próprio no arquivo.

## Limites

A extensão de uma função é a que a tabela de unwind declara; nada além do início é afirmado sobre o corpo de um método. Evidência STATIC, `game_executed=false`. A tarefa segue `pending` até a revisão independente.
