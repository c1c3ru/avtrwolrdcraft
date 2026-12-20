# T018: metadados explícitos de recorte das regiões (#97)

Complementa [T018_SPINE_REGION_BOUNDS](T018_SPINE_REGION_BOUNDS.md).
Base: `6d8d05c63530b73f6a035a585c515873dbb83a95` (PR #271 integrado).
O auditor usa o mesmo índice e os mesmos atlas (hashes no relatório).
Compara o tamanho lógico declarado da região mais o deslocamento
(`orig` + `offset` ou `offsets`) com o tamanho original declarado.
Não confunde esse retângulo lógico com a posição rotacionada na página.

| Métrica | Resultado |
| --- | ---: |
| Atlas interpretados | 576/576 |
| Regiões | 9.700 |
| Recorte explícito, formato legado | 3.150 |
| Recorte explícito, formato bounds | 2.684 |
| Recorte explícito dentro do retângulo original | 5.834/5.834 |
| Sem metadados explícitos (não classificados como aprovados) | 3.866 |
| Inválidos ou fora do retângulo | 0 |

As dez regiões rotacionadas contêm metadados explícitos e integram os
5.834 casos. Não inferimos o preenchimento padrão das 3.866 sem metadados.
A checagem não lê pixels nem comprova UV, recorte em execução, animação
ou paridade visual. #97 permanece aberta.

## Reprodução

```sh
python tools/reconcile_spine_region_trim.py --output reports/recon/t018_spine_region_trim.json --check
python tools/reconcile_spine_region_bounds.py --output reports/recon/t018_spine_region_bounds.json --check
python -m unittest discover -s tools -p 'test_reconcile_spine*.py'
```
