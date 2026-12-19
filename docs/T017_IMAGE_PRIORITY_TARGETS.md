# T017: verificar alvos em resources.assets e sharedassets4.assets

Continua o [censo de arquivos de UI.Image](T017_IMAGE_EXTERNAL_FILES.md)
da #97. O censo é recalculado a partir do dump e dos contratos T042. O
recorte confere o SHA-256 do datapack e extrai apenas os dois arquivos
alvo. Para cada referência, verifica a classe do objeto pelo PathID local
ao arquivo apontado, sem decodificar imagens ou acessar arquivos `.resS`.

| Arquivo-alvo | Referências | Sprites distintos | Arquivos de origem |
| --- | ---: | ---: | ---: |
| `resources.assets` | 3.582 | 76 | 244 |
| `sharedassets4.assets` | 2.785 | 22 | 236 |

Os 98 alvos foram encontrados e são da classe Sprite. Não houve
alvos ausentes ou de outra classe nessas 6.367 referências. IDs iguais
em arquivos diferentes não são tratados como o mesmo objeto.

O recorte é independente do PR #255, que verifica `sharedassets5.assets`.
A soma com aquele recorte não mede o que aparece na tela, não cobre
referências locais e não resolve a issue #97. Unity/Android não foram
executados.

## Reproduzir

Com `tools/requirements-avatar.txt` instalado e o membro do split T001
extraído, use um diretório temporário com mais de 330 MB disponíveis.

```sh
python tools/reconcile_image_priority_targets.py --bundle /caminho/datapack.unity3d \
  --output reports/recon/t017_image_priority_targets.json --check
python -m unittest discover -s tools -p 'test_reconcile_image*.py'
```
