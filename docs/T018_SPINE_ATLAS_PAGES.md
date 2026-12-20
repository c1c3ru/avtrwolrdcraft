# T018: conferir nomes das páginas dos atlas Spine (#97)

Complementa [T018_CLIENT_MEDIA](T018_CLIENT_MEDIA.md): a contagem de PNGs
por pasta não garante que os nomes provêm das declarações do atlas.

Base verificada: `50fb9117f8ad80d35f756bed09c49c1887fffd31`.
O auditor lê o índice e os atlas como blobs da mesma árvore Git, não do
diretório de trabalho. O relatório registra o SHA-256 do índice e o SHA-256
de um mapa JSON ordenado caminho → SHA-256 do atlas. Reconhece o formato
observado (cabeçalho PNG + size, páginas separadas por linha vazia).
Cabeçalhos desconhecidos ficam explicitamente sem validação.

| Métrica | Resultado |
| --- | ---: |
| Linhas renderizáveis do índice | 576 |
| Atlas associados e interpretados | 576 |
| Páginas declaradas no índice / nos atlas | 2.945 / 2.945 |
| Declarações com caminho PNG versionado e nome exato | 2.945 |
| Duplicatas, ausências (incluindo caixa), PNGs sem referência e diferenças de contagem | 0 |

As oito linhas não renderizáveis ficam fora do denominador deste recorte.
A checagem não decodifica PNGs, não valida dimensões/pixels, regiões, UVs,
skeletons ou carregamento/animação no Unity. Nem prova paridade com o
original. A #97 permanece aberta.

## Reprodução

```sh
python tools/reconcile_spine_atlas_pages.py --output reports/recon/t018_spine_atlas_pages.json --check
python -m unittest discover -s tools -p 'test_reconcile*media.py'
python -m unittest discover -s tools -p 'test_reconcile_spine_atlas_pages.py'
```

Para repetir contra a base histórica, use `--ref 50fb9117f8ad80d35f756bed09c49c1887fffd31`.
