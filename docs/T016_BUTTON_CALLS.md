# T016: chamadas persistentes de botões no dump existente

Parte da #97. Usa o dump versionado `out/mb/UnityEngine.UI.Button.jsonl.gz`;
registra seu SHA-256 e identifica botões por arquivo serializado e ID local.
É um inventário do dump, não uma nova extração da baseline ou um teste do jogo.
Os 254 arquivos no dump não são tratados como 254 cenas.

## Achados

- **11.015 botões** em 254 arquivos: **5.321** com ao menos uma declaração
  persistente em `onClick`, **5.694** com lista vazia. Lista vazia só significa
  ausência de declaração persistente: ouvintes registrados em runtime e outros
  mecanismos de entrada continuam desconhecidos.
- **5.402 declarações**: **5.385** com método e referência de alvo não nula,
  **2** desativadas na serialização, **15** sem dados suficientes de método ou
  alvo. O relatório preserva arquivo, ID e posição da chamada para os 17 casos
  que não entram na categoria de método com referência de alvo ativa.
- Um nome de método e uma referência serializada não provam resolução da
  instância, implementação, execução ou destino de navegação. A contagem por
  nome agrega ocorrências, não métodos únicos por assinatura. Outros controles
  e vínculos dinâmicos continuam pendentes; a #97 não é encerrada.

## Reproduzir

Na raiz, com o dump disponível no checkout:

```sh
python tools/reconcile_button_calls.py --output reports/recon/t016_button_calls.json --check
python -m unittest discover -s tools -p 'test_reconcile*.py'
```
