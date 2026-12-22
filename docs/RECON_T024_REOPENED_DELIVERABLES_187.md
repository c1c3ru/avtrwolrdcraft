# T024: os três registros reabertos, com os entregáveis no repositório (#187)

## Por que voltaram para pendente

A revisão por hash (`hash-review-187.json` em cada pasta) achou que os três
registros citavam arquivos de entrega que nunca foram versionados:

| Registro | Faltava |
|---|---|
| T024/VTABLE/census | `vtable_census.jsonl`, `vtable_slots.jsonl` |
| T024/GENERICS/instantiation-identity | `generic_method_functions.jsonl`, `method_specs_identity.jsonl` |
| T024/GENERICS/invokers-rgctx | `invoker_map.jsonl` |

Os geradores originais (`child*_*.py`) também não estão no repositório.
Por isso os cinco arquivos foram refeitos do zero, a partir do
`libil2cpp.so` e do `global-metadata.dat` fixados, com ferramentas novas
que ficam versionadas e têm `--check`.

## Resultado

| Registro | Contagens comparadas | Iguais | Outros testes |
|---|---:|---:|---|
| VTABLE/census | 7 | 7 | System.Object slots 0–3, LevelItem (103 slots; 96, 97 e 61), 0 divergências de interface_offsets |
| GENERICS/instantiation-identity | 10 | 8 | 7 de 7 junções já provadas (5 de método, 2 de campo) |
| GENERICS/invokers-rgctx | 11 | 11 | 4 invokers sem uso iguais, 4 módulos sem métodos iguais, 110.407 de 110.407 ponteiros de método iguais a `metadata_methods.jsonl` |

### A divergência em instantiation-identity

| Contagem | Agora | Registro |
|---|---:|---:|
| specs com ponteiro compartilhado | 13.719 | 13.691 |
| specs sem ponteiro | 8.426 | 8.454 |
| specs sem instância registrada | 1.162 | 1.190 |
| specs não canonizáveis | 7.021 | 7.021 |
| specs com ponteiro nulo | 243 | 243 |

São 28 specs que o registro deixou como "sem instância registrada" e que
aqui encontram uma linha canônica com a mesma chave de compartilhamento. Sem
o gerador do registro, não dá para dizer quais são os 28. A regra usada aqui
está no código: um tipo por referência vira `('ref',)` mesmo quando tem
VAR/MVAR por dentro (`T[]`, `IList<T>`), porque em tempo de execução ele é
sempre referência. Na contagem de argumentos o registro também difere: 214
tipos por valor genéricos com VAR/MVAR por dentro ficam aqui como não
canonizáveis e lá como "valor", e 3 argumentos de referência ficam lá como
valor. Isso não muda as 7.021 specs não canonizáveis.

O revisor independente decide se esta diferença é aceitável. Nenhuma das
junções provadas muda, e não há conflito de canonização (0).

## Ferramentas

- `tools/recon_t024_il2cpp_tables.py`: leitura das tabelas do metadata v31 e
  das estruturas de registro (achadas pelas contagens; ponteiros pelas
  relocações `R_AARCH64_RELATIVE`).
- `tools/recon_t024_vtable_census.py`, `tools/recon_t024_generics_identity.py`,
  `tools/recon_t024_invoker_map.py`: um por registro; cada um escreve os
  entregáveis mais `result_rebuild_187.json` e `notes_rebuild_187.md` na
  pasta do registro, sem tocar nos arquivos antigos.
- `tools/recon_t024_reopened_report.py`: junta os três em
  `reports/recon/t024_reopened_deliverables_187.json`.
- `tools/test_recon_t024_reopened.py`: testes de unidade e `--check` das
  quatro ferramentas quando as entradas fixadas existem.

Para refazer: `python3 tools/recon_il2cpp.py` (entradas), depois cada
ferramenta; `--check` confirma que os arquivos no repositório são os que ela
produz.

## Limites

Evidência STATIC, `game_executed=false`. A fila não muda: as três tarefas
seguem `pending` até a revisão independente dos entregáveis.
