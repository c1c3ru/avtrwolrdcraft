# T017: objetos referenciados em sharedassets5.assets

Continua o [inventário de arquivos](T017_IMAGE_EXTERNAL_FILES.md) do PR
#254 para a issue #97. O script revalida o resultado do inventário
e conserva apenas os ponteiros cujo índice externo da cena aponta
exatamente para `sharedassets5.assets`. Confere o SHA-256 do datapack
T001 e lê a tabela de objetos da entrada 12, sem decodificar as imagens.

As **38.818 referências** em 225 arquivos de origem apontam para
**76 objetos distintos** da classe `Sprite`. A entrada tem 865 objetos
ao todo. Não apareceram alvos ausentes ou de outra classe neste recorte.
O JSON registra o PathID e o total de referências por alvo, além dos
hashes do pacote, da entrada extraída e do censo.

O resultado confirma ponteiros serializados para esse arquivo. Não
verifica texturas, atlas, exibição, comportamento das cenas ou os
demais arquivos do inventário. Unity/Android seguem pendentes.

## Reproduzir

Com `tools/requirements-avatar.txt` instalado e o membro do split T001
já extraído:

```sh
python tools/reconcile_sharedassets5_image_targets.py --bundle /caminho/datapack.unity3d \
  --output reports/recon/t017_sharedassets5_image_targets.json --check
python -m unittest discover -s tools -p 'test_reconcile_sharedassets5*.py'
```
