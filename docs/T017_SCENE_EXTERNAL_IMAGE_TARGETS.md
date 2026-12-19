# T017: alvos externos das imagens de dois níveis

Continua o [recorte por cena](T017_SCENE_IMAGE_SPRITE_REFS.md) da #97.
O relatório anterior já tinha encontrado 20 referências de `level253`
em `sharedassets253.assets`. Agora verificamos os outros 55 ponteiros
não nulos diretamente nas tabelas de objetos do datapack T001, usando
o caminho exato do arquivo e seu PathID local.

| Arquivo de origem | resources.assets | sharedassets237.assets | sharedassets239.assets | Total novo |
| --- | ---: | ---: | ---: | ---: |
| `level239` | 19 | 1 | 10 | 30 |
| `level253` | 24 | 1 | 0 | 25 |

Todos os 55 apontam para objetos da classe `Sprite`. Somando o recorte
anterior: **75 referências a Sprite e 5 ponteiros nulos** nos 80 registros
de `UI.Image` examinados. O resultado não prova que essas imagens
aparecem em tela, nem cobre outros componentes, substituições em execução
ou referências de outras cenas.

O script revalida o relatório de entrada, confere a identidade do
datapack e extrai somente os três arquivos-alvo. Consulta as tabelas de
objetos, sem decodificar texturas ou ler os arquivos auxiliares `.resS`.

## Reproduzir

Instale `tools/requirements-avatar.txt` e use o membro do split T001 já
verificado. Reserve pelo menos 328 MB para os arquivos extraídos e memória
para indexar a tabela de `resources.assets`.

```sh
python tools/reconcile_scene_external_image_targets.py --bundle /caminho/datapack.unity3d \
  --output reports/recon/t017_scene_external_image_targets.json --check
python -m unittest discover -s tools -p 'test_reconcile_scene*image*.py'
```
