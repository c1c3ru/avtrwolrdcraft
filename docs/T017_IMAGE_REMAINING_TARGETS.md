# T017: referências de imagem nos demais arquivos externos

Continua o [censo de UI.Image](T017_IMAGE_EXTERNAL_FILES.md) da #97. O
modo `--remaining` seleciona todos os caminhos externos exatos do
censo, exceto `sharedassets5.assets`, `resources.assets` e
`sharedassets4.assets`, examinados nos PRs #255 e #256. A seleção e os
índices são conferidos no diretório T014 e no datapack identificado por
tamanho e SHA-256; cada PathID é consultado apenas no seu arquivo.

Nos 16 arquivos restantes, as **474 referências** apontam para
**143 sprites distintos por par arquivo/PathID**, sem alvos ausentes
ou de outra classe. Os arquivos extraídos somam 1.440.484 bytes.
Com os três arquivos prioritários, as evidências cobrem as 45.659
referências externas com caminho mapeado. O #255 ainda é separado
deste recorte, que depende apenas do censo integrado e do script do #256.

A cobertura é do subconjunto externo com caminho mapeado. No dump
ainda estão fora do recorte 10.953 ponteiros locais e 49 externos sem
tabela T042 para a origem. Os 6.734 ponteiros nulos são uma categoria
separada. Os resultados não comprovam renderização em Unity/Android
nem completam a issue #97. Nenhuma mudança na fila.

## Reproduzir

Com o membro T001 já extraído e as dependências de
`tools/requirements-avatar.txt` instaladas:

```sh
python tools/reconcile_image_priority_targets.py --remaining --bundle /caminho/datapack.unity3d \
  --output reports/recon/t017_image_remaining_targets.json --check
python -m unittest discover -s tools -p 'test_reconcile_image*.py'
```

Sem `--remaining`, o comando original do #256 permanece inalterado.
